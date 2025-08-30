import time
from typing import Dict, List

from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel

from app.infrastructure.logging.logger import get_logger
from app.infrastructure.logging.metrics import metrics

logger = get_logger(__name__)

class HealthStatus(BaseModel):
    status: str
    details: Dict[str, Dict]
    timestamp: float

class HealthCheck:
    def __init__(self, mongodb_client: AsyncIOMotorClient):
        self.mongodb_client = mongodb_client
        self.services = {
            "mongodb": self._check_mongodb,
        }
    
    async def check_health(self) -> HealthStatus:
        details = {}
        status = "healthy"
        timestamp = time.time()
        
        for service, check in self.services.items():
            try:
                await check()
                details[service] = {
                    "status": "healthy",
                    "message": "Service is healthy"
                }
            except Exception as e:
                status = "unhealthy"
                details[service] = {
                    "status": "unhealthy",
                    "message": str(e)
                }
                logger.error(f"Health check failed for {service}", exc_info=True)
        
        health_status = HealthStatus(
            status=status,
            details=details,
            timestamp=timestamp
        )
        
        # Update metrics
        metrics.set_db_connection_status(details["mongodb"]["status"] == "healthy")
        
        return health_status
    
    async def _check_mongodb(self) -> None:
        try:
            await self.mongodb_client.admin.command("ping")
        except Exception as e:
            raise Exception(f"MongoDB health check failed: {str(e)}")
