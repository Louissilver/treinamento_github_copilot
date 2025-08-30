"""DTOs for the employee registration service."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, validator

class FuncionarioBase(BaseModel):
    """Base DTO with common employee fields."""
    nome_completo: str = Field(..., min_length=3, description="Nome completo do funcionário")
    email: EmailStr = Field(..., description="Email do funcionário (único)")
    cargo: str = Field(..., min_length=2, description="Cargo do funcionário")
    telefone: Optional[str] = Field(None, description="Telefone do funcionário")
    departamento: Optional[str] = Field(None, description="Departamento do funcionário")

    @validator('nome_completo')
    def validate_nome_completo(cls, v):
        """Validate nome_completo format."""
        if not v.strip():
            raise ValueError("Nome completo não pode estar vazio")
        return v.strip()

    @validator('telefone')
    def validate_telefone(cls, v):
        """Validate phone number format if provided."""
        if v:
            # Remove todos os caracteres não numéricos
            numeros = ''.join(filter(str.isdigit, v))
            if not (10 <= len(numeros) <= 11):
                raise ValueError("Telefone deve ter entre 10 e 11 dígitos")
            return numeros
        return v

class FuncionarioCreate(FuncionarioBase):
    """DTO for creating a new employee."""
    class Config:
        """Pydantic config class."""
        json_schema_extra = {
            "example": {
                "nome_completo": "João da Silva",
                "email": "joao.silva@empresa.com",
                "cargo": "Desenvolvedor",
                "telefone": "11999887766",
                "departamento": "Tecnologia"
            }
        }

class FuncionarioUpdate(BaseModel):
    """DTO for updating an existing employee."""
    id: Optional[str] = Field(None, description="ID do funcionário")
    nome_completo: Optional[str] = Field(None, min_length=3)
    cargo: Optional[str] = Field(None, min_length=2)
    telefone: Optional[str] = None
    departamento: Optional[str] = None

    @validator('nome_completo')
    def validate_nome_completo(cls, v):
        """Validate nome_completo format if provided."""
        if v is not None:
            if not v.strip():
                raise ValueError("Nome completo não pode estar vazio")
            return v.strip()
        return v

    @validator('telefone')
    def validate_telefone(cls, v):
        """Validate phone number format if provided."""
        if v is not None:
            if not v:
                return None
            # Remove todos os caracteres não numéricos
            numeros = ''.join(filter(str.isdigit, v))
            if not (10 <= len(numeros) <= 11):
                raise ValueError("Telefone deve ter entre 10 e 11 dígitos")
            return numeros
        return v

    class Config:
        """Pydantic config class."""
        json_schema_extra = {
            "example": {
                "nome_completo": "João da Silva Santos",
                "cargo": "Desenvolvedor Senior",
                "telefone": "11999887766",
                "departamento": "Arquitetura"
            }
        }

class FuncionarioResponse(FuncionarioBase):
    """DTO for employee response data."""
    id: str = Field(..., description="ID do funcionário")
    data_admissao: datetime = Field(..., description="Data de admissão do funcionário")
    ativo: bool = Field(..., description="Status do funcionário")

    class Config:
        """Pydantic config class."""
        json_schema_extra = {
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "nome_completo": "João da Silva",
                "email": "joao.silva@empresa.com",
                "cargo": "Desenvolvedor",
                "telefone": "11999887766",
                "departamento": "Tecnologia",
                "data_admissao": "2025-08-29T00:00:00",
                "ativo": True
            }
        }

class FuncionarioFilter(BaseModel):
    """DTO for filtering employees in list operations."""
    departamento: Optional[str] = Field(None, description="Filtrar por departamento")
    cargo: Optional[str] = Field(None, description="Filtrar por cargo")
