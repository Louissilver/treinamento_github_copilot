"""Prometheus metrics middleware for request tracking."""

from fastapi import FastAPI
from prometheus_client import Counter, Histogram
import time

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

# Metrics
REQUEST_COUNT = Counter(
    "http_request_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds", "HTTP request latency", ["method", "endpoint"]
)


def setup_metrics(app: FastAPI) -> None:
    """Add metrics endpoint to application."""
    from prometheus_client import CONTENT_TYPE_LATEST, generate_latest
    from starlette.responses import Response

    @app.get("/metrics")
    async def metrics():
        return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


class PrometheusMiddleware(BaseHTTPMiddleware):
    """
    Middleware for collecting Prometheus metrics.

    Tracks request count and latency by method and endpoint.
    """

    async def dispatch(self, request: Request, call_next):
        """
        Process request and record metrics.

        Args:
            request: The incoming request
            call_next: The next middleware or endpoint

        Returns:
            Response: The response from the endpoint
        """
        method = request.method
        path = request.url.path

        start_time = time.time()
        response = await call_next(request)
        end_time = time.time()

        # Record metrics
        REQUEST_COUNT.labels(
            method=method, endpoint=path, status=response.status_code
        ).inc()
        REQUEST_LATENCY.labels(method=method, endpoint=path).observe(
            end_time - start_time
        )

        return response
