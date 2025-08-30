"""Employee API routes."""
from typing import List, Optional
from fastapi import APIRouter, Depends, status, Query
from ...application.services.funcionario_service import FuncionarioService
from ...application.dtos.funcionario_dto import (
    FuncionarioCreate,
    FuncionarioUpdate,
    FuncionarioResponse,
    FuncionarioFilter
)
from ..dependencies import get_service

router = APIRouter(
    prefix="/funcionarios",
    tags=["Funcionários"]
)

@router.post(
    "",
    response_model=FuncionarioResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Criar novo funcionário",
    description="Cria um novo funcionário no sistema."
)
async def criar_funcionario(
    funcionario: FuncionarioCreate,
    service: FuncionarioService = Depends(get_service)
) -> FuncionarioResponse:
    """
    Cria um novo funcionário.
    
    Args:
        funcionario: Dados do funcionário
        service: Serviço de funcionários
        
    Returns:
        FuncionarioResponse: Funcionário criado
        
    Raises:
        EmailDuplicateError: Se o email já existe
    """
    return await service.criar_funcionario(funcionario)

@router.get(
    "",
    response_model=List[FuncionarioResponse],
    summary="Listar funcionários",
    description="Lista todos os funcionários com filtros opcionais."
)
async def listar_funcionarios(
    departamento: Optional[str] = Query(None, description="Filtrar por departamento"),
    cargo: Optional[str] = Query(None, description="Filtrar por cargo"),
    service: FuncionarioService = Depends(get_service)
) -> List[FuncionarioResponse]:
    """
    Lista funcionários com filtros opcionais.
    
    Args:
        departamento: Filtro por departamento
        cargo: Filtro por cargo
        service: Serviço de funcionários
        
    Returns:
        List[FuncionarioResponse]: Lista de funcionários
    """
    filtro = FuncionarioFilter(departamento=departamento, cargo=cargo)
    return await service.listar_funcionarios(filtro)

@router.get(
    "/{funcionario_id}",
    response_model=FuncionarioResponse,
    summary="Buscar funcionário por ID",
    description="Retorna os dados de um funcionário específico."
)
async def buscar_funcionario(
    funcionario_id: str,
    service: FuncionarioService = Depends(get_service)
) -> FuncionarioResponse:
    """
    Busca um funcionário por ID.
    
    Args:
        funcionario_id: ID do funcionário
        service: Serviço de funcionários
        
    Returns:
        FuncionarioResponse: Dados do funcionário
        
    Raises:
        FuncionarioNotFoundError: Se o funcionário não for encontrado
    """
    return await service.buscar_funcionario(funcionario_id)

@router.put(
    "/{funcionario_id}",
    response_model=FuncionarioResponse,
    summary="Atualizar funcionário",
    description="Atualiza os dados de um funcionário existente."
)
async def atualizar_funcionario(
    funcionario_id: str,
    funcionario: FuncionarioUpdate,
    service: FuncionarioService = Depends(get_service)
) -> FuncionarioResponse:
    """
    Atualiza um funcionário existente.
    
    Args:
        funcionario_id: ID do funcionário
        funcionario: Dados para atualização
        service: Serviço de funcionários
        
    Returns:
        FuncionarioResponse: Funcionário atualizado
        
    Raises:
        FuncionarioNotFoundError: Se o funcionário não for encontrado
    """
    return await service.atualizar_funcionario(funcionario_id, funcionario)

@router.delete(
    "/{funcionario_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Remover funcionário",
    description="Remove um funcionário do sistema."
)
async def deletar_funcionario(
    funcionario_id: str,
    service: FuncionarioService = Depends(get_service)
):
    """
    Remove um funcionário.
    
    Args:
        funcionario_id: ID do funcionário
        service: Serviço de funcionários
        
    Raises:
        FuncionarioNotFoundError: Se o funcionário não for encontrado
        DeleteActiveEmployeeError: Se o funcionário estiver ativo
    """
    await service.deletar_funcionario(funcionario_id)

@router.post(
    "/{funcionario_id}/desativar",
    response_model=FuncionarioResponse,
    summary="Desativar funcionário",
    description="Desativa um funcionário no sistema."
)
async def desativar_funcionario(
    funcionario_id: str,
    service: FuncionarioService = Depends(get_service)
) -> FuncionarioResponse:
    """
    Desativa um funcionário.
    
    Args:
        funcionario_id: ID do funcionário
        service: Serviço de funcionários
        
    Returns:
        FuncionarioResponse: Funcionário desativado
        
    Raises:
        FuncionarioNotFoundError: Se o funcionário não for encontrado
    """
    return await service.desativar_funcionario(funcionario_id)
