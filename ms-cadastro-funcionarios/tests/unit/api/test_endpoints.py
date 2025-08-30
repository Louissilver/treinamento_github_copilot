"""Test suite for API endpoints."""
import pytest
from datetime import datetime
from unittest.mock import AsyncMock
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.endpoints import router
from app.application.services.funcionario_service import FuncionarioService
from app.domain.entities.funcionario import Funcionario
from app.domain.exceptions.domain_exceptions import (
    FuncionarioNotFoundError,
    EmailDuplicateError,
    DeleteActiveEmployeeError
)

@pytest.fixture
def mock_service():
    """Fixture for service mock."""
    return AsyncMock(spec=FuncionarioService)

@pytest.fixture
def app(mock_service):
    """Fixture for FastAPI test application."""
    app = FastAPI()
    app.include_router(router, prefix="/api/v1")
    
    from app.api.v1.endpoints import get_service
    app.dependency_overrides[get_service] = lambda: mock_service
    return app

@pytest.fixture
def client(app):
    """Fixture for test client."""
    return TestClient(app)

@pytest.fixture
def funcionario_data():
    """Fixture for employee request data."""
    return {
        "nome_completo": "João da Silva",
        "email": "joao@exemplo.com",
        "cargo": "Desenvolvedor",
        "telefone": "11999999999",
        "departamento": "TI"
    }

@pytest.fixture
def funcionario_response():
    """Fixture for employee response data."""
    return {
        "id": "123",
        "nome_completo": "João da Silva",
        "email": "joao@exemplo.com",
        "cargo": "Desenvolvedor",
        "data_admissao": datetime.now().isoformat(),
        "telefone": "11999999999",
        "departamento": "TI",
        "ativo": True
    }

@pytest.mark.unit
class TestFuncionarioEndpoints:
    def test_criar_funcionario_sucesso(self, client, mock_service, funcionario_data, funcionario_response):
        """Should create employee with success."""
        mock_service.criar.return_value = funcionario_response
        
        response = client.post("/api/v1/funcionarios", json=funcionario_data)
        
        assert response.status_code == 201
        assert response.json()["email"] == funcionario_data["email"]
        mock_service.criar.assert_called_once()

    def test_criar_funcionario_email_duplicado(self, client, mock_service, funcionario_data):
        """Should return 409 when email exists."""
        mock_service.criar.side_effect = EmailDuplicateError("joao@exemplo.com")
        
        response = client.post("/api/v1/funcionarios", json=funcionario_data)
        
        assert response.status_code == 409

    def test_buscar_funcionario_sucesso(self, client, mock_service, funcionario_response):
        """Should find employee by ID."""
        mock_service.buscar_por_id.return_value = funcionario_response
        
        response = client.get("/api/v1/funcionarios/123")
        
        assert response.status_code == 200
        assert response.json()["id"] == "123"
        mock_service.buscar_por_id.assert_called_once_with("123")

    def test_buscar_funcionario_nao_encontrado(self, client, mock_service):
        """Should return 404 when employee not found."""
        mock_service.buscar_por_id.side_effect = FuncionarioNotFoundError("123")
        
        response = client.get("/api/v1/funcionarios/123")
        
        assert response.status_code == 404

    def test_listar_funcionarios(self, client, mock_service, funcionario_response):
        """Should list employees with filters."""
        mock_service.listar.return_value = [funcionario_response]
        
        response = client.get("/api/v1/funcionarios?departamento=TI")
        
        assert response.status_code == 200
        assert len(response.json()) == 1
        mock_service.listar.assert_called_once()

    def test_atualizar_funcionario_sucesso(self, client, mock_service, funcionario_response):
        """Should update employee data."""
        update_data = {"cargo": "Arquiteto"}
        expected_response = funcionario_response.copy()
        expected_response["cargo"] = "Arquiteto"
        mock_service.atualizar.return_value = expected_response
        
        response = client.patch("/api/v1/funcionarios/123", json=update_data)
        
        assert response.status_code == 200
        assert response.json()["cargo"] == "Arquiteto"
        mock_service.atualizar.assert_called_once()

    def test_deletar_funcionario_sucesso(self, client, mock_service):
        """Should delete employee."""
        response = client.delete("/api/v1/funcionarios/123")
        
        assert response.status_code == 204
        mock_service.deletar.assert_called_once_with("123")

    def test_deletar_funcionario_ativo(self, client, mock_service):
        """Should return 400 when trying to delete active employee."""
        mock_service.deletar.side_effect = DeleteActiveEmployeeError("123")
        
        response = client.delete("/api/v1/funcionarios/123")
        
        assert response.status_code == 400
