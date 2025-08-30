# Microserviço de Cadastro de Funcionários

Sistema de gerenciamento de cadastro de funcionários implementado como um microserviço usando arquitetura DDD (Domain-Driven Design), FastAPI e MongoDB. O sistema oferece operações CRUD completas para funcionários, com validações de negócio, logs estruturados, métricas e resiliência.

## Tecnologias e Padrões

### Core

- Python 3.11+
- FastAPI (Framework Web)
- MongoDB (Motor async driver)
- Pydantic v2 (Validação de dados e configuração)
- Docker & Docker Compose

### Qualidade e Observabilidade

- Pytest (Testes unitários e de integração)
- Black & isort (Formatação de código)
- Prometheus client (Métricas)
- Estrutured Logging
- FastAPI Health Checks

### Arquitetura

- Domain-Driven Design (DDD)
- Clean Architecture
- Repository Pattern
- SOLID Principles
- Dependency Injection

## Estrutura do Projeto

O projeto segue uma arquitetura em camadas baseada em DDD:

```
ms-cadastro-funcionario/
├── app/
│   ├── domain/           # Regras de negócio e entidades
│   │   ├── models/       # Entidades de domínio
│   │   ├── validators/   # Validadores de negócio
│   │   ├── exceptions/   # Exceções de domínio
│   │   └── interfaces/   # Interfaces de repositório
│   │
│   ├── application/      # Casos de uso e DTOs
│   │   ├── dtos/        # Data Transfer Objects
│   │   └── services/    # Serviços de aplicação
│   │
│   ├── infrastructure/   # Implementações concretas
│   │   ├── config/      # Configurações
│   │   ├── logging/     # Configuração de logs
│   │   ├── metrics/     # Métricas Prometheus
│   │   └── repositories/# Implementação dos repositórios
│   │
│   └── api/             # Interface HTTP
│       ├── v1/          # Endpoints da API v1
│       ├── middleware/  # Middlewares da API
│       └── models/      # Modelos da API
│
├── tests/               # Testes
│   ├── unit/           # Testes unitários
│   └── integration/    # Testes de integração
│
├── docker/             # Containerização
│   ├── Dockerfile
│   └── docker-compose.yml
│
└── scripts/            # Scripts utilitários
    ├── deploy.sh      # Script de deploy
    └── rollback.sh    # Script de rollback
```

## Configuração do Ambiente de Desenvolvimento

### 1. Pré-requisitos

- Python 3.11+
- MongoDB 6.0+
- Docker & Docker Compose (opcional)
- Git

### 2. Clone e Setup Inicial

```bash
# Clone o repositório
git clone <repository-url>
cd ms-cadastro-funcionarios

# Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/MacOS
.venv\Scripts\activate     # Windows

# Instale as dependências
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Configure as variáveis de ambiente
cp .env.example .env
```

### 3. Configuração do MongoDB

Escolha uma das opções:

#### A. MongoDB Local

```bash
# Instale e inicie o MongoDB localmente
# Atualize o .env com:
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB=funcionarios
```

#### B. MongoDB via Docker

```bash
# Inicie apenas o MongoDB
docker-compose up -d mongodb
```

### 4. Executando o Projeto

#### Desenvolvimento Local

```bash
# Inicie o servidor de desenvolvimento
uvicorn app.main:app --reload --port 8000

# Verifique o status
curl http://localhost:8000/health
```

#### Com Docker

```bash
# Construa e inicie todos os serviços
docker-compose up -d --build

# Verifique os logs
docker-compose logs -f app
```

## Desenvolvimento

### Qualidade de Código

```bash
# Formatar código
black .
isort .

# Análise estática
mypy .
flake8

# Executar todos os testes
pytest

# Testes com cobertura
pytest --cov=app tests/
```

### Análise de Qualidade (SonarQube)

1. Pré-requisitos:

   - SonarQube Server (pode ser local ou na nuvem)
   - sonar-scanner CLI instalado

2. Configuração:

   ```bash
   # Instale as dependências
   pip install python-sonarqube-api pytest-cov

   # Configure as variáveis de ambiente
   export SONAR_HOST_URL=http://localhost:9000  # URL do seu servidor SonarQube
   export SONAR_TOKEN=seu-token                 # Token de autenticação
   ```

3. Execução:

   ```bash
   # Execute a análise
   ./scripts/run-sonar.sh
   ```

4. Resultados:
   Acesse o dashboard do SonarQube para ver:
   - Cobertura de código
   - Code smells
   - Vulnerabilidades
   - Débito técnico
   - Duplicações
   - Complexidade ciclomática

### Adicionando Novas Funcionalidades

#### 1. Nova Rota na API

1. Crie o modelo de domínio em `app/domain/models/`
2. Implemente validadores em `app/domain/validators/`
3. Defina a interface do repositório em `app/domain/interfaces/`
4. Crie DTOs em `app/application/dtos/`
5. Implemente o serviço em `app/application/services/`
6. Adicione o repositório em `app/infrastructure/repositories/`
7. Crie o endpoint em `app/api/v1/`

Exemplo de nova rota:

```python
@router.get("/api/v1/departamentos", response_model=List[DepartamentoResponse])
async def listar_departamentos(
    skip: int = 0,
    limit: int = 10,
    service: DepartamentoService = Depends(get_departamento_service)
):
    return await service.listar(skip=skip, limit=limit)
```

#### 2. Novo Filtro/Middleware

1. Crie o middleware em `app/api/middleware/`
2. Registre em `app/main.py`

Exemplo:

```python
from fastapi import Request
from app.infrastructure.logging import logger

async def audit_middleware(request: Request, call_next):
    logger.info("Audit", extra={"path": request.url.path, "method": request.method})
    response = await call_next(request)
    return response
```

### Observabilidade

#### Logs

Os logs são estruturados e podem ser filtrados por nível e componente:

```python
logger.info("Operação realizada", extra={
    "component": "FuncionarioService",
    "operation": "criar",
    "user_id": user.id
})
```

#### Métricas

Métricas Prometheus disponíveis em `/metrics`:

- `http_requests_total`: Total de requisições por endpoint
- `http_request_duration_seconds`: Latência das requisições
- `mongodb_operations_total`: Total de operações no MongoDB

## Deployment

### 1. Produção com Docker

```bash
# Build da imagem
docker build -t ms-cadastro-funcionario:latest .

# Deploy
./scripts/deploy.sh

# Rollback (se necessário)
./scripts/rollback.sh
```

### 2. Configurações de Produção

Ajuste as variáveis de ambiente:

```env
# Produção
ENVIRONMENT=production
LOG_LEVEL=INFO
MONGODB_URL=mongodb://prod-mongo:27017
ALLOWED_HOSTS=["api.exemplo.com"]
```

## API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Spec**: http://localhost:8000/openapi.json

### Endpoints Principais

- `POST /api/v1/funcionarios`: Criar funcionário
- `GET /api/v1/funcionarios`: Listar funcionários
- `GET /api/v1/funcionarios/{id}`: Obter funcionário
- `PUT /api/v1/funcionarios/{id}`: Atualizar funcionário
- `DELETE /api/v1/funcionarios/{id}`: Remover funcionário

## Monitoramento

- **Health Check**: http://localhost:8000/health
- **Métricas**: http://localhost:8000/metrics
- **Status**: http://localhost:8000/status

## Licença

Este projeto está sob a licença MIT.

---

Desenvolvido com ❤️ pela Equipe de Arquitetura
