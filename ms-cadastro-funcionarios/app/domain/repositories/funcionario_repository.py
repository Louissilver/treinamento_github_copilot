"""Abstract base class for the Employee repository."""
from abc import ABC, abstractmethod
from typing import List, Optional

from ..entities.funcionario import Funcionario

class FuncionarioRepository(ABC):
    """
    Abstract base class defining the interface for employee repository implementations.
    
    This interface follows the Repository pattern and defines all the operations
    that can be performed on the Funcionario entity.
    """
    
    @abstractmethod
    async def criar(self, funcionario: Funcionario) -> Funcionario:
        """
        Create a new employee in the repository.
        
        Args:
            funcionario: The employee entity to create.
            
        Returns:
            Funcionario: The created employee with generated ID.
            
        Raises:
            EmailDuplicateError: If an employee with the same email already exists.
        """
        pass
    
    @abstractmethod
    async def buscar_por_id(self, funcionario_id: str) -> Optional[Funcionario]:
        """
        Find an employee by their ID.
        
        Args:
            funcionario_id: The ID of the employee to find.
            
        Returns:
            Optional[Funcionario]: The found employee or None if not found.
        """
        pass
    
    @abstractmethod
    async def buscar_por_email(self, email: str) -> Optional[Funcionario]:
        """
        Find an employee by their email.
        
        Args:
            email: The email to search for.
            
        Returns:
            Optional[Funcionario]: The found employee or None if not found.
        """
        pass
    
    @abstractmethod
    async def listar(self, 
                    departamento: Optional[str] = None,
                    cargo: Optional[str] = None) -> List[Funcionario]:
        """
        List all employees with optional filters.
        
        Args:
            departamento: Filter by department.
            cargo: Filter by role.
            
        Returns:
            List[Funcionario]: List of employees matching the filters.
        """
        pass
    
    @abstractmethod
    async def atualizar(self, funcionario: Funcionario) -> Funcionario:
        """
        Update an existing employee.
        
        Args:
            funcionario: The employee entity with updated data.
            
        Returns:
            Funcionario: The updated employee.
            
        Raises:
            FuncionarioNotFoundError: If the employee doesn't exist.
        """
        pass
    
    @abstractmethod
    async def deletar(self, funcionario_id: str) -> None:
        """
        Delete an employee by their ID.
        
        Args:
            funcionario_id: The ID of the employee to delete.
            
        Raises:
            FuncionarioNotFoundError: If the employee doesn't exist.
            DeleteActiveEmployeeError: If trying to delete an active employee.
        """
        pass
