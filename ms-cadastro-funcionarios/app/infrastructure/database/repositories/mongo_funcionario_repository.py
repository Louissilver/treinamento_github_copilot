"""MongoDB implementation of the FuncionarioRepository."""
import logging
from datetime import datetime
from typing import List, Optional, Dict, Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo.errors import DuplicateKeyError

from ....domain.entities.funcionario import Funcionario
from ....domain.exceptions.domain_exceptions import (
    FuncionarioNotFoundError,
    EmailDuplicateError,
    DeleteActiveEmployeeError
)
from ....domain.repositories.funcionario_repository import FuncionarioRepository

logger = logging.getLogger(__name__)

class MongoFuncionarioRepository(FuncionarioRepository):
    """
    MongoDB implementation of the FuncionarioRepository interface.
    """

    def __init__(self, database: AsyncIOMotorDatabase):
        """
        Initialize the repository with a database connection.
        
        Args:
            database: AsyncIOMotorDatabase instance
        """
        self._db = database
        self._collection = database.funcionarios

    def _to_entity(self, documento: Dict[str, Any]) -> Funcionario:
        """
        Convert MongoDB document to Funcionario entity.
        
        Args:
            documento: MongoDB document
            
        Returns:
            Funcionario: Domain entity
        """
        return Funcionario(
            id=str(documento["_id"]),
            nome_completo=documento["nome_completo"],
            email=documento["email"],
            cargo=documento["cargo"],
            data_admissao=documento["data_admissao"],
            telefone=documento.get("telefone"),
            departamento=documento.get("departamento"),
            ativo=documento.get("ativo", True)
        )

    def _to_document(self, funcionario: Funcionario) -> Dict[str, Any]:
        """
        Convert Funcionario entity to MongoDB document.
        
        Args:
            funcionario: Domain entity
            
        Returns:
            dict: MongoDB document
        """
        document = {
            "nome_completo": funcionario.nome_completo,
            "email": funcionario.email,
            "cargo": funcionario.cargo,
            "data_admissao": funcionario.data_admissao,
            "ativo": funcionario.ativo
        }
        
        if funcionario.telefone:
            document["telefone"] = funcionario.telefone
        if funcionario.departamento:
            document["departamento"] = funcionario.departamento
            
        return document

    async def criar(self, funcionario: Funcionario) -> Funcionario:
        """
        Create a new employee in MongoDB.
        
        Args:
            funcionario: Employee entity to create
            
        Returns:
            Funcionario: Created employee with generated ID
            
        Raises:
            EmailDuplicateError: If email already exists
        """
        document = self._to_document(funcionario)
        
        try:
            result = await self._collection.insert_one(document)
            document["_id"] = result.inserted_id
            logger.info(f"Created funcionario with id: {result.inserted_id}")
            return self._to_entity(document)
            
        except DuplicateKeyError:
            logger.error(f"Duplicate email error: {funcionario.email}")
            raise EmailDuplicateError(funcionario.email)

    async def buscar_por_id(self, funcionario_id: str) -> Optional[Funcionario]:
        """
        Find employee by ID.
        
        Args:
            funcionario_id: Employee ID
            
        Returns:
            Optional[Funcionario]: Found employee or None
        """
        try:
            document = await self._collection.find_one({"_id": ObjectId(funcionario_id)})
            return self._to_entity(document) if document else None
        except Exception as e:
            logger.error(f"Error finding funcionario by id {funcionario_id}: {str(e)}")
            return None

    async def buscar_por_email(self, email: str) -> Optional[Funcionario]:
        """
        Find employee by email.
        
        Args:
            email: Employee email
            
        Returns:
            Optional[Funcionario]: Found employee or None
        """
        document = await self._collection.find_one({"email": email})
        return self._to_entity(document) if document else None

    async def listar(self, 
                    departamento: Optional[str] = None,
                    cargo: Optional[str] = None) -> List[Funcionario]:
        """
        List employees with optional filters.
        
        Args:
            departamento: Filter by department
            cargo: Filter by role
            
        Returns:
            List[Funcionario]: List of matching employees
        """
        filtro = {}
        if departamento:
            filtro["departamento"] = departamento
        if cargo:
            filtro["cargo"] = cargo

        cursor = self._collection.find(filtro)
        documents = await cursor.to_list(length=None)
        return [self._to_entity(doc) for doc in documents]

    async def atualizar(self, funcionario: Funcionario) -> Funcionario:
        """
        Update an existing employee.
        
        Args:
            funcionario: Employee entity with updates
            
        Returns:
            Funcionario: Updated employee
            
        Raises:
            FuncionarioNotFoundError: If employee not found
        """
        if not funcionario.id:
            raise ValueError("Funcionario ID is required for update")

        document = self._to_document(funcionario)
        result = await self._collection.update_one(
            {"_id": ObjectId(funcionario.id)},
            {"$set": document}
        )

        if result.matched_count == 0:
            logger.error(f"Funcionario not found for update: {funcionario.id}")
            raise FuncionarioNotFoundError(funcionario.id)

        return funcionario

    async def deletar(self, funcionario_id: str) -> None:
        """
        Delete an employee.
        
        Args:
            funcionario_id: Employee ID
            
        Raises:
            FuncionarioNotFoundError: If employee not found
            DeleteActiveEmployeeError: If trying to delete active employee
        """
        # First check if employee exists and is not active
        funcionario = await self.buscar_por_id(funcionario_id)
        if not funcionario:
            raise FuncionarioNotFoundError(funcionario_id)
        
        if funcionario.ativo:
            raise DeleteActiveEmployeeError(funcionario_id)

        result = await self._collection.delete_one({"_id": ObjectId(funcionario_id)})
        
        if result.deleted_count == 0:
            raise FuncionarioNotFoundError(funcionario_id)
        
        logger.info(f"Deleted funcionario with id: {funcionario_id}")
