"""Base validator module."""
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

class Validator(ABC):
    @abstractmethod
    def validate(self, value: Any) -> tuple[bool, Optional[str]]:
        """
        Validate a value.
        
        Args:
            value: The value to validate
            
        Returns:
            tuple[bool, Optional[str]]: (is_valid, error_message)
        """
        pass

class ValidationResult:
    def __init__(self, is_valid: bool = True, errors: Dict[str, str] = None):
        self.is_valid = is_valid
        self.errors = errors or {}
    
    def add_error(self, field: str, message: str) -> None:
        self.is_valid = False
        self.errors[field] = message
    
    def merge(self, other: 'ValidationResult') -> None:
        if not other.is_valid:
            self.is_valid = False
            self.errors.update(other.errors)
    
    def __bool__(self) -> bool:
        return self.is_valid
