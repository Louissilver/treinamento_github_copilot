"""Error handling middleware for the API."""
from fastapi import Request, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from pydantic import ValidationError as PydanticValidationError
from typing import Union, Dict, Any

from app.domain.exceptions.app_exceptions import AppException
from app.domain.exceptions.domain_exceptions import (
    DomainException,
    FuncionarioNotFoundError,
    EmailDuplicateError,
    DeleteActiveEmployeeError
)
from app.infrastructure.logging.logger import get_logger
from app.infrastructure.logging.metrics import metrics

logger = get_logger(__name__)

class ErrorHandler(BaseHTTPMiddleware):
    """Middleware for handling application errors."""
    
    async def dispatch(
        self,
        request: Request,
        call_next: RequestResponseEndpoint
    ) -> Union[JSONResponse, Any]:
        """
        Process request and handle any errors.
        
        Args:
            request: FastAPI request
            call_next: Next middleware/endpoint
            
        Returns:
            Response object
        """
        try:
            return await call_next(request)
            
        except AppException as e:
            # Log application errors
            logger.error(
                f"Application error: {str(e)}",
                extra={
                    "error_code": e.error_code,
                    "status_code": e.status_code,
                    "details": e.details,
                    "path": request.url.path
                }
            )
            
            # Track error metrics
            metrics.track_error(e.error_code)
            
            return JSONResponse(
                status_code=e.status_code,
                content={
                    "error": {
                        "code": e.error_code,
                        "message": str(e),
                        "details": e.details
                    }
                }
            )
            
        except PydanticValidationError as e:
            # Transform Pydantic validation errors
            errors = {
                err["loc"][-1]: err["msg"]
                for err in e.errors()
            }
            
            logger.warning(
                "Validation error",
                extra={
                    "errors": errors,
                    "path": request.url.path
                }
            )
            
            metrics.track_error("VALIDATION_ERROR")
            
            return JSONResponse(
                status_code=400,
                content={
                    "error": {
                        "code": "VALIDATION_ERROR",
                        "message": "Erro de validação dos dados",
                        "details": {"errors": errors}
                    }
                }
            )
            
        except FuncionarioNotFoundError as e:
            metrics.track_error("FUNCIONARIO_NOT_FOUND")
            return self._error_response(
                status.HTTP_404_NOT_FOUND,
                "FUNCIONARIO_NOT_FOUND",
                str(e)
            )
        
        except EmailDuplicateError as e:
            metrics.track_error("EMAIL_DUPLICATE")
            return self._error_response(
                status.HTTP_409_CONFLICT,
                "EMAIL_DUPLICATE",
                str(e)
            )
            
        except DeleteActiveEmployeeError as e:
            metrics.track_error("ACTIVE_EMPLOYEE_DELETE")
            return self._error_response(
                status.HTTP_409_CONFLICT,
                "ACTIVE_EMPLOYEE_DELETE",
                str(e)
            )
            
        except DomainException as e:
            metrics.track_error("VALIDATION_ERROR")
            return self._error_response(
                status.HTTP_400_BAD_REQUEST,
                "VALIDATION_ERROR",
                str(e)
            )
            
        except Exception as e:
            # Log unexpected errors
            logger.exception(
                "Unexpected error",
                extra={"path": request.url.path}
            )
            
            metrics.track_error("INTERNAL_SERVER_ERROR")
            
            return self._error_response(
                status.HTTP_500_INTERNAL_SERVER_ERROR,
                "INTERNAL_SERVER_ERROR",
                "Um erro interno ocorreu. Por favor, tente novamente mais tarde."
            )

    def _error_response(
        self,
        status_code: int,
        error_code: str,
        message: str,
        details: Dict[str, Any] = None
    ) -> JSONResponse:
        """
        Create standardized error response.
        
        Args:
            status_code: HTTP status code
            error_code: Application error code
            message: Error message
            details: Additional error details
            
        Returns:
            JSONResponse: Formatted error response
        """
        return JSONResponse(
            status_code=status_code,
            content={
                "error": {
                    "code": error_code,
                    "message": message,
                    "details": details or {}
                }
            }
        )
    ) -> JSONResponse:
        """
        Create standardized error response.
        
        Args:
            status_code: HTTP status code
            error_code: Application error code
            message: Error message
            
        Returns:
            JSONResponse: Formatted error response
        """
        content: Dict[str, Any] = {
            "error": {
                "code": error_code,
                "message": message
            }
        }
        
        return JSONResponse(
            status_code=status_code,
            content=content
        )
