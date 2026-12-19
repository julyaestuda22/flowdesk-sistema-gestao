# FlowDesk — Sistema de Gestão de Solicitações

Projeto de portfólio desenvolvido em Python e SQLite para demonstrar conceitos úteis em atividades de Funcional de Sistemas: cadastro e acompanhamento de solicitações, atualização de status, consultas e relatórios.

> **Importante:** este é um projeto pessoal de estudo/portfólio. Não é um projeto desenvolvido pela V360 nem uma experiência profissional ou atividade acadêmica realizada em disciplina.

## Funcionalidades

- Criar solicitações com título, descrição, solicitante e prioridade.
- Listar solicitações cadastradas.
- Buscar solicitações por palavra-chave.
- Atualizar o status (`Aberta`, `Em andamento`, `Concluída` ou `Cancelada`).
- Gerar um resumo quantitativo por status e prioridade.
- Armazenar os dados localmente em banco SQLite.

## Tecnologias

- Python 3.10+
- SQLite (biblioteca `sqlite3`, incluída no Python)
- `unittest` para testes automatizados

## Como executar

1. Instale Python 3.10 ou superior.
2. Clone ou baixe este repositório.
3. No terminal, entre na pasta do projeto.
4. Execute:

```bash
python -m src.main
```

O banco `flowdesk.db` será criado automaticamente na pasta `data/` na primeira execução.

## Como executar os testes

```bash
python -m unittest discover -s tests -v
```

## Exemplos de uso

Ao iniciar, o programa apresenta um menu no terminal:

1. Cadastrar solicitação
2. Listar solicitações
3. Buscar solicitação
4. Atualizar status
5. Exibir relatório
0. Sair

## Estrutura

```text
flowdesk_v360_portfolio/
├── README.md
├── requirements.txt
├── schema.sql
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── service.py
│   └── main.py
└── tests/
    └── test_service.py
```

## Próximas melhorias

- Criar uma interface web.
- Implementar autenticação e perfis de usuário.
- Adicionar exportação de relatórios CSV.
- Criar testes de integração e validação mais abrangentes.

## Aprendizados demonstrados

Modelagem simples de dados relacionais, operações CRUD, consultas SQL parametrizadas, validação de entradas, organização de código em módulos e testes automatizados.
