# Repository Agent Guide

## Purpose

This repository is Relay, an email messaging and text messaging application
with a FastAPI service, Redis, PostgreSQL, and a Docker Compose development
stack. It is currently maintained as a blank-slate API: the only product
routes are authentication routes under `/api/v1/auth`.

The health probes under `/api/v1/health` are operational endpoints and must
remain available because the Compose healthcheck and deployment checks use
them. Messaging routes are not mounted yet; preserved legacy domain modules
remain in the source tree only as structural scaffolding.

## Working rules

- Preserve the existing package layout and service seams when changing code.
- Do not add seed users, contacts, conversations, email messages, text
  messages, or other example domain data. `backend/db/database.py` must start
  empty.
- Keep authentication behavior and its supporting repositories/schemas intact
  unless the task explicitly changes auth.
- The configured auth provider is `https://auth.johnmgrubbs.io`; use its
  interactive docs at `https://auth.johnmgrubbs.io/docs` when checking the
  integration contract.
- Update `WORKING.md` with the date, the work completed, verification results,
  and any follow-up items after meaningful changes.
- Label every task in `WORKING.md` with exactly one of: `DONE`, `NEEDS-WORK`,
  `DEFFERED`, `CLAIRIFICATION-NEEDED`, or `BLOCKED`.
- Update `APP_STRUCTURE_BLUEPRINT.md` when a package, service, route boundary,
  or Compose dependency changes.
- Keep secrets in local `.env` files only. Use `.env.example` for shareable
  configuration defaults.

## Verification

From the repository root:

```bash
docker compose config
docker compose up -d --build
curl http://localhost:8000/api/v1/health
curl http://localhost:8000/api/v1/health/ready
docker compose ps
docker compose logs --no-color backend
```

The backend container runs from `backend/` and serves `main:app` on port 8000.
