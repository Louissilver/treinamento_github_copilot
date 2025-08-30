"""Metrics setup and configuration."""

from fastapi import FastAPI
from prometheus_client import Counter, Histogram

# Service-specific metrics
FUNCIONARIO_CREATED = Counter(
    "funcionario_created_total", "Total number of employees created"
)

FUNCIONARIO_UPDATED = Counter(
    "funcionario_updated_total", "Total number of employees updated"
)

FUNCIONARIO_DELETED = Counter(
    "funcionario_deleted_total", "Total number of employees deleted"
)


def setup_metrics(app: FastAPI) -> None:
    """Configure prometheus metrics for application."""
    from prometheus_client import make_wsgi_app
    from starlette.middleware.wsgi import WSGIMiddleware

    metrics_app = make_wsgi_app()
    app.mount("/metrics", WSGIMiddleware(metrics_app))
