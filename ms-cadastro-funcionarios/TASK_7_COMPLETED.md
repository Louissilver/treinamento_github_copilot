# Task 7: Sistema de Validação e Tratamento de Erros - Documentação Técnica

## 1. Estrutura de Validação

### 1.1 Sistema de Validadores Base (`app/domain/validators/base.py`)

```python
class Validator(ABC):
    @abstractmethod
    def validate(self, value: Any) -> tuple[bool, Optional[str]]:
        pass

class ValidationResult:
    def __init__(self, is_valid: bool = True, errors: Dict[str, str] = None):
        self.is_valid = is_valid
        self.errors = errors or {}
```

#### Características:

- Validador base abstrato com método `validate`
- Classe `ValidationResult` para agregação de resultados
- Suporte a múltiplos erros por validação
- Interface consistente para todos os validadores

### 1.2 Validadores de Campo (`app/domain/validators/field_validators.py`)

Implementados validadores específicos para:

- Email (formato e existência)
- Telefone (formato opcional)
- Data (existência e não-futuro)
- Nome (comprimento e caracteres)
- Departamento (formato opcional)
- Cargo (obrigatório e formato)

### 1.3 Validador de Negócio (`app/domain/validators/business_validator.py`)

Responsável por:

- Agregação de validadores de campo
- Regras de negócio complexas
- Validações assíncronas (ex: unicidade)
- Contexto de validação (criação/atualização)

## 2. Sistema de Exceções

### 2.1 Hierarquia de Exceções (`app/domain/exceptions/app_exceptions.py`)

```python
class AppException(Exception):
    def __init__(
        self,
        message: str,
        error_code: str,
        status_code: int = 400,
        details: Optional[Dict[str, Any]] = None
    )

class ValidationError(AppException)
class ResourceNotFoundError(AppException)
class BusinessError(AppException)
class DatabaseError(AppException)
class UnauthorizedError(AppException)
class ConflictError(AppException)
```

#### Características:

- Exceções base com código e status HTTP
- Detalhes estruturados de erro
- Mapeamento claro para respostas HTTP
- Suporte a internacionalização

## 3. Tratamento de Erros

### 3.1 Middleware de Erro (`app/api/middleware/error_handler.py`)

Características principais:

- Captura global de exceções
- Logging estruturado de erros
- Métricas de erro
- Respostas HTTP padronizadas
- Tratamento específico por tipo de erro

### 3.2 Formato de Resposta de Erro

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Mensagem de erro",
    "details": {
      "field": "Detalhe do erro",
      "additional": "Informação extra"
    }
  }
}
```

## 4. Códigos de Erro

### 4.1 Erros de Validação (400)

- `VALIDATION_ERROR`: Erro de validação de campos
- `BUSINESS_ERROR`: Violação de regra de negócio

### 4.2 Erros de Autenticação (401)

- `UNAUTHORIZED`: Acesso não autorizado

### 4.3 Erros de Recurso (404)

- `RESOURCE_NOT_FOUND`: Recurso não encontrado
- `FUNCIONARIO_NOT_FOUND`: Funcionário específico não encontrado

### 4.4 Erros de Conflito (409)

- `CONFLICT`: Conflito de recursos
- `EMAIL_DUPLICATE`: Email já cadastrado
- `ACTIVE_EMPLOYEE_DELETE`: Tentativa de deletar funcionário ativo

### 4.5 Erros de Servidor (500)

- `INTERNAL_SERVER_ERROR`: Erro interno do servidor
- `DATABASE_ERROR`: Erro de operação no banco de dados

## 5. Integração com Observabilidade

### 5.1 Logging

- Logs estruturados de erros
- Contexto completo da requisição
- Stack traces quando apropriado
- Níveis de log adequados por tipo de erro

### 5.2 Métricas

- Contadores de erro por tipo
- Latência de validações
- Taxa de erro por endpoint
- Status de validações de negócio

## 6. Uso do Sistema

### 6.1 Validação de Campos

```python
from app.domain.validators.field_validators import EmailValidator

validator = EmailValidator()
is_valid, error = validator.validate("email@exemplo.com")
```

### 6.2 Validação de Negócio

```python
from app.domain.validators.business_validator import FuncionarioBusinessValidator

validator = FuncionarioBusinessValidator(repository)
result = await validator.validate_create(
    nome_completo="Nome",
    email="email@exemplo.com",
    cargo="Cargo",
    data_admissao=datetime.now()
)
```

### 6.3 Lançamento de Exceções

```python
from app.domain.exceptions.app_exceptions import BusinessError

if not valid:
    raise BusinessError(
        message="Operação inválida",
        error_code="INVALID_OPERATION"
    )
```

## 7. Boas Práticas Implementadas

1. **Separação de Responsabilidades**

   - Validadores específicos por tipo
   - Regras de negócio isoladas
   - Tratamento centralizado de erros

2. **Extensibilidade**

   - Novos validadores via herança
   - Novos tipos de erro via herança
   - Regras de negócio modulares

3. **Observabilidade**

   - Logs detalhados
   - Métricas de erro
   - Rastreamento de problemas

4. **Usabilidade**
   - Mensagens claras
   - Respostas estruturadas
   - Documentação via OpenAPI

## 8. Próximos Passos

1. Implementar cache de validações frequentes
2. Adicionar suporte a i18n para mensagens
3. Expandir métricas de validação
4. Implementar rate limiting por tipo de erro
5. Adicionar validações assíncronas complexas

## 9. Impacto no Desenvolvimento

1. **Qualidade**

   - Validações consistentes
   - Erros previsíveis
   - Respostas padronizadas

2. **Manutenção**

   - Código organizado
   - Logs detalhados
   - Métricas úteis

3. **Experiência do Usuário**
   - Mensagens claras
   - Respostas úteis
   - Tempo de resolução menor
