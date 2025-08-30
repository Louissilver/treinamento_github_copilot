"""MongoDB database connection and management module."""
import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Optional

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from tenacity import retry, stop_after_attempt, wait_exponential

from ..config.settings import settings

logger = logging.getLogger(__name__)

class MongoDB:
    """
    MongoDB connection manager with connection pooling and health check capabilities.
    """
    
    def __init__(self):
        """Initialize MongoDB connection manager."""
        self._client: Optional[AsyncIOMotorClient] = None
        self._db: Optional[AsyncIOMotorDatabase] = None
        
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=10),
        reraise=True
    )
    async def connect(self) -> None:
        """
        Connect to MongoDB with retry capability.
        
        Raises:
            ConnectionFailure: If unable to connect after retries.
        """
        try:
            self._client = AsyncIOMotorClient(
                settings.MONGODB_URL,
                maxPoolSize=settings.MONGODB_MAX_CONNECTIONS,
                minPoolSize=settings.MONGODB_MIN_CONNECTIONS,
                maxIdleTimeMS=settings.MONGODB_MAX_IDLE_TIME_MS,
                serverSelectionTimeoutMS=settings.MONGODB_TIMEOUT_MS,
                retryWrites=settings.MONGODB_RETRY_WRITES,
                retryReads=settings.MONGODB_RETRY_READS
            )
            self._db = self._client[settings.MONGODB_DB]
            
            # Verify connection
            await self._client.admin.command('ping')
            logger.info("Successfully connected to MongoDB")
            
            # Setup collections and indexes
            await self._setup_collections()
            
        except Exception as e:
            logger.error(f"Failed to connect to MongoDB: {str(e)}")
            raise ConnectionFailure(f"Could not connect to MongoDB: {str(e)}")

    async def _setup_collections(self) -> None:
        """Setup collections and indexes."""
        # Ensure funcionarios collection exists with email unique index
        collection = self._db.funcionarios
        await collection.create_index("email", unique=True)
        logger.info("MongoDB collections and indexes configured")

    async def disconnect(self) -> None:
        """Close MongoDB connection."""
        if self._client:
            self._client.close()
            self._client = None
            self._db = None
            logger.info("Disconnected from MongoDB")

    async def health_check(self) -> bool:
        """
        Check MongoDB connection health.
        
        Returns:
            bool: True if connection is healthy, False otherwise.
        """
        try:
            if self._client:
                await self._client.admin.command('ping')
                return True
            return False
        except ServerSelectionTimeoutError:
            return False

    @property
    def db(self) -> AsyncIOMotorDatabase:
        """
        Get the database instance.
        
        Returns:
            AsyncIOMotorDatabase: MongoDB database instance.
            
        Raises:
            ConnectionFailure: If not connected to MongoDB.
        """
        if not self._db:
            raise ConnectionFailure("Not connected to MongoDB")
        return self._db

# Global MongoDB instance
mongodb = MongoDB()

@asynccontextmanager
async def get_database() -> AsyncGenerator[AsyncIOMotorDatabase, None]:
    """
    Async context manager for getting database connection.
    
    Yields:
        AsyncIOMotorDatabase: MongoDB database instance.
    """
    try:
        if not mongodb._client:
            await mongodb.connect()
        yield mongodb.db
    except Exception as e:
        logger.error(f"Database connection error: {str(e)}")
        raise
    # Don't disconnect here as we're using a global connection pool
