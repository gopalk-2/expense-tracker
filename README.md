# Expense Tracker API

A personal expense management backend built using FastAPI and PostgreSQL, following layered architecture and production-oriented software engineering practices.

## Features

- User registration and authentication
- Secure password hashing using Argon2id
- JWT-based access token generation
- Expense management (planned)
- User-specific expense categories (planned)
- Expense analytics and reporting (planned)

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker Compose
- Pydantic
- PyJWT

## Architecture

The application follows a layered architecture:

API Router → Service → Repository → Database

Pydantic schemas define API contracts, while SQLAlchemy models define database entities.

## Local Development Setup

### Prerequisites

- Python 3.10 or later
- Git
- Docker and Docker Compose

### Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

```bash
cp .env.example .env
```

Update the database configuration and generate a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### Start PostgreSQL

```bash
docker compose up -d
```

### Apply database migrations

Once PostgreSQL is healthy:

```bash
alembic upgrade head
```

### Start the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health check: http://localhost:8000/health
- Readiness check: http://localhost:8000/ready

## Database Management

All database schema changes are managed through Alembic migrations.

Migration files must be reviewed and committed to version control.

## Security

- Passwords are hashed using Argon2id.
- JWT access tokens have a configurable expiration.
- Secrets are managed through environment variables.
- Sensitive credentials must never be committed to the repository.

## Project Status

Under active development. Not yet hardened for public production deployment.