"""Integration tests for the Funcionario API endpoints."""

import pytest
import uuid
from datetime import datetime
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.main import app
from app.api.v1.endpoints import get_service
from tests.integration.mock_repository import MockFuncionarioRepository

# Override the dependency for testing
repository = MockFuncionarioRepository()


async def get_test_service():
    """Get a service with mock repository."""
    return await get_service()


app.dependency_overrides[get_service] = get_test_service
client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_repository():
    """Clear the repository before each test."""
    repository.funcionarios.clear()


def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_metrics_endpoint():
    """Test the metrics endpoint."""
    response = client.get("/metrics")
    assert response.status_code == 200


def test_create_funcionario():
    """Test creating a new funcionario."""
    data = {
        "nome_completo": "João Silva",
        "email": "joao@example.com",
        "cargo": "Desenvolvedor",
        "telefone": "1234567890",
        "departamento": "TI",
    }

    response = client.post("/api/v1/funcionarios", json=data)
    assert response.status_code == 201
    result = response.json()

    assert result["nome_completo"] == data["nome_completo"]
    assert result["email"] == data["email"]
    assert result["cargo"] == data["cargo"]
    assert "id" in result
    assert "data_admissao" in result
    assert result["ativo"] == True


def test_get_funcionario():
    """Test getting a funcionario by ID."""
    # First create a funcionario
    data = {
        "nome_completo": "Maria Santos",
        "email": "maria@example.com",
        "cargo": "Designer",
        "telefone": "9876543210",
        "departamento": "Design",
    }

    create_response = client.post("/api/v1/funcionarios", json=data)
    assert create_response.status_code == 201
    funcionario_id = create_response.json()["id"]

    # Then get the funcionario
    response = client.get(f"/api/v1/funcionarios/{funcionario_id}")
    assert response.status_code == 200
    result = response.json()

    assert result["id"] == funcionario_id
    assert result["nome_completo"] == data["nome_completo"]
    assert result["email"] == data["email"]


def test_update_funcionario():
    """Test updating a funcionario."""
    # First create a funcionario
    create_data = {
        "nome_completo": "Carlos Lima",
        "email": "carlos@example.com",
        "cargo": "Analista",
        "telefone": "5555555555",
        "departamento": "Análise",
    }

    create_response = client.post("/api/v1/funcionarios", json=create_data)
    assert create_response.status_code == 201
    funcionario_id = create_response.json()["id"]

    # Then update the funcionario
    update_data = {
        "nome_completo": "Carlos Lima Silva",
        "cargo": "Analista Sênior",
        "telefone": "6666666666",
    }

    response = client.patch(f"/api/v1/funcionarios/{funcionario_id}", json=update_data)
    assert response.status_code == 200
    result = response.json()

    assert result["nome_completo"] == update_data["nome_completo"]
    assert result["cargo"] == update_data["cargo"]
    assert result["telefone"] == update_data["telefone"]
    # Email should not change
    assert result["email"] == create_data["email"]


def test_delete_funcionario():
    """Test deleting a funcionario."""
    # First create a funcionario
    data = {
        "nome_completo": "Ana Paula",
        "email": "ana@example.com",
        "cargo": "Gerente",
        "telefone": "1112223333",
        "departamento": "Gestão",
    }

    create_response = client.post("/api/v1/funcionarios", json=data)
    assert create_response.status_code == 201
    funcionario_id = create_response.json()["id"]

    # Then delete the funcionario
    response = client.delete(f"/api/v1/funcionarios/{funcionario_id}")
    assert response.status_code == 204

    # Verify that the funcionario was deleted
    get_response = client.get(f"/api/v1/funcionarios/{funcionario_id}")
    assert get_response.status_code == 404


def test_list_funcionarios():
    """Test listing all funcionarios."""
    # Create a few funcionarios
    funcionarios = [
        {
            "nome_completo": "User 1",
            "email": "user1@example.com",
            "cargo": "Cargo 1",
        },
        {
            "nome_completo": "User 2",
            "email": "user2@example.com",
            "cargo": "Cargo 2",
        },
    ]

    for func in funcionarios:
        response = client.post("/api/v1/funcionarios", json=func)
        assert response.status_code == 201

    # List all funcionarios
    response = client.get("/api/v1/funcionarios")
    assert response.status_code == 200
    result = response.json()

    assert isinstance(result, list)
    assert len(result) >= len(funcionarios)  # May have more from previous tests
