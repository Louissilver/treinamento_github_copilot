# Para gerar o refinamento técnico:

```bash
Como assistente de arquitetura de software para criar um refinamento tecnico, um arquivo refinamento.md na pasta refinamento, para o microsserviço ms-cadastro-funcionario

Foque em:

Estrutura modular usando DDD simplificado
FastAPI para a API e documentação automática com Pydantic
Motor para acesso assíncrono ao MongoDB
Docker e Docker Compose para conainerização
Passos lógicos para setup inicial e desenvolvimento limpo
Projeto preparado para receber testes em uma próxima etapa
```

# Para gerar as tarefas

```bash

Como especialista em arquitetura de software e desenvolvedor python senior, gere uma quebra lógica do refinamento do microsserviço ms-cadastro-funcionario em até 10 Tasks, cada uma representando uma etapa para concluir a construção base (sem incluir implementações de testes, apenas preparando o código para ser testável futuramente)

Para cada Task:

Nome da Task - curto e objetivo

Objetivo - o que será entregue nessa etapa

Principais entregas - bullet points com entregas concretas

Critérios de pronto - o que indica que a task está concluída

Prompt de execução - um texto no formato de instrução clara para o Copilot gerar o código dessa etapa seguindo boas práticas de prompt (linguagem clara, detalhamento suficiente, contexto de tecnologias utilizadas, design esperado e passos estruturados para a entrega do objetivo)

O prompt deve incluir orientações específicas para boas práticas, como:

Organização de código e pastas

Uso correto das tecnologias (FastAPI, Pydantic, Motor, MongoDB, Docket, etc)

Padrões de nomenclatura.

Preocupações com desacoplamento e manutenibilidade

Preparação para testes futuros (injeção de dependências, separação de camadas)

Salve cada Task como um arquivo .md individual dentro da pasta refinamento/, nomeados sequencialmente como task_1.md, task_2.md e assim por diante

Certifique-se de que as Tasks sigam uma ordem lógica de implementação, da configuração inicial do projeto até a finalização da base, usando como referencia a historia e o refinamento tecnico ja abertos no editor
```

# Refinamento da Task 1

Colocar refinamento.md, task_1.md, task_2.md e task_3.md como contexto

```bash
Copilot, você já vê o refinamento.md e a Task 1 abertos. Eu só criei a pasta raiz ms-cadastro-funcionarios. A partir daqui, gere toda a estrutura e arquivos conforme a Task 1, mantendo DDD simplificado, separação por camadas, requirementes por ambiente, .env.example, .gitignore, README.md e um main.py mínimo do FastAPI sem endpoints
```

# Refinamento da Task 2, 3, 4 e 5

Colocar refinamento.md, task_2.md, task_3.md, task_4.md e o README.md criado na Task 1 como contexto

```bash
Implemente com base na task_2.md
```

# Refinamento da Task 6

```bash
Implemente a Task 6, mas com um detalhe: inclua após concluir um documento TASK_6_COMPLETED.md relacionando o que foi feito com mapeamento tecnico para servir de apoio na janela de contexto para a proxima atividade
```

# Refinamento da Task 7

Colocar refinamento.md, task_7.md, README.md e TASK_6_COMPLETED.md como contexto

```bash
Vamos seguir com a Task 7. Considere a janela de contexto como referencia das anteriores, ao final gere um documento com detalhes tecnicos complementares da implementação para servir como doc e base para outras implementações
```

# Refinamento da Task 8

Colocar refinamento.md, task_8.md, README.md e TASK_6_COMPLETED.md, TASK_7_COMPLETED.md como contexto

```bash
Como arquiteto de software e desenvolvedor python SR atue na task_8.md, nao se atenha a detalhes especificos, mas leia toda a estrutura das camadas do repositorio que se comunicam e garanta que esteja tudo acertado para subir a aplicação e atender aos requisitos
```

# Refinamento da Task 10

Colocar README.md e docker-compose-override.yml

```bash
Como especialista em arquitetura e desenvolvimento, atue como documentador profissional do ms-cadastro-funcionario, implemente um README.md final referente a esse projeto, preserve esse cabeçalho e além da task_10.md, o que mais for relevante para um readme consistente dado nosso projeto e contexto, considere conter nele instruções de setup do zero para novos devs, instruções para implementaçlçao de novas rotas/camadas ou filtros, e ao final também adicione um .gitignore na raiz do projeto
```
