# Relay Application Structure Blueprint

## Runtime topology

```text
Docker Compose
├── backend (FastAPI/Uvicorn, port 8000)
│   ├── Redis client and cache lifecycle
│   ├── HTTP client lifecycle
│   ├── request-id and CORS middleware
│   └── background task lifecycle (idle with an empty Relay store)
├── postgres (Relay PostgreSQL + pgvector)
└── db-cache (Redis)
```

The backend waits for PostgreSQL to be healthy, while its application startup
also verifies Redis connectivity. Redis is flushed on startup so cache state
does not leak between local runs. PostgreSQL remains part of the service
topology for the existing SQLAlchemy/Alembic seams and future persistence.

## Backend packages

- `main.py` — FastAPI application, lifespan, middleware, and router mounting.
- `api/v1/` — versioned HTTP routing.
  - `endpoints/auth.py` — retained authentication integration.
  - `endpoints/health.py` — operational health/readiness/liveness probes.
  - `endpoints/projects.py`, `environments.py`, `monitors.py` — preserved
    legacy modules, currently not mounted; future Relay messaging endpoints
    should be added as separate modules.
- `auth/` — request authentication dependencies.
- `cache/` — Redis manager, cache helpers, and FastAPI dependencies.
- `core/` — settings and retry policies.
- `db/` — SQLAlchemy session/base seams and the empty in-memory repository
  store in `database.py`.
- `httpxC/` — shared async HTTP client.
- `middleware/` — request ID middleware.
- `models/`, `schemas/` — persistence and validation models.
- `repositories/` — auth and preserved domain repository operations.
- `tasks/` — preserved background-task seam; future email/SMS delivery work
  belongs here once messaging routes and persistence are introduced.
- `alembic/` — database migration configuration and revisions.

## Public route boundary

Mounted routes are deliberately limited to:

```text
/api/v1/auth/login
/api/v1/auth/me
/api/v1/auth/logout
/api/v1/auth/register
/api/v1/health
/api/v1/health/ready
/api/v1/health/live
```

The health routes are infrastructure probes, not domain functionality. Relay
email and text messaging routes will be introduced separately from the
preserved legacy modules, without restoring sample data.

## Configuration and local operation

- Root `.env` configures Compose/PostgreSQL initialization.
- `backend/.env` configures the backend process.
- PostgreSQL and Redis resources are named with the `relay_` prefix.
- `.env.example` documents the local Compose variables without credentials.
- Authentication delegates to `https://auth.johnmgrubbs.io`; its interactive
  API documentation is at `https://auth.johnmgrubbs.io/docs`.
- `docker-compose.yaml` builds `backend/Dockerfile`, mounts `backend/` for
  development reloads, and exposes the backend, PostgreSQL, and Redis ports.
