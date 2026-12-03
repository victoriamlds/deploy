# Achados e Perdidos — API

Template do minicurso **Deploy gratuito** (ETAL). API em FastAPI + PostgreSQL para cadastrar itens achados e perdidos.

## Pré-requisitos

Git, Python 3.12, [uv](https://docs.astral.sh/uv/) e Docker.

## Rodando localmente

```bash
cp .env.example .env
docker compose up -d db
uv sync
uv run alembic upgrade head
uv run fastapi dev app/main.py
```

Documentação interativa em http://localhost:8000/docs.

## Rotas

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | Status da API |
| POST | `/items` | Cria item (`kind`: `lost` ou `found`) |
| GET | `/items` | Lista (filtros `kind` e `status`) |
| GET | `/items/{id}` | Detalhe |
| PATCH | `/items/{id}` | Atualiza parcialmente (ex.: `status: resolved`) |
| DELETE | `/items/{id}` | Remove |

## Variáveis de ambiente

| Nome | Exemplo |
|---|---|
| `DATABASE_URL` | `postgresql+psycopg://postgres:postgres@localhost:5432/achados` |
| `CORS_ORIGINS` | `http://localhost:5173,http://localhost:3000` |

## Testes e lint

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
```
