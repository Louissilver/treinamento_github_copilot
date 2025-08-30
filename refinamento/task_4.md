# Task 4: Implementação da Camada de Aplicação

## Nome da Task

Desenvolvimento dos Serviços de Aplicação

## Objetivo

Implementar a camada de aplicação com serviços, DTOs e regras de negócio.

## Principais Entregas

- DTOs para todas as operações
- Serviço de Funcionário com regras de negócio
- Mapeamentos entre DTOs e entidades
- Validações de aplicação

## Critérios de Pronto

- [x] DTOs implementados para todas as operações
- [x] FuncionarioService com todas as regras de negócio
- [x] Mapeamentos entre DTOs e entidades do domínio
- [x] Validações de aplicação implementadas
- [x] Documentação dos serviços e DTOs

## Prompt de Execução

"Por favor, implemente a camada de aplicação do microserviço com as seguintes especificações:

1. DTOs (application/dtos/funcionario_dto.py):

   - Crie DTOs para Create, Update, Response
   - Use Pydantic BaseModel
   - Adicione validações específicas
   - Implemente métodos de conversão

2. Serviço de Funcionário (application/services/funcionario_service.py):

   - Implemente operações CRUD
   - Adicione regras de negócio
   - Use injeção de dependência
   - Implemente validações
   - Trate casos de erro

3. Validações e Regras:

   - Validar unicidade de email
   - Verificar status ativo para exclusão
   - Validar campos obrigatórios
   - Implementar regras de atualização
   - Tratar casos especiais

4. Boas práticas a seguir:

   - Use async/await consistentemente
   - Implemente tratamento de erros
   - Mantenha responsabilidade única
   - Use tipagem forte
   - Documente comportamentos
   - Prepare para testes

5. Organização do código:

   - Métodos concisos e focados
   - Nomes descritivos
   - Documentação clara
   - Separação de responsabilidades
   - Baixo acoplamento

6. Garantir que:
   - Regras de negócio sejam claras
   - Validações sejam completas
   - Erros sejam tratados adequadamente
   - Código seja testável
   - DTOs sejam bem definidos

Mantenha o foco em criar uma camada de aplicação robusta que implemente corretamente as regras de negócio e prepare o terreno para os endpoints da API."
