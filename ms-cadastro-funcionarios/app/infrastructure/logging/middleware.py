import time
import uuid
from contextvars import ContextVar
from typing import Optional

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.responses import Response

from app.infrastructure.logging.logger import get_logger
from app.infrastructure.logging.metrics import metrics

request_id_context: ContextVar[str] = ContextVar("request_id", default="")
correlation_id_context: ContextVar[str] = ContextVar("correlation_id", default="")
logger = get_logger(__name__)

class RequestTracingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # Generate or get request and correlation IDs
        request_id = str(uuid.uuid4())
        correlation_id = request.headers.get("X-Correlation-ID", str(uuid.uuid4()))
        
        # Set context variables
        request_id_context.set(request_id)
        correlation_id_context.set(correlation_id)
        
        # Start timing
        start_time = time.time()
        
        try:
            # Add tracking headers to request state
            request.state.request_id = request_id
            request.state.correlation_id = correlation_id
            
            # Log request
            logger.info(
                "Request started",
                extra={
                    "request_id": request_id,
                    "correlation_id": correlation_id,
                    "method": request.method,
                    "url": str(request.url),
                    "client_host": request.client.host if request.client else None
                }
            )
            
            # Process request
            response = await call_next(request)
            
            # Calculate duration
            duration = time.time() - start_time
            
            # Track metrics
            metrics.track_request(
                method=request.method,
                endpoint=request.url.path,
                status=response.status_code,
                duration=duration
            )
            
            # Add tracking headers to response
            response.headers["X-Request-ID"] = request_id
            response.headers["X-Correlation-ID"] = correlation_id
            
            # Log response
            logger.info(
                "Request completed",
                extra={
                    "request_id": request_id,
                    "correlation_id": correlation_id,
                    "method": request.method,
                    "url": str(request.url),
                    "status_code": response.status_code,
                    "duration": duration
                }
            )
            
            return response
            
        except Exception as e:
            # Track error
            metrics.track_error(error_type=type(e).__name__)
            
            # Log error
            logger.exception(
                "Request failed",
                extra={
                    "request_id": request_id,
                    "correlation_id": correlation_id,
                    "method": request.method,
                    "url": str(request.url)
                }
            )
            raise
            
        finally:
            # Reset context variables
            request_id_context.set("")
            correlation_id_context.set("")

def get_request_id() -> str:
    return request_id_context.get()

def get_correlation_id() -> str:
    return correlation_id_context.get()
