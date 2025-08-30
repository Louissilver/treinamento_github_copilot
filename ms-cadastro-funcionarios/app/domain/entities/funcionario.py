"""Employee entity module."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import re

from ..exceptions.domain_exceptions import InvalidFuncionarioDataError

@dataclass(frozen=True)
class Funcionario:
    """
    Funcionário entity representing an employee in the system.
    
    This is an immutable entity using dataclass with frozen=True to ensure
    that once created, the object cannot be modified. Any modifications
    should create a new instance.
    """
    id: Optional[str]
    nome_completo: str
    email: str
    cargo: str
    data_admissao: datetime
    telefone: Optional[str] = None
    departamento: Optional[str] = None
    ativo: bool = True

    def __post_init__(self):
        """Validate entity data after initialization."""
        self._validate()
    
    def _validate(self) -> None:
        """
        Validate the entity's data.
        
        Raises:
            InvalidFuncionarioDataError: If any validation fails.
        """
        if not self.nome_completo or len(self.nome_completo.strip()) < 3:
            raise InvalidFuncionarioDataError("Nome completo deve ter pelo menos 3 caracteres")
        
        if not self.email:
            raise InvalidFuncionarioDataError("Email é obrigatório")
        
        # Validação básica de email
        email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
        if not email_pattern.match(self.email):
            raise InvalidFuncionarioDataError("Email inválido")
        
        if not self.cargo or len(self.cargo.strip()) < 2:
            raise InvalidFuncionarioDataError("Cargo deve ter pelo menos 2 caracteres")
        
        if not self.data_admissao:
            raise InvalidFuncionarioDataError("Data de admissão é obrigatória")
        
        if self.telefone and not self._validate_telefone(self.telefone):
            raise InvalidFuncionarioDataError("Telefone inválido")

    def _validate_telefone(self, telefone: str) -> bool:
        """
        Validate phone number format.
        
        Args:
            telefone: Phone number to validate.
            
        Returns:
            bool: True if valid, False otherwise.
        """
        # Remove todos os caracteres não numéricos
        numeros = re.sub(r'\D', '', telefone)
        # Verifica se tem entre 10 e 11 dígitos (com ou sem DDD)
        return 10 <= len(numeros) <= 11

    def atualizar(self, 
                 nome_completo: Optional[str] = None,
                 cargo: Optional[str] = None,
                 telefone: Optional[str] = None,
                 departamento: Optional[str] = None) -> 'Funcionario':
        """
        Create a new instance with updated data.
        
        Since the entity is immutable, this method returns a new instance
        with the updated values.
        
        Args:
            nome_completo: New full name.
            cargo: New role.
            telefone: New phone number.
            departamento: New department.
            
        Returns:
            Funcionario: A new instance with updated values.
        """
        return Funcionario(
            id=self.id,
            nome_completo=nome_completo or self.nome_completo,
            email=self.email,  # email não pode ser alterado
            cargo=cargo or self.cargo,
            data_admissao=self.data_admissao,  # data de admissão não pode ser alterada
            telefone=telefone if telefone is not None else self.telefone,
            departamento=departamento if departamento is not None else self.departamento,
            ativo=self.ativo
        )

    def desativar(self) -> 'Funcionario':
        """
        Create a new instance with ativo=False.
        
        Returns:
            Funcionario: A new instance with ativo=False.
        """
        return Funcionario(
            id=self.id,
            nome_completo=self.nome_completo,
            email=self.email,
            cargo=self.cargo,
            data_admissao=self.data_admissao,
            telefone=self.telefone,
            departamento=self.departamento,
            ativo=False
        )
