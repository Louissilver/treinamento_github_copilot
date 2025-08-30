# Context Map – ms-cadastro-funcionario

Data de geração: 2025-08-29
Versão do documento: 1.0

## 1. Visão Geral do Projeto

### Stack

- FastAPI (async web framework)
- Pydantic v2 (validação e serialização)
- Motor/MongoDB (persistência assíncrona)
- Python 3.11+
- Prometheus (métricas)
- Estrutured Logging

### Estrutura em camadas

- **domain/**: Entidades, value objects, exceções e interfaces de repositório
- **application/**: DTOs, serviços e casos de uso
- **infrastructure/**: Implementações concretas (DB, logs, métricas)
- **api/**: Interface HTTP (routers, middlewares, dependências)

### Entrypoints

- `app/main.py`: Configuração da aplicação FastAPI
- `debug_routes.py`: Endpoints de debug (dev only)

### Execução

```bash
# Desenvolvimento
uvicorn app.main:app --reload --port 8000

# Produção
docker-compose up -d
```

### Variáveis de Ambiente

| NOME          | DESCRIÇÃO              | EXEMPLO/DEFAULT           | USO                                |
| ------------- | ---------------------- | ------------------------- | ---------------------------------- |
| MONGODB_URL   | URL de conexão MongoDB | mongodb://localhost:27017 | infrastructure/database/mongodb.py |
| MONGODB_DB    | Nome do banco de dados | funcionarios              | infrastructure/database/mongodb.py |
| API_PREFIX    | Prefixo da API         | /api/v1                   | main.py                            |
| DEBUG         | Modo debug             | False                     | main.py, config.py                 |
| LOG_LEVEL     | Nível de log           | INFO                      | infrastructure/logging/logger.py   |
| ALLOWED_HOSTS | Hosts permitidos       | ["localhost"]             | main.py                            |

## 2. Mapa por Camada e Arquivo

### 2.1 app/domain/models/funcionario.py

**Papel**: Entidade principal do domínio
**Dependências**: Pydantic BaseModel
**Assinaturas públicas**:

```python
class Funcionario:
    id: Optional[str]
    nome_completo: str
    email: EmailStr
    cargo: str
    data_admissao: datetime
    telefone: str
    departamento: str
    ativo: bool = True

    def inativar(self) -> None
    def atualizar(self, **kwargs) -> None

Raises:
    - ValidacaoError: campos inválidos
    - EmailDuplicateError: email já existe
```

### 2.2 app/application/services/funcionario_service.py

**Papel**: Serviço de aplicação para funcionários
**Dependências**: FuncionarioRepository, DTOs, Entidades
**Assinaturas públicas**:

```python
class FuncionarioService:
    async def criar_funcionario(self, funcionario_dto: FuncionarioCreate) -> FuncionarioResponse
    async def buscar_funcionario(self, funcionario_id: str) -> FuncionarioResponse
    async def listar_funcionarios(self, filtro: Optional[FuncionarioFilter] = None) -> List[FuncionarioResponse]
    async def atualizar_funcionario(self, funcionario_id: str, funcionario_dto: FuncionarioUpdate) -> FuncionarioResponse
    async def deletar_funcionario(self, funcionario_id: str) -> None

Raises:
    - FuncionarioNotFoundError
    - EmailDuplicateError
    - DeleteActiveEmployeeError
Side effects:
    - MongoDB operations
    - Prometheus metrics update
    - Structured logging
```

### 2.3 app/infrastructure/repositories/mongo_funcionario_repository.py

**Papel**: Implementação MongoDB do repositório
**Dependências**: Motor, MongoDB
**Assinaturas públicas**:

```python
class MongoFuncionarioRepository:
    async def criar(self, funcionario: Funcionario) -> Funcionario
    async def buscar_por_id(self, funcionario_id: str) -> Optional[Funcionario]
    async def buscar_por_email(self, email: str) -> Optional[Funcionario]
    async def listar(self, skip: int = 0, limit: int = 100) -> List[Funcionario]
    async def atualizar(self, funcionario: Funcionario) -> Funcionario
    async def deletar(self, funcionario_id: str) -> None

Side effects:
    - MongoDB operations
    - Logging
Índices:
    - email (único)
    - funcionario_id
```

### 2.4 app/api/v1/endpoints.py

**Papel**: Endpoints da API REST
**Dependências**: FastAPI, FuncionarioService
**Assinaturas públicas**:

```python
@router.post("/funcionarios", response_model=FuncionarioResponse)
async def criar_funcionario(funcionario: FuncionarioCreate) -> FuncionarioResponse

@router.get("/funcionarios/{funcionario_id}", response_model=FuncionarioResponse)
async def buscar_funcionario(funcionario_id: str) -> FuncionarioResponse

@router.get("/funcionarios", response_model=List[FuncionarioResponse])
async def listar_funcionarios(
    skip: int = 0,
    limit: int = 10,
    nome: Optional[str] = None,
    departamento: Optional[str] = None
) -> List[FuncionarioResponse]

@router.put("/funcionarios/{funcionario_id}", response_model=FuncionarioResponse)
async def atualizar_funcionario(
    funcionario_id: str,
    funcionario: FuncionarioUpdate
) -> FuncionarioResponse

@router.delete("/funcionarios/{funcionario_id}", status_code=204)
async def deletar_funcionario(funcionario_id: str) -> None

Status Codes:
    - 200: Sucesso
    - 201: Criado
    - 204: Sem conteúdo
    - 404: Não encontrado
    - 409: Conflito
    - 422: Validação falhou
```

## 3. HTTP API

### Endpoints

- `GET /health` → Health check; 200/503
- `GET /metrics` → Prometheus metrics; 200
- `POST /api/v1/funcionarios` → Criar; 201/409/422
- `GET /api/v1/funcionarios` → Listar (paginado); 200
- `GET /api/v1/funcionarios/{id}` → Buscar; 200/404
- `PUT /api/v1/funcionarios/{id}` → Atualizar; 200/404/422
- `DELETE /api/v1/funcionarios/{id}` → Deletar; 204/404

### Middlewares

- CORSMiddleware
- ErrorHandler
- PrometheusMiddleware
- RequestTracingMiddleware
- TrustedHostMiddleware
- RateLimiter

## 4. Persistência (MongoDB/Motor)

### Conexão

- Inicializada em `startup_event`
- Pool de conexões gerenciado pelo Motor
- Fechamento limpo em `shutdown_event`

### Coleções

- `funcionarios`: Documentos de funcionário

### Índices

```python
{
    "email": {"unique": True},
    "ativo": 1,
    "departamento": 1,
    "data_admissao": 1
}
```

### Mapeamento

```python
Funcionario -> {
    "_id": ObjectId,
    "id": str,
    "nome_completo": str,
    "email": str,
    "cargo": str,
    "data_admissao": datetime,
    "telefone": str,
    "departamento": str,
    "ativo": bool
}
```

## 5. Observabilidade e Erros

### Logs

```python
logger.info("Operação realizada", extra={
    "component": "FuncionarioService",
    "operation": "criar",
    "funcionario_id": id
})
```

### Métricas Prometheus

- `http_requests_total`: Contador por endpoint
- `http_request_duration_seconds`: Latência
- `funcionario_created_total`: Funcionários criados
- `funcionario_updated_total`: Funcionários atualizados
- `funcionario_deleted_total`: Funcionários deletados

### Exception Handlers

- `DomainError` → HTTP 400
- `FuncionarioNotFoundError` → HTTP 404
- `EmailDuplicateError` → HTTP 409
- `ValidationError` → HTTP 422
- `Exception` → HTTP 500

## 6. Plano de Testes Unitários

### domain/models/funcionario.py

**O que testar**:

- Criação de funcionário com dados válidos
- Validação de email
- Inativação de funcionário
- Atualização de dados

**Cenários**:

1. Criar funcionário com dados completos
2. Tentar criar com email inválido
3. Inativar funcionário ativo
4. Atualizar dados básicos

**Mocks**: Nenhum necessário (pure domain)

### application/services/funcionario_service.py

**O que testar**:

- Fluxo de criação completo
- Busca por ID
- Listagem com filtros
- Atualização de dados
- Deleção com validações

**Cenários**:

1. Criar funcionário novo
2. Criar com email duplicado
3. Buscar funcionário existente
4. Buscar funcionário inexistente
5. Listar com filtros
6. Atualizar dados válidos
7. Deletar funcionário inativo
8. Tentar deletar funcionário ativo

**Mocks**:

```python
@pytest.fixture
def mock_repo():
    return AsyncMock(spec=FuncionarioRepository)

@pytest.fixture
def mock_funcionario():
    return Funcionario(...)
```

### infrastructure/repositories/mongo_funcionario_repository.py

**O que testar**:

- Operações CRUD
- Índices únicos
- Consultas com filtros
- Tratamento de erros do MongoDB

**Cenários**:

1. Inserir documento
2. Buscar por ID
3. Buscar por email
4. Listar com skip/limit
5. Atualizar documento
6. Deletar documento
7. Violação de índice único

**Mocks**:

```python
@pytest.fixture
def mock_mongo():
    return AsyncMock(spec=AsyncIOMotorDatabase)

@pytest.fixture
async def mongo_test(mongodb_test):
    await mongodb_test["funcionarios"].create_index("email", unique=True)
    return mongodb_test
```

### api/v1/endpoints.py

**O que testar**:

- Validação de requests
- Status codes corretos
- Formato das responses
- Headers específicos
- Rate limiting

**Cenários**:

1. POST válido
2. GET lista vazia
3. GET com paginação
4. PUT com dados parciais
5. DELETE com sucesso
6. Erros 404/409/422

**Mocks**:

```python
@pytest.fixture
def test_client():
    return TestClient(app)

@pytest.fixture
def mock_service():
    return AsyncMock(spec=FuncionarioService)
```

**Fixtures Compartilhadas**:

```python
@pytest.fixture
def funcionario_factory():
    def create(**kwargs):
        return Funcionario(...)
    return create

@pytest.fixture
def event_loop():
    loop = asyncio.get_event_loop()
    yield loop
    loop.close()
```

**Cobertura Alvo**:

- Domain: 100%
- Application: 95%
- Infrastructure: 90%
- API: 90%
