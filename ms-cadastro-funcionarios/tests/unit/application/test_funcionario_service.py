"""Test cases for FuncionarioService."""

import pytest
from datetime import datetime
from unittest.mock import Mock, AsyncMock
from app.application.services.funcionario_service import FuncionarioService
from app.application.dtos.funcionario_dto import FuncionarioCreate
from app.domain.entities.funcionario import Funcionario
from app.domain.exceptions.domain_exceptions import (
    FuncionarioNotFoundError,
    EmailDuplicateError,
)


@pytest.fixture
def mock_repository():
    """Create a mock repository."""
    repository = Mock()
    repository.buscar_por_email = AsyncMock()
    repository.buscar_por_id = AsyncMock()
    repository.criar = AsyncMock()
    repository.atualizar = AsyncMock()
    repository.deletar = AsyncMock()
    repository.listar = AsyncMock()
    return repository


@pytest.fixture
def service(mock_repository):
    """Create a FuncionarioService instance with mock repository."""
    return FuncionarioService(mock_repository)


@pytest.mark.asyncio
async def test_create_funcionario_success(service, mock_repository):
    """Test successful funcionario creation."""
    # Setup
    mock_repository.buscar_por_email.return_value = None
    data = {
        "nome_completo": "João Silva",
        "email": "joao@example.com",
        "cargo": "Desenvolvedor",
        "data_admissao": datetime.now(),
        "telefone": "1234567890",
        "departamento": "TI",
    }
    expected_funcionario = Funcionario(
        id="generated-id",
        nome_completo=data["nome_completo"],
        email=data["email"],
        cargo=data["cargo"],
        data_admissao=data["data_admissao"],
        telefone=data["telefone"],
        departamento=data["departamento"],
    )
    mock_repository.criar.return_value = expected_funcionario

    # Execute
    funcionario = await service.criar(FuncionarioCreate(**data))

    # Assert
    assert funcionario.nome_completo == data["nome_completo"]
    assert funcionario.email == data["email"]
    mock_repository.criar.assert_called_once()


@pytest.mark.asyncio
async def test_create_funcionario_duplicate_email(service, mock_repository):
    """Test funcionario creation with duplicate email."""
    # Setup
    mock_repository.buscar_por_email.return_value = Funcionario(
        id=None,
        nome_completo="Existing User",
        email="joao@example.com",
        cargo="Desenvolvedor",
        data_admissao=datetime.now(),
    )

    # Execute and Assert
    with pytest.raises(EmailDuplicateError):
        await service.criar(
            FuncionarioCreate(
                nome_completo="João Silva",
                email="joao@example.com",
                cargo="Desenvolvedor",
                data_admissao=datetime.now(),
            )
        )


@pytest.mark.asyncio
async def test_get_funcionario_by_id_success(service, mock_repository):
    """Test successful funcionario retrieval by ID."""
    # Setup
    mock_funcionario = Funcionario(
        id="some-id",
        nome_completo="João Silva",
        email="joao@example.com",
        cargo="Desenvolvedor",
        data_admissao=datetime.now(),
        telefone="1234567890",
        departamento="TI",
    )
    mock_repository.buscar_por_id.return_value = mock_funcionario

    # Execute
    funcionario = await service.buscar_por_id("some-id")

    # Assert
    assert funcionario.id == mock_funcionario.id
    assert funcionario.nome_completo == mock_funcionario.nome_completo
    assert funcionario.email == mock_funcionario.email
    assert funcionario.cargo == mock_funcionario.cargo
    mock_repository.buscar_por_id.assert_called_once_with("some-id")


@pytest.mark.asyncio
async def test_get_funcionario_by_id_not_found(service, mock_repository):
    """Test funcionario retrieval with non-existent ID."""
    # Setup
    mock_repository.buscar_por_id.return_value = None

    # Execute and Assert
    with pytest.raises(FuncionarioNotFoundError):
        await service.buscar_por_id("non-existent-id")
