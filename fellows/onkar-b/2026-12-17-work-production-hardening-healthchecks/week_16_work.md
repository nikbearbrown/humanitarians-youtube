# Week 16: Production Hardening — Healthchecks, Rate Limiting & Telemetry Recovery

**Series:** Provenance Gatekeeper Development Log
**Runtime target:** 2:45
**Format:** 3840 × 2160 (4K UHD), 24 fps. Dual Render: 16:9 AND 9:16.

### SCENE 1 — HOOK
**VISUAL** — Ground fill. A real terminal log from Week 15 flashes on screen, zooming in on red-highlighted lines: `GET /metrics HTTP/1.1 404 Not Found`.
**VO:**
Hi, I am Onkar Bhujbal. Last week, we containerized our entire five-service Provenance Gatekeeper stack behind an Nginx reverse proxy. Everything looked green on the surface—until our verification logs caught a silent bug: Prometheus was scraping `/metrics` every five seconds and getting a `404 Not Found`. This week, we are hardening our production stack by fixing telemetry, enforcing deterministic container healthchecks, and adding rate limiting at the Nginx edge.

### SCENE 2 — RESTORING `/metrics` & ADDING `/health`
**VISUAL** — `app/main.py` appears. `Instrumentator().instrument(app).expose(app, endpoint="/metrics")` highlights alongside the new `GET /health` endpoint testing both `redis_client.ping()` and `gatekeeper_logs.db`.
**VO:**
First, we restored `prometheus-fastapi-instrumentator` so `/metrics` returns `200 OK` and feeds live time-series data back to Prometheus. Right beside it, we built a dedicated `/health` readiness probe. Instead of just checking if Python is running, `/health` actively pings Redis and queries SQLite, returning `503 Service Unavailable` if either dependency drops.

### SCENE 3 — DETERMINISTIC STARTUP WITH `service_healthy`
**VISUAL** — `docker-compose.yml` splits into a clean dependency chain: `redis-cache (healthy)` → `gatekeeper (healthy)` → `dashboard (healthy)`.
**VO:**
In Docker Compose, a plain `depends_on` only waits for a container to *start*—not for the database or AI model inside it to be *ready*. We upgraded `docker-compose.yml` with explicit healthcheck probes and `condition: service_healthy`. Now FastAPI waits until Redis answers `PONG`, and Nginx waits until FastAPI passes `/health` before serving traffic.

### SCENE 4 — EDGE RATE LIMITING & VERIFICATION
**VISUAL** — `dashboard/nginx.conf` highlights `limit_req_zone ... rate=10r/s` and `limit_req_status 429`. Terminal runs `docker ps` showing `(healthy)` badges and `curl` confirming `200 OK` on both `/health` and `/metrics`.
**VO:**
Finally, we added Nginx rate limiting (`10 requests per second` per IP) and security headers right at the reverse proxy so burst traffic gets rejected with a `429 Too Many Requests` before it ever touches our PyTorch inference engine.

### SCENE 5 — SCAFFOLDED TASK & CLOSE
**VISUAL** — Hard cut to mono text.
`TASK: Verify readiness, not just uptime.`
**VO:**
A running container is not a healthy service. Probe your dependencies, throttle your edge, and always read your verification logs.
Liam, for Onkar Bhujbal and Humanitarians AI.