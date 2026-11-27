# Working Log

This file is the living record of repository work. Add a dated entry for each
meaningful change, including verification and any remaining work.

Every task must carry exactly one status label: `DONE`, `NEEDS-WORK`,
`DEFFERED`, `CLAIRIFICATION-NEEDED`, or `BLOCKED`.

## 2026-11-27 — Relay identity and messaging foundation

### Status: DONE

### Completed

- `[DONE]` Renamed the application identity to Relay and the FastAPI title to
  `Relay API`.
- `[DONE]` Updated PostgreSQL defaults, application credentials, and Compose
  volume names to use the `relay` prefix.
- `[DONE]` Updated the blank database documentation to describe future Relay
  contacts, conversations, email messages, and text messages without adding
  seed data.
- `[DONE]` Updated the README, agent guide, and structure blueprint for Relay's
  email and SMS messaging scope.
- `[DONE]` Replaced the stale legacy admin-key reference with an optional Relay
  `ADMIN_API_KEY` setting.

### Verification

- `[DONE]` Compose rebuilt successfully with fresh `relay_postgres_data` and
  `relay_redis` resources.
- `[DONE]` Backend, PostgreSQL, and Redis are healthy.
- `[DONE]` Runtime reports `title=Relay API`, a Relay database URL, and an
  empty in-memory store.
- `[DONE]` PostgreSQL contains the `relay_app` role and `relay` database.

## 2026-11-27 — Auth service configuration

### Status: DONE

### Completed

- `[DONE]` Set `AUTH_API_URL` to `https://auth.johnmgrubbs.io` in the backend runtime
  configuration and example configuration.
- `[DONE]` Documented the provider's interactive API docs at
  `https://auth.johnmgrubbs.io/docs` in the README, agent guide, and structure
  blueprint.
- `[DONE]` Recreated the backend container so the new provider setting is active.

### Verification

- `[DONE]` Runtime settings report `AUTH_API_URL=https://auth.johnmgrubbs.io`.
- `[DONE]` Backend healthcheck returns 200 and the Compose backend remains healthy.

## 2026-11-27 — Blank-slate API reset

### Status: DONE

### Completed

- `[DONE]` Removed all seeded in-memory users, projects, environments, and monitors;
  `backend/db/database.py` now starts with an empty store.
- `[DONE]` Limited mounted product routes to authentication. Retained health probes so
  Docker Compose can report service health.
- `[DONE]` Preserved the existing package layout, auth integration, Redis/PostgreSQL
  services, middleware, HTTP client, and background-task lifecycle.
- `[DONE]` Added repository guidance in `AGENTS.md` and the architecture map in
  `APP_STRUCTURE_BLUEPRINT.md`.
- `[DONE]` Added local Compose configuration documentation and runtime env defaults.

### Verification

- `[DONE]` `docker compose config` — passed after adding the local root Compose env.
- `[DONE]` `docker compose up -d --build` — passed; backend, PostgreSQL, and Redis are
  running and healthy.
- `[DONE]` Health probes — passed; `/api/v1/health`, `/ready`, and `/live` return 200.
- `[DONE]` Route boundary — passed; OpenAPI lists only auth plus health routes, and
  `/api/v1/projects` returns 404.
- `[DONE]` Auth smoke tests — passed; unauthenticated `/api/v1/auth/me` returns 401 and
  invalid registration input returns 422 as expected.

### Follow-up

- `[DONE]` Authentication delegates to `https://auth.johnmgrubbs.io`; the interactive
  service docs are at `https://auth.johnmgrubbs.io/docs`.
