"""Mock repository for testing."""

from typing import Dict, List, Optional
from datetime import datetime
import uuid

from app.domain.entities.funcionario import Funcionario
from app.domain.repositories.funcionario_repository import FuncionarioRepository


class MockFuncionarioRepository(FuncionarioRepository):
    """In-memory repository for testing."""

    def __init__(self):
        """Initialize with empty storage."""
        self.funcionarios: Dict[str, Funcionario] = {}

    async def buscar_por_email(self, email: str) -> Optional[Funcionario]:
        """Find employee by email."""
        for funcionario in self.funcionarios.values():
            if funcionario.email == email:
                return funcionario
        return None

    async def buscar_por_id(self, funcionario_id: str) -> Optional[Funcionario]:
        """Find employee by ID."""
        return self.funcionarios.get(funcionario_id)

    async def listar(
        self, departamento: Optional[str] = None, cargo: Optional[str] = None
    ) -> List[Funcionario]:
        """List employees with optional filters."""
        funcionarios = list(self.funcionarios.values())

        if departamento:
            funcionarios = [f for f in funcionarios if f.departamento == departamento]

        if cargo:
            funcionarios = [f for f in funcionarios if f.cargo == cargo]

        return funcionarios

    async def criar(self, funcionario: Funcionario) -> Funcionario:
        """Create a new employee."""
        # Generate ID if not provided
        if not funcionario.id:
            id_str = str(uuid.uuid4())
            funcionario = Funcionario(
                id=id_str,
                nome_completo=funcionario.nome_completo,
                email=funcionario.email,
                cargo=funcionario.cargo,
                data_admissao=funcionario.data_admissao or datetime.now(),
                telefone=funcionario.telefone,
                departamento=funcionario.departamento,
                ativo=funcionario.ativo,
            )

        self.funcionarios[funcionario.id] = funcionario
        return funcionario

    async def atualizar(self, funcionario: Funcionario) -> Funcionario:
        """Update an employee."""
        if funcionario.id not in self.funcionarios:
            raise ValueError(f"Funcionario {funcionario.id} not found")

        self.funcionarios[funcionario.id] = funcionario
        return funcionario

    async def deletar(self, funcionario_id: str) -> None:
        """Delete an employee."""
        if funcionario_id in self.funcionarios:
            del self.funcionarios[funcionario_id]
