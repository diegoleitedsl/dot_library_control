# API de Livros com FastAPI + SQLite

Este projeto implementa uma API simples de biblioteca virtual para cadastro e consulta de livros, utilizando **FastAPI** e **SQLite**.

## Tecnologias utilizadas

- Python 3.12
- FastAPI
- Uvicorn
- SQLite
- Pytest

## Funcionalidades

A API permite:

1. **Cadastro de livros**
   - Campos: `title`, `author`, `published_at`, `summary`.
2. **Consulta de livros por título ou autor**
3. Uso de **SQLite** em memória como banco de dados
4. Testes unitários para os endpoints principais

## Estrutura do projeto

```text
.
├── app
│   ├── main.py          # Aplicação FastAPI
│   ├── databases
|   |   └──database.py   # Inicialização do banco
│   └── tests
│       └── test_api.py  # Testes unitários
└── dependency_info.txt
```

## Execução com Docker

A API pode ser executada em container Docker

### Comandos

**Construir a imagem:**

```bash
docker compose build --no-cache
```

**Subir a API em background:**

```bash
    docker compose up -d
```

**A API estará disponível em:**

`http://localhost:8000/`

**Derrubar o container:**

```bash
docker compose down
```

### Rodar os testes unitários dentro do container

```bash
docker compose run --rm api pytest
```

### Exemplos de uso com curl

**Cadastrar um livro:**

```bash
curl -X POST http://localhost:8000/books \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test API",
    "author": "Diego Silva Leite",
    "published_date": "2026-04-16",
    "summary": "Code Test."
  }'
```

**Buscar livros por autor:**

```bash
curl "http://localhost:8000/books?author=Silva"
```

**Buscar livros por título:**

```bash
curl "http://localhost:8000/books?title=Test"
```

**Buscar livro por ID:**

```bash
curl "http://localhost:8000/books/1"
```

## Comentários finais

- A API utiliza SQLite (`library.db`) na raiz do projeto.
- Os testes cobrem:
  - criação de livro (`POST /books`),
  - busca com filtro por autor (`GET /books?author=...`).
  - busca com filtro por titulo (`GET /books?title=...`).
