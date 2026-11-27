# Relay

Relay is an email messaging and text messaging application. This repository
contains its blank-slate FastAPI backend and local Docker Compose services. The
application structure and service seams are preserved, but no example domain
data is loaded and no messaging routes are mounted yet.

## Start locally

```bash
docker compose up -d --build
```

The API is available at `http://localhost:8000`.

Operational probes:

```bash
curl http://localhost:8000/api/v1/health
curl http://localhost:8000/api/v1/health/ready
curl http://localhost:8000/api/v1/health/live
```

Authentication remains under `/api/v1/auth`. Login, logout, registration, and
current-user lookup continue to delegate to the configured auth service via
`AUTH_API_URL`. The configured auth service is
[auth.johnmgrubbs.io](https://auth.johnmgrubbs.io), with interactive API docs
at [auth.johnmgrubbs.io/docs](https://auth.johnmgrubbs.io/docs).

See [APP_STRUCTURE_BLUEPRINT.md](APP_STRUCTURE_BLUEPRINT.md) for the runtime
map, [AGENT.md](AGENT.md) (with the full [AGENTS.md](AGENTS.md) guide) for
repository guidance, and [WORKING.md](WORKING.md) for the living work log.
