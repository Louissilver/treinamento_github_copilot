"""Configuration settings for the application using Pydantic BaseSettings."""
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    Attributes:
        MONGODB_URL: MongoDB connection string
        MONGODB_DB: Database name
        API_PREFIX: API route prefix
        DEBUG: Debug mode flag
        MONGODB_MAX_CONNECTIONS: Maximum number of MongoDB connections
        MONGODB_MIN_CONNECTIONS: Minimum number of MongoDB connections
        MONGODB_TIMEOUT_MS: MongoDB operation timeout in milliseconds
        MONGODB_MAX_IDLE_TIME_MS: Maximum connection idle time
    """
    
    # MongoDB Settings
    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DB: str = "funcionarios_db"
    MONGODB_MAX_CONNECTIONS: int = 10
    MONGODB_MIN_CONNECTIONS: int = 1
    MONGODB_TIMEOUT_MS: int = 5000
    MONGODB_MAX_IDLE_TIME_MS: int = 60000
    MONGODB_RETRY_WRITES: bool = True
    MONGODB_RETRY_READS: bool = True
    
    # API Settings
    API_PREFIX: str = "/api/v1"
    DEBUG: bool = False
    
    # Circuit Breaker Settings
    CIRCUIT_BREAKER_MAX_FAILURES: int = 3
    CIRCUIT_BREAKER_RESET_TIMEOUT: int = 60
    
    class Config:
        """Pydantic configuration class."""
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()
