# Task 1: Setup Inicial do Projeto

## Nome da Task

Configuração da Estrutura Base do Projeto

## Objetivo

Criar a estrutura inicial do projeto com todas as pastas, arquivos base e configurações de desenvolvimento necessárias.

## Principais Entregas

- Estrutura de diretórios completa seguindo DDD simplificado
- Arquivos de configuração do projeto (pyproject.toml, requirements)
- Configuração do ambiente de desenvolvimento
- Arquivos Docker iniciais
- Configurações de formatação e linting

## Critérios de Pronto

- [x] Estrutura de diretórios criada e organizada conforme definido no refinamento
- [x] Arquivo requirements.txt com dependências base configuradas
- [x] Arquivo requirements-dev.txt com dependências de desenvolvimento
- [x] Configurações de formatação (Black, isort) implementadas
- [x] Dockerfile e docker-compose.yml básicos criados
- [x] Arquivo .env.example com variáveis de ambiente necessárias
- [x] Arquivo .gitignore configurado adequadamente
- [x] README.md inicial com instruções de setup

## Prompt de Execução

"Por favor, implemente a estrutura inicial do projeto do microserviço de cadastro de funcionários com as seguintes especificações:

1. Tecnologias principais:

   - Python 3.11+
   - FastAPI para API REST
   - Motor para MongoDB assíncrono
   - Pydantic para validação de dados
   - Docker e Docker Compose para containerização

2. Estrutura de diretórios seguindo DDD simplificado conforme definido no refinamento técnico

3. Configurações necessárias:

   - Dependências em requirements.txt e requirements-dev.txt
   - Configuração de Black com line-length=88
   - Configuração de isort compatível com Black
   - Configuração de Flake8
   - pyproject.toml com configurações do projeto
   - Setup.cfg para ferramentas de desenvolvimento

4. Arquivo docker-compose.yml com:

   - Serviço da API
   - MongoDB
   - Volumes persistentes
   - Variáveis de ambiente

5. Documentação inicial:
   - README.md com instruções de setup
   - Documentação da estrutura de diretórios
   - Guia de instalação e execução

Garanta que a estrutura siga as melhores práticas de Python, seja testável e mantenha baixo acoplamento entre as camadas. Use nomes descritivos em inglês para arquivos e diretórios, e mantenha uma organização clara e consistente."
