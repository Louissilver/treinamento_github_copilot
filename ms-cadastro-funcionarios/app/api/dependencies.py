"""API dependencies and providers."""
from fastapi import Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from ..infrastructure.database.mongodb import get_database
from ..infrastructure.database.repositories.mongo_funcionario_repository import MongoFuncionarioRepository
from ..application.services.funcionario_service import FuncionarioService

async def get_repository(db: AsyncIOMotorDatabase = Depends(get_database)) -> MongoFuncionarioRepository:
    """
    Dependency provider for FuncionarioRepository.
    
    Args:
        db: MongoDB database instance
        
    Returns:
        MongoFuncionarioRepository: Repository instance
    """
    return MongoFuncionarioRepository(db)

async def get_service(
    repository: MongoFuncionarioRepository = Depends(get_repository)
) -> FuncionarioService:
    """
    Dependency provider for FuncionarioService.
    
    Args:
        repository: Repository instance
        
    Returns:
        FuncionarioService: Service instance
    """
    return FuncionarioService(repository)
