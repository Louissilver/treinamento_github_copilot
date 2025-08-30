# Refinamento Técnico: Microsserviço de Cadastro de Funcionários

## 1. Arquitetura e Estrutura do Projeto

### 1.1 Estrutura de Diretórios (DDD Simplificado)

```
ms-cadastro-funcionario/
├── app/
│   ├── domain/
│   │   ├── entities/
│   │   │   └── funcionario.py
│   │   ├── repositories/
│   │   │   └── funcionario_repository.py
│   │   └── exceptions/
│   │       └── domain_exceptions.py
│   ├── application/
│   │   ├── dtos/
│   │   │   └── funcionario_dto.py
│   │   ├── services/
│   │   │   └── funcionario_service.py
│   │   └── interfaces/
│   │       └── repository_interface.py
│   ├── infrastructure/
│   │   ├── database/
│   │   │   ├── mongodb.py
│   │   │   └── repositories/
│   │   │       └── mongo_funcionario_repository.py
│   │   └── config/
│   │       └── settings.py
│   └── api/
│       ├── routes/
│       │   └── funcionario_routes.py
│       ├── models/
│       │   └── funcionario_model.py
│       └── dependencies.py
├── tests/
│   ├── unit/
│   │   ├── domain/
│   │   └── application/
│   └── integration/
│       └── api/
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── requirements.txt
├── requirements-dev.txt
└── main.py
```

## 2. Tecnologias e Frameworks

### 2.1 Principal Stack

- **Python 3.11+**: Linguagem base do projeto
- **FastAPI**: Framework web assíncrono com suporte nativo a OpenAPI
- **Pydantic**: Validação de dados e serialização
- **Motor**: Driver assíncrono para MongoDB
- **Docker & Docker Compose**: Containerização e orquestração
- **Pytest**: Framework de testes

### 2.2 Dependências de Desenvolvimento

- **Black**: Formatação de código
- **Flake8**: Linting
- **Isort**: Organização de imports
- **Pytest-asyncio**: Suporte a testes assíncronos
- **Pytest-cov**: Cobertura de testes

## 3. Implementação

### 3.1 Entidade Principal (Domain)

```python
# Exemplo simplificado da entidade Funcionario
from datetime import datetime
from typing import Optional

class Funcionario:
    def __init__(
        self,
        nome_completo: str,
        email: str,
        cargo: str,
        data_admissao: datetime,
        telefone: Optional[str] = None,
        departamento: Optional[str] = None,
        ativo: bool = True
    ):
        self.nome_completo = nome_completo
        self.email = email
        self.cargo = cargo
        self.data_admissao = data_admissao
        self.telefone = telefone
        self.departamento = departamento
        self.ativo = ativo
```

### 3.2 Modelos Pydantic (API)

```python
# Exemplo dos modelos de API
from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class FuncionarioBase(BaseModel):
    nome_completo: str
    email: EmailStr
    cargo: str
    telefone: Optional[str] = None
    departamento: Optional[str] = None

class FuncionarioCreate(FuncionarioBase):
    pass

class FuncionarioUpdate(BaseModel):
    nome_completo: Optional[str] = None
    cargo: Optional[str] = None
    telefone: Optional[str] = None
    departamento: Optional[str] = None

class FuncionarioResponse(FuncionarioBase):
    id: str
    data_admissao: datetime
    ativo: bool
```

## 4. Setup e Desenvolvimento

### 4.1 Setup Inicial

1. Criar ambiente virtual:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Instalar dependências:

   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

3. Configurar variáveis de ambiente:
   ```env
   MONGODB_URL=mongodb://localhost:27017
   MONGODB_DB=funcionarios_db
   API_PREFIX=/api/v1
   ```

### 4.2 Docker Setup

```yaml
# docker-compose.yml
version: "3.8"

services:
  api:
    build:
      context: .
      dockerfile: docker/Dockerfile
    ports:
      - "8000:8000"
    environment:
      - MONGODB_URL=mongodb://mongodb:27017
      - MONGODB_DB=funcionarios_db
    depends_on:
      - mongodb

  mongodb:
    image: mongo:latest
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db

volumes:
  mongodb_data:
```

## 5. Pontos de Atenção

### 5.1 Validações Críticas

- Unicidade de email (implementar índice único no MongoDB)
- Validação de formato de email
- Validação de campos obrigatórios
- Verificação de ativo antes de exclusão

### 5.2 Testes (Próxima Etapa)

- Testes unitários para regras de domínio
- Testes de integração para APIs
- Testes de repositório com MongoDB
- Mocks para dependências externas

### 5.3 Documentação

- Documentação automática via FastAPI (Swagger/OpenAPI)
- Docstrings em classes e métodos principais
- README com instruções de setup e desenvolvimento

## 6. Próximos Passos

1. Setup inicial do projeto e estrutura de diretórios
2. Implementação da camada de domínio
3. Configuração do MongoDB e implementação dos repositórios
4. Desenvolvimento dos endpoints da API
5. Implementação das validações de negócio
6. Dockerização da aplicação
7. Implementação de testes (próxima etapa)

## 7. Endpoints Planejados

### 7.1 API v1

- `POST /api/v1/funcionarios`: Criar funcionário
- `GET /api/v1/funcionarios`: Listar funcionários (com filtros)
- `GET /api/v1/funcionarios/{id}`: Obter funcionário por ID
- `PUT /api/v1/funcionarios/{id}`: Atualizar funcionário
- `DELETE /api/v1/funcionarios/{id}`: Remover funcionário

## 8. Considerações de Segurança

- Sanitização de inputs
- Validação de tipos com Pydantic
- Rate limiting para endpoints
- Logs de operações críticas
- Tratamento adequado de erros e exceções
