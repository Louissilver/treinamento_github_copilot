"""Field validators module."""
import re
from datetime import datetime
from typing import Optional

from .base import Validator

class EmailValidator(Validator):
    def __init__(self):
        self.pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    
    def validate(self, value: str) -> tuple[bool, Optional[str]]:
        if not value:
            return False, "Email não pode ser vazio"
        if not isinstance(value, str):
            return False, "Email deve ser uma string"
        if not self.pattern.match(value):
            return False, "Email em formato inválido"
        return True, None

class PhoneValidator(Validator):
    def __init__(self):
        self.pattern = re.compile(r'^\+?[\d\s-]{10,}$')
    
    def validate(self, value: Optional[str]) -> tuple[bool, Optional[str]]:
        if value is None:
            return True, None
        if not isinstance(value, str):
            return False, "Telefone deve ser uma string"
        if not self.pattern.match(value):
            return False, "Telefone em formato inválido"
        return True, None

class DateValidator(Validator):
    def validate(self, value: datetime) -> tuple[bool, Optional[str]]:
        if not value:
            return False, "Data não pode ser vazia"
        if not isinstance(value, datetime):
            return False, "Data deve ser um objeto datetime"
        if value > datetime.now():
            return False, "Data não pode ser futura"
        return True, None

class NameValidator(Validator):
    def validate(self, value: str) -> tuple[bool, Optional[str]]:
        if not value:
            return False, "Nome não pode ser vazio"
        if not isinstance(value, str):
            return False, "Nome deve ser uma string"
        if len(value.strip()) < 3:
            return False, "Nome deve ter pelo menos 3 caracteres"
        if not value.replace(" ", "").isalpha():
            return False, "Nome deve conter apenas letras e espaços"
        return True, None

class DepartmentValidator(Validator):
    def validate(self, value: Optional[str]) -> tuple[bool, Optional[str]]:
        if value is None:
            return True, None
        if not isinstance(value, str):
            return False, "Departamento deve ser uma string"
        if len(value.strip()) < 2:
            return False, "Departamento deve ter pelo menos 2 caracteres"
        return True, None

class RoleValidator(Validator):
    def validate(self, value: str) -> tuple[bool, Optional[str]]:
        if not value:
            return False, "Cargo não pode ser vazio"
        if not isinstance(value, str):
            return False, "Cargo deve ser uma string"
        if len(value.strip()) < 2:
            return False, "Cargo deve ter pelo menos 2 caracteres"
        return True, None
