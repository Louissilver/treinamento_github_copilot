"""Service layer for employee management."""

import logging
from datetime import datetime
from typing import List, Optional

from ..dtos.funcionario_dto import (
    FuncionarioCreate,
    FuncionarioUpdate,
    FuncionarioResponse,
    FuncionarioFilter,
)
from ...domain.entities.funcionario import Funcionario
from ...domain.exceptions.domain_exceptions import (
    FuncionarioNotFoundError,
    EmailDuplicateError,
    DeleteActiveEmployeeError,
)
from ...domain.repositories.funcionario_repository import FuncionarioRepository

logger = logging.getLogger(__name__)


class FuncionarioService:
    """
    Service class implementing employee business logic.

    This service acts as a façade between the API layer and the domain layer,
    handling DTOs conversion, business rules, and coordinating operations.
    """

    def __init__(self, repository: FuncionarioRepository):
        """
        Initialize service with repository dependency.

        Args:
            repository: Implementation of FuncionarioRepository
        """
        self._repository = repository

    def _to_entity(self, dto: FuncionarioCreate) -> Funcionario:
        """
        Convert create DTO to domain entity.

        Args:
            dto: Data transfer object with creation data

        Returns:
            Funcionario: Domain entity
        """
        return Funcionario(
            id=None,
            nome_completo=dto.nome_completo,
            email=dto.email,
            cargo=dto.cargo,
            data_admissao=datetime.now(),
            telefone=dto.telefone,
            departamento=dto.departamento,
            ativo=True,
        )

    def _to_response(self, entity: Funcionario) -> FuncionarioResponse:
        """
        Convert domain entity to response DTO.

        Args:
            entity: Domain entity

        Returns:
            FuncionarioResponse: Response DTO
        """
        return FuncionarioResponse(
            id=entity.id,
            nome_completo=entity.nome_completo,
            email=entity.email,
            cargo=entity.cargo,
            data_admissao=entity.data_admissao,
            telefone=entity.telefone,
            departamento=entity.departamento,
            ativo=entity.ativo,
        )

    async def criar(
        self, funcionario_dto: FuncionarioCreate
    ) -> FuncionarioResponse:
        """
        Create a new employee.

        Args:
            funcionario_dto: Employee creation data

        Returns:
            FuncionarioResponse: Created employee data

        Raises:
            EmailDuplicateError: If email already exists
        """
        logger.info(f"Criando novo funcionário com email: {funcionario_dto.email}")

        # Check for duplicate email
        existing = await self._repository.buscar_por_email(funcionario_dto.email)
        if existing:
            logger.error(f"Email já existe no sistema: {funcionario_dto.email}")
            raise EmailDuplicateError(funcionario_dto.email)

        # Convert DTO to entity
        funcionario = self._to_entity(funcionario_dto)

        # Save entity
        created = await self._repository.criar(funcionario)
        logger.info(f"Funcionário criado com ID: {created.id}")

        # Convert to response DTO
        return self._to_response(created)

    async def buscar_por_id(self, funcionario_id: str) -> FuncionarioResponse:
        """
        Find an employee by ID.

        Args:
            funcionario_id: Employee ID

        Returns:
            FuncionarioResponse: Found employee data

        Raises:
            FuncionarioNotFoundError: If employee not found
        """
        funcionario = await self._repository.buscar_por_id(funcionario_id)
        if not funcionario:
            logger.error(f"Funcionário não encontrado: {funcionario_id}")
            raise FuncionarioNotFoundError(funcionario_id)

        return self._to_response(funcionario)

    async def listar(
        self, filtro: Optional[FuncionarioFilter] = None
    ) -> List[FuncionarioResponse]:
        """
        List employees with optional filters.

        Args:
            filtro: Optional filters for department and role

        Returns:
            List[FuncionarioResponse]: List of employees
        """
        departamento = filtro.departamento if filtro else None
        cargo = filtro.cargo if filtro else None

        funcionarios = await self._repository.listar(
            departamento=departamento, cargo=cargo
        )

        return [self._to_response(f) for f in funcionarios]

    async def atualizar(
        self, funcionario_id: str, funcionario_dto: FuncionarioUpdate
    ) -> FuncionarioResponse:
        """
        Update an existing employee.

        Args:
            funcionario_id: Employee ID
            funcionario_dto: Update data

        Returns:
            FuncionarioResponse: Updated employee data

        Raises:
            FuncionarioNotFoundError: If employee not found
        """
        # Get current employee
        current = await self._repository.buscar_por_id(funcionario_id)
        if not current:
            logger.error(
                f"Funcionário não encontrado para atualização: {funcionario_id}"
            )
            raise FuncionarioNotFoundError(funcionario_id)

        # Update only provided fields
        updated = current.atualizar(
            nome_completo=funcionario_dto.nome_completo,
            cargo=funcionario_dto.cargo,
            telefone=funcionario_dto.telefone,
            departamento=funcionario_dto.departamento,
        )

        # Save updates
        saved = await self._repository.atualizar(updated)
        logger.info(f"Funcionário atualizado: {funcionario_id}")

        return self._to_response(saved)

    async def deletar(self, funcionario_id: str) -> None:
        """
        Delete an employee.

        Args:
            funcionario_id: Employee ID

        Raises:
            FuncionarioNotFoundError: If employee not found
            DeleteActiveEmployeeError: If trying to delete active employee
        """
        logger.info(f"Solicitação de exclusão do funcionário: {funcionario_id}")
        await self._repository.deletar(funcionario_id)
        logger.info(f"Funcionário excluído: {funcionario_id}")

    async def desativar(self, funcionario_id: str) -> FuncionarioResponse:
        """
        Deactivate an employee.

        Args:
            funcionario_id: Employee ID

        Returns:
            FuncionarioResponse: Updated employee data

        Raises:
            FuncionarioNotFoundError: If employee not found
        """
        # Get current employee
        current = await self._repository.buscar_por_id(funcionario_id)
        if not current:
            logger.error(
                f"Funcionário não encontrado para desativação: {funcionario_id}"
            )
            raise FuncionarioNotFoundError(funcionario_id)

        # Create new instance with ativo=False
        deactivated = current.desativar()

        # Save updates
        saved = await self._repository.atualizar(deactivated)
        logger.info(f"Funcionário desativado: {funcionario_id}")

        return self._to_response(saved)
