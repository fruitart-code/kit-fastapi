# Project Name

> FastAPI backend service — generated from kit-fastapi starter kit.

## Quick Start

```bash
cp .env.example .env
docker compose up -d
# → http://localhost:8000/health
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET | `/api/v1/users` | List users |
| GET | `/api/v1/users/{id}` | Get user by ID |
| POST | `/api/v1/users` | Create user |

## Development

```bash
pip install -r requirements.txt
uvicorn src.main:app --reload
pytest tests/ -v
ruff check src/ tests/
```

## Seed Data

```bash
python -m fixtures.seed
```

## Stack

- Python 3.12
- FastAPI
- Pydantic v2
- Docker

## Structure

```
src/
├── main.py           # App init + router includes
├── config.py         # Environment config
└── routes/
    ├── health.py     # GET /health
    └── users.py      # CRUD /api/v1/users
tests/
├── test_health.py
└── test_users.py
fixtures/
└── seed.py           # Sample data for demo
```
