# Week 17: Automated CI/CD & Production Smoke Testing with GitHub Actions

**Series:** Provenance Gatekeeper Development Log
**Runtime target:** 2:45
**Format:** 3840 × 2160 (4K UHD), 24 fps. Dual Render: 16:9 AND 9:16.

### SCENE 1 — HOOK
**VISUAL** — Ground fill. Two terminal captures from Weeks 15 and 16 flash on screen: `GET /metrics 404 Not Found` and `gatekeeper-dashboard Up 3 minutes (unhealthy)`. A bold stamp hits the screen: `STOP CATCHING BUGS MANUALLY`.
**VO:**
Hi, I am Onkar Bhujbal. Over the past two weeks, our verification receipts caught two real production bugs: a silent Prometheus `/metrics` 404 and an Alpine IPv6 healthcheck mismatch on our Nginx dashboard. Catching those manually was great—but in production engineering, you never rely on memory alone. This week, we are fixing the dashboard healthcheck and wiring a GitHub Actions CI pipeline that builds, boots, and smoke-tests our entire five-container stack automatically on every Pull Request.

### SCENE 2 — FIXING THE IPv6 HEALTHCHECK QUIRK
**VISUAL** — `docker-compose.yml` highlights the single-line diff: `http://localhost:80/` crosses out and becomes `http://127.0.0.1:80/`. Immediately, `docker ps` flips `gatekeeper-dashboard` from red `(unhealthy)` to green `(healthy)`.
**VO:**
First, we resolved Week 16's dashboard healthcheck warning. Inside Alpine Linux, `wget` resolved `localhost` to IPv6 `::1`, while Nginx was only listening on IPv4. Pointing the probe to `127.0.0.1` turned `gatekeeper-dashboard` cleanly healthy across the board.

### SCENE 3 — THE BLACK-BOX SMOKE TEST SUITE
**VISUAL** — `tests/test_production_smoke.py` scrolls past four crisp pytest functions: `test_health_readiness_probe`, `test_prometheus_metrics_exposed`, `test_nginx_proxy_and_security_headers`, and `test_nginx_edge_rate_limiting`.
**VO:**
Next, we wrote an end-to-end production smoke test suite in Pytest. Instead of mocking dependencies, it hits the live Docker containers—verifying that `/health` sees Redis and SQLite, `/metrics` exports Prometheus counters, Nginx injects security headers, and a 35-request burst actually triggers an `HTTP 429` rate limit.

### SCENE 4 — GITHUB ACTIONS CI WORKFLOW
**VISUAL** — `.github/workflows/ci-gatekeeper.yml` animates a pipeline diagram: `Push / PR` → `docker compose up -d --build --wait` → `pytest -v` → `4 passed` (green checkmark).
**VO:**
Finally, we automated the whole flow in GitHub Actions. Every time a Pull Request opens, a clean Ubuntu runner compiles both Docker images, waits for `service_healthy`, runs our Pytest smoke suite, and blocks the merge if anything regresses.

### SCENE 5 — SCAFFOLDED TASK & CLOSE
**VISUAL** — Hard cut to mono text.
`TASK: Turn every manual check into a CI gate.`
**VO:**
Don't just fix a bug once—write a smoke test so it can never come back.
Liam, for Onkar Bhujbal and Humanitarians AI.