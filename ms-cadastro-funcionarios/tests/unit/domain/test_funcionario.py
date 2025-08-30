"""Test cases for Funcionario domain entity."""

import pytest
from datetime import datetime
from app.domain.entities.funcionario import Funcionario


def test_create_funcionario_valid():
    """Test creating a valid funcionario."""
    now = datetime.now()
    funcionario = Funcionario(
        id=None,
        nome_completo="João Silva",
        email="joao@example.com",
        cargo="Desenvolvedor",
        data_admissao=now,
        telefone="1234567890",
        departamento="TI",
        ativo=True,
    )

    assert funcionario.nome_completo == "João Silva"
    assert funcionario.email == "joao@example.com"
    assert funcionario.cargo == "Desenvolvedor"
    assert funcionario.data_admissao == now
    assert funcionario.telefone == "1234567890"
    assert funcionario.departamento == "TI"
    assert funcionario.ativo == True


def test_create_funcionario_minimal():
    """Test creating a funcionario with only required fields."""
    now = datetime.now()
    funcionario = Funcionario(
        id=None,
        nome_completo="João Silva",
        email="joao@example.com",
        cargo="Desenvolvedor",
        data_admissao=now,
    )

    assert funcionario.nome_completo == "João Silva"
    assert funcionario.email == "joao@example.com"
    assert funcionario.cargo == "Desenvolvedor"
    assert funcionario.data_admissao == now
    assert funcionario.telefone is None
    assert funcionario.departamento is None
    assert funcionario.ativo == True  # default value
