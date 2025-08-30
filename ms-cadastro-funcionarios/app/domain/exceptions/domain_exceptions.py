"""Domain specific exceptions for the Employee Registration service."""

class DomainException(Exception):
    """Base exception for domain errors."""
    pass

class FuncionarioNotFoundError(DomainException):
    """Raised when an employee is not found."""
    def __init__(self, funcionario_id: str):
        self.message = f"Funcionário com ID {funcionario_id} não encontrado"
        super().__init__(self.message)

class EmailDuplicateError(DomainException):
    """Raised when trying to create/update an employee with an email that already exists."""
    def __init__(self, email: str):
        self.message = f"Já existe um funcionário cadastrado com o email {email}"
        super().__init__(self.message)

class InvalidFuncionarioDataError(DomainException):
    """Raised when employee data is invalid."""
    def __init__(self, message: str):
        self.message = f"Dados inválidos para funcionário: {message}"
        super().__init__(self.message)

class DeleteActiveEmployeeError(DomainException):
    """Raised when trying to delete an active employee."""
    def __init__(self, funcionario_id: str):
        self.message = f"Não é possível excluir o funcionário {funcionario_id} pois ele está ativo"
        super().__init__(self.message)
