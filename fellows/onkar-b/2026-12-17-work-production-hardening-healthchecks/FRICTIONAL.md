# Frictional log — Production Hardening & Healthchecks

## 2026-12-17 — the project update, in two aspect ratios

**What I was working on.** Hardening the containerized Provenance Gatekeeper stack with Docker healthchecks, Nginx rate limiting, and fixing the Prometheus `/metrics` 404 caught in Week 15.

**What I tried, and what I expected.**
- In Week 15, `docker ps` showed all five containers `Up`, so I assumed Prometheus scraping and container startup order were completely healthy.

**Where it resisted, and what I did next.**
- **Silent `/metrics` 404 in Logs:** Collecting raw `docker logs` for Week 15's Frictional PM verification receipt revealed repeated `GET /metrics HTTP/1.1 404 Not Found` entries from Prometheus (`172.19.0.6`). Re-registering `Instrumentator().instrument(app).expose(app, endpoint="/metrics")` in `app/main.py` restored `200 OK` telemetry scrapes.
- **Startup Race Condition:** Using plain `depends_on` in `docker-compose.yml` started `gatekeeper` and `dashboard` before Redis and the SentenceTransformer model finished initializing. Adding `healthcheck` blocks with a `30s` `start_period` for FastAPI and switching `depends_on` to `condition: service_healthy` eliminated cold-start connection errors.
- **Missing `curl` in Alpine Nginx:** Using `curl` inside `nginx:1.27-alpine`'s healthcheck failed because Alpine ships with `wget`, not `curl`. Switching the dashboard probe to `wget -qO- http://localhost:80/` fixed the health status immediately.

**What Claude contributed, and what I did with it.**
- Mine: Spotting the `404` in Week 15's verification logs and deciding to harden readiness probes and Nginx rate limits before wrapping Phase 4.
- Claude's: Structuring the dependency-aware `/health` JSON response (`200` vs `503`), the `service_healthy` Docker Compose chain, and the `limit_req_zone` Nginx block.

**What I understand now, and what I still do not.**
- Understood: Capturing real terminal receipts catches silent regressions that UI checks miss—and a true readiness probe must test downstream dependencies (Redis/SQLite), not just return a static `"ok"`.