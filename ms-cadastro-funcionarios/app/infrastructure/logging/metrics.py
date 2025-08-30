from prometheus_client import Counter, Histogram, Gauge
from prometheus_client.metrics import MetricWrapperBase
from typing import Dict, Optional

# Request metrics
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["method", "endpoint"]
)

# Database metrics
DB_OPERATION_LATENCY = Histogram(
    "db_operation_duration_seconds",
    "Database operation latency in seconds",
    ["operation", "collection"]
)

DB_CONNECTION_STATUS = Gauge(
    "db_connection_status",
    "Database connection status (1=connected, 0=disconnected)"
)

# Application metrics
ACTIVE_USERS = Gauge(
    "active_users",
    "Number of active users in the system"
)

ERROR_COUNT = Counter(
    "error_count_total",
    "Total number of errors",
    ["type"]
)

class MetricsTracker:
    def __init__(self):
        self._metrics: Dict[str, MetricWrapperBase] = {
            "request_count": REQUEST_COUNT,
            "request_latency": REQUEST_LATENCY,
            "db_operation_latency": DB_OPERATION_LATENCY,
            "db_connection_status": DB_CONNECTION_STATUS,
            "active_users": ACTIVE_USERS,
            "error_count": ERROR_COUNT
        }
    
    def track_request(self, method: str, endpoint: str, status: int, duration: float) -> None:
        self._metrics["request_count"].labels(method=method, endpoint=endpoint, status=status).inc()
        self._metrics["request_latency"].labels(method=method, endpoint=endpoint).observe(duration)
    
    def track_db_operation(self, operation: str, collection: str, duration: float) -> None:
        self._metrics["db_operation_latency"].labels(operation=operation, collection=collection).observe(duration)
    
    def set_db_connection_status(self, is_connected: bool) -> None:
        self._metrics["db_connection_status"].set(1 if is_connected else 0)
    
    def track_error(self, error_type: str) -> None:
        self._metrics["error_count"].labels(type=error_type).inc()
    
    def update_active_users(self, count: int) -> None:
        self._metrics["active_users"].set(count)

metrics = MetricsTracker()
