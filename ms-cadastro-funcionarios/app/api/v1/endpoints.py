"""V1 API endpoints for employee management."""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional

from app.application.dtos.funcionario_dto import (
    FuncionarioCreate,
    FuncionarioUpdate,
    FuncionarioResponse,
    FuncionarioFilter,
)

from app.application.services.funcionario_service import FuncionarioService
from app.domain.exceptions.domain_exceptions import (
    FuncionarioNotFoundError,
    EmailDuplicateError,
    DeleteActiveEmployeeError,
)
from app.infrastructure.repositories.mongo_repository import MongoFuncionarioRepository

router = APIRouter(prefix="/funcionarios")


def get_repository():
    """Get the appropriate repository implementation."""
    return MongoFuncionarioRepository()


# Initialize repository instance
_repository = get_repository()


async def get_service() -> FuncionarioService:
    """Dependency injection for service."""
    return FuncionarioService(_repository)


@router.post(
    "",
    response_model=FuncionarioResponse,
    status_code=status.HTTP_201_CREATED,
)
async def criar_funcionario(
    funcionario: FuncionarioCreate, service: FuncionarioService = Depends(get_service)
):
    """
    Create a new employee.

    Args:
        funcionario: Employee creation data
        service: Employee service dependency

    Returns:
        FuncionarioResponse: Created employee data

    Raises:
        HTTPException: If email already exists
    """
    try:
        return await service.criar(funcionario)
    except EmailDuplicateError as ex:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(ex))


@router.get("/{funcionario_id}", response_model=FuncionarioResponse)
async def buscar_funcionario(
    funcionario_id: str, service: FuncionarioService = Depends(get_service)
):
    """
    Get an employee by ID.

    Args:
        funcionario_id: Employee ID
        service: Employee service dependency

    Returns:
        FuncionarioResponse: Found employee data

    Raises:
        HTTPException: If employee not found
    """
    try:
        return await service.buscar_por_id(funcionario_id)
    except FuncionarioNotFoundError as ex:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(ex))


@router.get("", response_model=List[FuncionarioResponse])
async def listar_funcionarios(
    departamento: Optional[str] = None,
    cargo: Optional[str] = None,
    service: FuncionarioService = Depends(get_service),
):
    """
    List employees with optional filters.

    Args:
        departamento: Filter by department
        cargo: Filter by role
        service: Employee service dependency

    Returns:
        List[FuncionarioResponse]: List of employees
    """
    filtro = FuncionarioFilter(departamento=departamento, cargo=cargo)
    return await service.listar(departamento=departamento, cargo=cargo)


@router.patch("/{funcionario_id}", response_model=FuncionarioResponse)
async def atualizar_funcionario(
    funcionario_id: str,
    funcionario: FuncionarioUpdate,
    service: FuncionarioService = Depends(get_service),
):
    """
    Update an employee.

    Args:
        funcionario_id: Employee ID
        funcionario: Update data
        service: Employee service dependency

    Returns:
        FuncionarioResponse: Updated employee data

    Raises:
        HTTPException: If employee not found
    """
    try:
        funcionario.id = funcionario_id
        return await service.atualizar(funcionario)
    except FuncionarioNotFoundError as ex:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(ex))


@router.delete("/{funcionario_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_funcionario(
    funcionario_id: str, service: FuncionarioService = Depends(get_service)
):
    """
    Delete an employee.

    Args:
        funcionario_id: Employee ID
        service: Employee service dependency

    Raises:
        HTTPException: If employee not found or if active
    """
    try:
        await service.deletar(funcionario_id)
    except FuncionarioNotFoundError as ex:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(ex))
    except DeleteActiveEmployeeError as ex:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(ex))


@router.patch(
    "/{funcionario_id}/desativar", response_model=FuncionarioResponse
)
async def desativar_funcionario(
    funcionario_id: str, service: FuncionarioService = Depends(get_service)
):
    """
    Deactivate an employee.

    Args:
        funcionario_id: Employee ID
        service: Employee service dependency

    Returns:
        FuncionarioResponse: Updated employee data

    Raises:
        HTTPException: If employee not found
    """
    try:
        return await service.desativar(funcionario_id)
    except FuncionarioNotFoundError as ex:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(ex))
