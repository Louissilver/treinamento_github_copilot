"""Configuration module for the application."""

import os
from functools import lru_cache


class Settings:
    """Application settings."""

    MONGODB_URI: str = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    MONGODB_DB: str = os.getenv("MONGODB_DB", "funcionarios_db")
    MONGODB_COLLECTION: str = os.getenv("MONGODB_COLLECTION", "funcionarios")


@lru_cache()
def get_settings() -> Settings:
    """Get application settings singleton."""
    return Settings()
