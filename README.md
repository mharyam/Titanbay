# Titanbay Private Markets API

A RESTful API for managing private market funds and investor commitments, built with FastAPI and PostgreSQL.

## Tech Stack

- **Python 3.11+** / **FastAPI** — lightweight, async-ready, auto-generates OpenAPI docs
- **SQLAlchemy 2.x** — ORM with typed mapped columns
- **PostgreSQL 15** — relational DB with UUID PKs and FK constraints
- **Pydantic v2** — request validation and serialization
- **pytest + httpx** — integration tests against a real test database

---

## Quick Start (Docker)

```bash
cp .env.example .env
docker-compose up --build
```

The API is available at `http://localhost:8000`.
Interactive docs: `http://localhost:8000/docs`

---

## Quick Start (local)

### Prerequisites

- Python 3.11+
- PostgreSQL 15 running locally

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env to point to your local Postgres instance

# Start the server
uvicorn app.main:app --reload
```

Tables are created automatically on first startup.

### Seed sample data

```bash
python seed.py
```

---

## Running Tests

The tests run against a real database. The app database (`titanbay`) is created automatically by Docker. You only need to create the test database once:

```bash
# Create the test database inside the Docker container (one-time setup)
docker compose up -d db
docker compose exec db psql -U titanbay -c "CREATE DATABASE titanbay_test;"
```

Then install dependencies locally and run the suite:

```bash
# Set up a virtual environment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run all tests
DATABASE_URL=postgresql://titanbay:titanbay@localhost:5432/titanbay \
  python -m pytest tests/ -v

# Run a single test file
DATABASE_URL=postgresql://titanbay:titanbay@localhost:5432/titanbay \
  python -m pytest tests/test_investments.py -v

# Run with coverage report
DATABASE_URL=postgresql://titanbay:titanbay@localhost:5432/titanbay \
  python -m pytest tests/ --cov=app --cov-report=term-missing
```

---

## API Endpoints

| Method | Path                           | Description                    |
| ------ | ------------------------------ | ------------------------------ |
| GET    | `/funds`                       | List all funds                 |
| POST   | `/funds`                       | Create a fund                  |
| PUT    | `/funds`                       | Update a fund (id in body)     |
| GET    | `/funds/{id}`                  | Get a fund by ID               |
| GET    | `/investors`                   | List all investors             |
| POST   | `/investors`                   | Create an investor             |
| GET    | `/funds/{fund_id}/investments` | List investments for a fund    |
| POST   | `/funds/{fund_id}/investments` | Record an investment in a fund |

Full request/response schemas are available at `/docs` (Swagger UI) or `/redoc`.

---

## Design Decisions

**`create_all` on startup over Alembic migrations** — for a take-home project the extra tooling overhead of Alembic isn't worth it; `create_all` is idempotent and sufficient.

**`Numeric(20,4)` for monetary values** — avoids floating-point precision issues common with financial data. Pydantic schemas use `Decimal` to match.

**Enum types in Postgres** — `fund_status` and `investor_type` are enforced at the DB layer in addition to Pydantic validation, preventing invalid values even from direct DB writes.

**FK validation in routers rather than relying on DB errors** — returning a clear 404 with a descriptive message is better UX than catching an `IntegrityError` and re-mapping it. The exception is duplicate-email detection on investor creation, which is caught as an `IntegrityError` since checking-then-inserting would be a TOCTOU race.

**Integration tests over unit tests** — the most valuable tests here exercise the full stack (HTTP → router → DB) against a real test database. Mocking the DB would mask constraint and query bugs.

---

## How I Used AI Tools

Claude Code (this session) was used to:

- Fetch and parse the API spec from the provided URL
- Identify which endpoints were visible vs `aria-hidden` in the spec HTML
- Plan the project structure, data model, and implementation order
- Generate all boilerplate (models, schemas, routers, tests) with review at each step
- All generated code was reviewed for correctness, security, and adherence to the spec before acceptance
