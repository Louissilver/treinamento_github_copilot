"""Application exceptions module."""
from typing import Any, Dict, Optional

class AppException(Exception):
    """Base application exception."""
    def __init__(
        self,
        message: str,
        error_code: str,
        status_code: int = 400,
        details: Optional[Dict[str, Any]] = None
    ):
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.status_code = status_code
        self.details = details or {}

class ValidationError(AppException):
    """Validation error exception."""
    def __init__(self, errors: Dict[str, str]):
        super().__init__(
            message="Erro de validação",
            error_code="VALIDATION_ERROR",
            status_code=400,
            details={"errors": errors}
        )

class ResourceNotFoundError(AppException):
    """Resource not found error."""
    def __init__(self, resource: str, identifier: Any):
        super().__init__(
            message=f"{resource} não encontrado",
            error_code="RESOURCE_NOT_FOUND",
            status_code=404,
            details={
                "resource": resource,
                "identifier": str(identifier)
            }
        )

class BusinessError(AppException):
    """Business rule violation error."""
    def __init__(self, message: str, error_code: str = "BUSINESS_ERROR"):
        super().__init__(
            message=message,
            error_code=error_code,
            status_code=400
        )

class DatabaseError(AppException):
    """Database operation error."""
    def __init__(self, operation: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=f"Erro na operação de banco de dados: {operation}",
            error_code="DATABASE_ERROR",
            status_code=500,
            details=details
        )

class UnauthorizedError(AppException):
    """Unauthorized access error."""
    def __init__(self, message: str = "Acesso não autorizado"):
        super().__init__(
            message=message,
            error_code="UNAUTHORIZED",
            status_code=401
        )

class ConflictError(AppException):
    """Resource conflict error."""
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            error_code="CONFLICT",
            status_code=409,
            details=details
        )
