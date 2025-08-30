"""MongoDB implementation of repository interface."""

import logging
from typing import List, Optional
from datetime import datetime

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCursor
from bson import ObjectId

from app.domain.entities.funcionario import Funcionario
from app.domain.repositories.funcionario_repository import FuncionarioRepository
from app.infrastructure.config import get_settings


class MongoFuncionarioRepository(FuncionarioRepository):
    """MongoDB implementation of FuncionarioRepository."""

    def __init__(self, db=None):
        """Initialize repository with connection."""
        if db is None:
            settings = get_settings()
            self.client = AsyncIOMotorClient(settings.MONGODB_URI)
            self.db = self.client[settings.MONGODB_DB]
            self.collection = self.db[settings.MONGODB_COLLECTION]
        else:
            self.db = db
            self.collection = self.db.funcionarios

    def _to_entity(self, doc: dict) -> Funcionario:
        """Convert MongoDB document to domain entity."""
        return Funcionario(
            id=doc.get("id") or str(doc["_id"]),
            nome_completo=doc["nome_completo"],
            email=doc["email"],
            cargo=doc["cargo"],
            data_admissao=doc["data_admissao"],
            telefone=doc.get("telefone"),
            departamento=doc.get("departamento"),
            ativo=doc.get("ativo", True),
        )

    def _to_document(self, entity: Funcionario) -> dict:
        """Convert domain entity to MongoDB document."""
        doc = {
            "_id": ObjectId(),  # Sempre gera um novo ID
            "id": entity.id,   # Mantém o ID original
            "nome_completo": entity.nome_completo,
            "email": entity.email,
            "cargo": entity.cargo,
            "data_admissao": entity.data_admissao,
            "telefone": entity.telefone,
            "departamento": entity.departamento,
            "ativo": entity.ativo,
        }
        return doc

    async def buscar_por_email(self, email: str) -> Optional[Funcionario]:
        """
        Find employee by email.

        Args:
            email: Employee email

        Returns:
            Optional[Funcionario]: Employee if found, None otherwise
        """
        doc = await self.collection.find_one({"email": email})
        return self._to_entity(doc) if doc else None

    async def buscar_por_id(self, funcionario_id: str) -> Optional[Funcionario]:
        """
        Find employee by ID.

        Args:
            funcionario_id: Employee ID

        Returns:
            Optional[Funcionario]: Employee if found, None otherwise
        """
        doc = await self.collection.find_one({"id": funcionario_id})
        return self._to_entity(doc) if doc else None

    async def listar(
        self, departamento: Optional[str] = None, cargo: Optional[str] = None
    ) -> List[Funcionario]:
        """
        List employees with optional filters.

        Args:
            departamento: Filter by department
            cargo: Filter by role

        Returns:
            List[Funcionario]: List of employees
        """
        query = {}
        if departamento:
            query["departamento"] = departamento
        if cargo:
            query["cargo"] = cargo

        # Execute the query with limit
        try:
            # Execute query and get cursor
            cursor = await self.collection.find(query)
            # Get documents with limit
            result = await cursor.to_list(10)
            # Convert to entities
            return [self._to_entity(doc) for doc in result]
        except Exception as e:
            logging.error(f"Erro ao listar funcionários: {str(e)}")
            raise

    async def criar(self, funcionario: Funcionario) -> Funcionario:
        """
        Create a new employee.

        Args:
            funcionario: Employee to create

        Returns:
            Funcionario: Created employee with ID
        """
        try:
            doc = self._to_document(funcionario)
            logging.info(f"Tentando inserir documento: {doc}")
            result = await self.collection.insert_one(doc)
            logging.info(f"Documento inserido com ID: {result.inserted_id}")
            created = await self.buscar_por_id(str(result.inserted_id))
            logging.info(f"Funcionário recuperado: {created}")
            return created
        except Exception as e:
            logging.error(f"Erro ao criar funcionário: {str(e)}")
            raise

    async def atualizar(self, funcionario: Funcionario) -> Funcionario:
        """
        Update an employee.

        Args:
            funcionario: Employee with updated data

        Returns:
            Funcionario: Updated employee
        """
        try:
            update_data = {
                "nome_completo": funcionario.nome_completo,
                "email": funcionario.email,
                "cargo": funcionario.cargo,
                "data_admissao": funcionario.data_admissao,
                "telefone": funcionario.telefone,
                "departamento": funcionario.departamento,
                "ativo": funcionario.ativo
            }
                # Update funcionario with ID-based query
            result = await self.collection.find_one_and_update(
                {"id": funcionario.id},
                {"$set": update_data},
                return_document=True
            )
            if not result:
                raise Exception(f"Funcionário não encontrado com ID: {funcionario.id}")
            if not result:
                raise Exception(f"Funcionário não encontrado com ID: {funcionario.id}")
            return self._to_entity(result)
        except Exception as e:
            logging.error(f"Erro ao atualizar funcionário: {str(e)}")
            raise

    async def deletar(self, funcionario_id: str) -> None:
        """Delete an employee."""
        await self.collection.delete_one({"id": funcionario_id})

