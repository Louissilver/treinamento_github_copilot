"""Business rules validator module."""
from typing import Optional
from datetime import datetime

from app.domain.entities.funcionario import Funcionario
from app.domain.repositories.funcionario_repository import FuncionarioRepository
from .base import ValidationResult
from .field_validators import (
    EmailValidator,
    PhoneValidator,
    DateValidator,
    NameValidator,
    DepartmentValidator,
    RoleValidator
)

class FuncionarioBusinessValidator:
    def __init__(self, repository: FuncionarioRepository):
        self.repository = repository
        self.email_validator = EmailValidator()
        self.phone_validator = PhoneValidator()
        self.date_validator = DateValidator()
        self.name_validator = NameValidator()
        self.department_validator = DepartmentValidator()
        self.role_validator = RoleValidator()
    
    async def validate_create(
        self,
        nome_completo: str,
        email: str,
        cargo: str,
        data_admissao: datetime,
        telefone: Optional[str] = None,
        departamento: Optional[str] = None
    ) -> ValidationResult:
        result = ValidationResult()
        
        # Field validations
        self._validate_field(result, "nome_completo", self.name_validator, nome_completo)
        self._validate_field(result, "email", self.email_validator, email)
        self._validate_field(result, "cargo", self.role_validator, cargo)
        self._validate_field(result, "data_admissao", self.date_validator, data_admissao)
        self._validate_field(result, "telefone", self.phone_validator, telefone)
        self._validate_field(result, "departamento", self.department_validator, departamento)
        
        # Business rules
        if result.is_valid:
            # Check email uniqueness
            existing = await self.repository.find_by_email(email)
            if existing:
                result.add_error("email", "Email já cadastrado")
        
        return result
    
    async def validate_update(
        self,
        funcionario_id: str,
        nome_completo: Optional[str] = None,
        cargo: Optional[str] = None,
        telefone: Optional[str] = None,
        departamento: Optional[str] = None
    ) -> ValidationResult:
        result = ValidationResult()
        
        # Check if employee exists
        existing = await self.repository.find_by_id(funcionario_id)
        if not existing:
            result.add_error("id", "Funcionário não encontrado")
            return result
        
        # Field validations
        if nome_completo is not None:
            self._validate_field(result, "nome_completo", self.name_validator, nome_completo)
        if cargo is not None:
            self._validate_field(result, "cargo", self.role_validator, cargo)
        if telefone is not None:
            self._validate_field(result, "telefone", self.phone_validator, telefone)
        if departamento is not None:
            self._validate_field(result, "departamento", self.department_validator, departamento)
        
        return result
    
    async def validate_delete(self, funcionario_id: str) -> ValidationResult:
        result = ValidationResult()
        
        # Check if employee exists and can be deleted
        funcionario = await self.repository.find_by_id(funcionario_id)
        if not funcionario:
            result.add_error("id", "Funcionário não encontrado")
        elif funcionario.ativo:
            result.add_error("ativo", "Não é possível excluir um funcionário ativo")
        
        return result
    
    def _validate_field(
        self,
        result: ValidationResult,
        field_name: str,
        validator: EmailValidator,
        value: any
    ) -> None:
        is_valid, error = validator.validate(value)
        if not is_valid:
            result.add_error(field_name, error)
