"""Test suite for MongoDB repository implementation."""
import pytest
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock
from motor.motor_asyncio import AsyncIOMotorDatabase, AsyncIOMotorCollection
from pymongo.errors import DuplicateKeyError
from bson import ObjectId

from app.domain.entities.funcionario import Funcionario
from app.infrastructure.repositories.mongo_repository import MongoFuncionarioRepository

@pytest.fixture
def mock_collection():
    """Fixture for MongoDB collection mock."""
    collection = AsyncMock(spec=AsyncIOMotorCollection)
    return collection

@pytest.fixture
def mock_db(mock_collection):
    """Fixture for MongoDB database mock."""
    db = AsyncMock(spec=AsyncIOMotorDatabase)
    db.funcionarios = mock_collection
    return db

@pytest.fixture
def funcionario_doc():
    """Fixture for employee document."""
    return {
        "_id": ObjectId(),
        "id": "123",
        "nome_completo": "João da Silva",
        "email": "joao@exemplo.com",
        "cargo": "Desenvolvedor",
        "data_admissao": datetime.now(),
        "telefone": "11999999999",
        "departamento": "TI",
        "ativo": True
    }

@pytest.fixture
def funcionario():
    """Fixture for domain entity."""
    return Funcionario(
        id="123",
        nome_completo="João da Silva",
        email="joao@exemplo.com",
        cargo="Desenvolvedor",
        data_admissao=datetime.now(),
        telefone="11999999999",
        departamento="TI",
        ativo=True
    )

@pytest.mark.unit
class TestMongoFuncionarioRepository:
    async def test_criar_funcionario(self, mock_db, funcionario):
        """Should create a new employee document."""
        # Set up mocks
        mock_collection = AsyncMock()
        inserted_id = ObjectId()
        mock_collection.insert_one.return_value = AsyncMock()
        mock_collection.insert_one.return_value.inserted_id = inserted_id
        mock_collection.find_one.return_value = {
            "_id": inserted_id,
            "nome_completo": funcionario.nome_completo,
            "email": funcionario.email,
            "cargo": funcionario.cargo,
            "data_admissao": funcionario.data_admissao,
            "telefone": funcionario.telefone,
            "departamento": funcionario.departamento,
            "ativo": funcionario.ativo
        }
        mock_db.funcionarios = mock_collection

        # Execute and assert
        repo = MongoFuncionarioRepository(mock_db)
        created = await repo.criar(funcionario)
        
        assert isinstance(created, Funcionario)
        assert created.id == str(inserted_id)
        mock_collection.insert_one.assert_called_once()

    async def test_criar_funcionario_email_duplicado(self, mock_db, funcionario):
        """Should raise error when email already exists."""
        mock_collection = AsyncMock()
        mock_collection.insert_one.side_effect = DuplicateKeyError("E11000 duplicate key error")
        mock_db.funcionarios = mock_collection
        
        repo = MongoFuncionarioRepository(mock_db)
        with pytest.raises(DuplicateKeyError):
            await repo.criar(funcionario)

    async def test_buscar_por_id(self, mock_db, funcionario_doc):
        """Should find employee by ID."""
        mock_collection = AsyncMock()
        # Add id field to the document
        funcionario_doc['id'] = "123"
        mock_collection.find_one.return_value = funcionario_doc
        mock_db.funcionarios = mock_collection

        repo = MongoFuncionarioRepository(mock_db)
        found = await repo.buscar_por_id("123")

        assert isinstance(found, Funcionario)
        assert found.id == "123"  # Verify the id field is used, not _id
        mock_collection.find_one.assert_called_once_with({"id": "123"})

    async def test_buscar_por_id_nao_encontrado(self, mock_db):
        """Should return None when employee is not found."""
        mock_collection = AsyncMock()
        mock_collection.find_one.return_value = None
        mock_db.funcionarios = mock_collection
        
        repo = MongoFuncionarioRepository(mock_db)
        found = await repo.buscar_por_id("123")
        
        assert found is None
        mock_db.funcionarios.find_one.assert_called_once_with({"id": "123"})

    async def test_buscar_por_email(self, mock_db, funcionario_doc):
        """Should find employee by email."""
        # Set up mocks
        mock_collection = AsyncMock()
        mock_collection.find_one.return_value = funcionario_doc
        mock_db.funcionarios = mock_collection
        
        repo = MongoFuncionarioRepository(mock_db)
        found = await repo.buscar_por_email("joao@exemplo.com")
        
        assert isinstance(found, Funcionario)
        assert found.email == "joao@exemplo.com"
        mock_collection.find_one.assert_called_once_with({"email": "joao@exemplo.com"})

    async def test_listar_funcionarios(self, mock_db, funcionario_doc):
        """Should list employees with optional filters."""
        mock_collection = AsyncMock()
        mock_collection.find = AsyncMock(return_value=mock_collection)
        mock_collection.to_list = AsyncMock(return_value=[funcionario_doc])
        mock_db.funcionarios = mock_collection

        repo = MongoFuncionarioRepository(mock_db)
        found = await repo.listar(departamento="TI")
        
        assert isinstance(found, list)
        assert len(found) == 1
        assert isinstance(found[0], Funcionario)
        mock_collection.find.assert_called_once_with({"departamento": "TI"})
        mock_collection.to_list.assert_called_once_with(10)

    async def test_atualizar_funcionario(self, mock_db, funcionario, funcionario_doc):
        """Should update employee document."""
        # Set up mocks
        mock_collection = AsyncMock()
        
        # Create updated document with updated fields
        updated_doc = funcionario_doc.copy()
        updated_doc['id'] = "123"
        updated_doc['nome_completo'] = "João da Silva Atualizado"
        updated_doc['cargo'] = "Arquiteto"
        
        mock_collection.find_one_and_update.return_value = updated_doc
        mock_db.funcionarios = mock_collection

        repo = MongoFuncionarioRepository(mock_db)

        # Since Funcionario is immutable, we create a new instance with the updated data
        updated_funcionario = Funcionario(
            id=funcionario.id,
            nome_completo="João da Silva Atualizado",
            email=funcionario.email,
            cargo="Arquiteto",
            data_admissao=funcionario.data_admissao,
            telefone=funcionario.telefone,
            departamento=funcionario.departamento,
            ativo=funcionario.ativo
        )

        updated = await repo.atualizar(updated_funcionario)

        assert isinstance(updated, Funcionario)
        assert updated.id == "123"
        assert updated.nome_completo == "João da Silva Atualizado"
        assert updated.cargo == "Arquiteto"
        mock_collection.find_one_and_update.assert_called_once_with(
            {"id": funcionario.id},
            {"$set": {
                "nome_completo": "João da Silva Atualizado",
                "email": updated_funcionario.email,
                "cargo": "Arquiteto",
                "data_admissao": updated_funcionario.data_admissao,
                "telefone": updated_funcionario.telefone,
                "departamento": updated_funcionario.departamento,
                "ativo": updated_funcionario.ativo
            }},
            return_document=True
        )

    async def test_deletar_funcionario(self, mock_db):
        """Should delete employee document."""
        mock_collection = AsyncMock()
        mock_collection.delete_one.return_value = AsyncMock(deleted_count=1)
        mock_db.funcionarios = mock_collection
        
        repo = MongoFuncionarioRepository(mock_db)
        await repo.deletar("123")
        
        mock_collection.delete_one.assert_called_once_with({"id": "123"})
