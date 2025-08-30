"""Main module for FastAPI application."""

import logging

from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from starlette.middleware.cors import CORSMiddleware

from app.api.v1.endpoints import router as api_router
from app.infrastructure.config import get_settings
from app.infrastructure.logging.logger import configure_logging
from app.infrastructure.metrics.middleware import PrometheusMiddleware
from app.infrastructure.metrics.metrics import setup_metrics

# Configure logging
configure_logging()
logger = logging.getLogger(__name__)


async def init_mongodb():
    """Initialize MongoDB connection and create collection if needed."""
    try:
        settings = get_settings()
        client = AsyncIOMotorClient(settings.MONGODB_URI)
        db = client[settings.MONGODB_DB]

        # Test connection
        await client.admin.command("ping")
        logger.info("Successfully connected to MongoDB")

        # Create collection if it doesn't exist
        collections = await db.list_collection_names()
        if settings.MONGODB_COLLECTION not in collections:
            await db.create_collection(settings.MONGODB_COLLECTION)
            logger.info(
                f"Collection {settings.MONGODB_COLLECTION} created successfully"
            )
    except Exception as e:
        logger.error(f"Error connecting to MongoDB: {str(e)}")
        raise


# Create FastAPI application
app = FastAPI(
    title="Serviço de Cadastro de Funcionários",
    description="API para gerenciamento de funcionários",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add Prometheus middleware
app.add_middleware(PrometheusMiddleware)

# Configure metrics endpoint
setup_metrics(app)

# Include API router
app.include_router(api_router, prefix="/api/v1")


# Add startup event to initialize MongoDB
@app.on_event("startup")
async def startup_event():
    """Initialize MongoDB on startup."""
    logger.info("Starting up application")
    await init_mongodb()


# Add health check endpoint
@app.get("/health", include_in_schema=True)
async def health_check():
    """Health check endpoint."""
    logger.info("Health check called at /health")
    return {"status": "healthy"}


@app.on_event("shutdown")
async def shutdown_event():
    """Run shutdown tasks."""
    logger.info("Shutting down application")
