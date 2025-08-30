"""Main application module."""
import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from prometheus_client import make_asgi_app
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.api.routes import funcionario_routes
from app.api.middleware.error_handler import ErrorHandler
from app.infrastructure.database.mongodb import mongodb
from app.infrastructure.config.settings import settings
from app.infrastructure.logging.logger import setup_logging, get_logger
from app.infrastructure.logging.middleware import RequestTracingMiddleware
from app.infrastructure.logging.metrics import metrics
from app.infrastructure.logging.health import HealthCheck

# Configure logging
setup_logging(level="INFO")
logger = get_logger(__name__)

# Create FastAPI application
app = FastAPI(
    title="API de Cadastro de Funcionários",
    description="API para gerenciamento de cadastro de funcionários",
    version="1.0.0",
    docs_url=f"{settings.API_PREFIX}/docs",
    redoc_url=f"{settings.API_PREFIX}/redoc",
    openapi_url=f"{settings.API_PREFIX}/openapi.json"
)

# Rate limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Create metrics app
metrics_app = make_asgi_app()

# Create health check
health_checker = None

# Middleware
app.add_middleware(RequestTracingMiddleware)
app.add_middleware(ErrorHandler)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["*"] if settings.DEBUG else ["localhost", "127.0.0.1"]
)

# Event handlers
@app.on_event("startup")
async def startup_event():
    """Initialize application resources."""
    try:
        await mongodb.connect()
        global health_checker
        health_checker = HealthCheck(mongodb.client)
        metrics.set_db_connection_status(True)
        logger.info("Application started successfully")
    except Exception as e:
        metrics.track_error("startup_failure")
        logger.error(f"Failed to start application: {str(e)}")
        raise

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup application resources."""
    try:
        await mongodb.disconnect()
        metrics.set_db_connection_status(False)
        logger.info("Application shut down successfully")
    except Exception as e:
        metrics.track_error("shutdown_failure")
        logger.error(f"Error during shutdown: {str(e)}")

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    try:
        health_status = await health_checker.check_health()
        status_code = 200 if health_status.status == "healthy" else 503
        return JSONResponse(
            status_code=status_code,
            content=health_status.dict()
        )
    except Exception as e:
        metrics.track_error("health_check_failure")
        logger.error("Health check failed", exc_info=True)
        return JSONResponse(
            status_code=503,
            content={
                "status": "unhealthy",
                "details": {"error": str(e)},
                "timestamp": time.time()
            }
        )

# Metrics endpoint
app.mount("/metrics", metrics_app)

# Include routers with prefix
app.include_router(
    funcionario_routes.router,
    prefix=settings.API_PREFIX
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info" if settings.DEBUG else "warning"
    )
