# Frictional log — CI/CD & Automated Smoke Testing

## 2026-12-24 — the project update, in two aspect ratios

**What I was working on.** Fixing the `gatekeeper-dashboard` healthcheck status caught in Week 16, writing an automated black-box smoke test suite, and adding a GitHub Actions CI workflow for the Provenance Gatekeeper stack.

**What I tried, and what I expected.**
- In Week 16, I expected `wget -qO- http://localhost:80/` inside `nginx:1.27-alpine` to mark `gatekeeper-dashboard` as `(healthy)`, and I was verifying `/health`, `/metrics`, and Nginx headers manually with `curl.exe`.

**Where it resisted, and what I did next.**
- **Alpine IPv6 Healthcheck Failure:** Week 16's `docker ps` receipt flagged `gatekeeper-dashboard` as `(unhealthy)` because BusyBox `wget` resolved `localhost` to `::1` (IPv6) while Nginx only bound to IPv4 `0.0.0.0:80`. Switching the probe URL to `http://127.0.0.1:80/` turned the container cleanly `(healthy)`.
- **HEAD vs. GET on FastAPI Health Route:** Week 16's `curl.exe -I` check revealed FastAPI's `@app.get("/health")` returns `405 Method Not Allowed` on `HEAD` requests. In `tests/test_production_smoke.py`, I explicitly used `GET` against `http://localhost:3000/api/health` to validate both the JSON payload and Nginx's security headers cleanly.
- **Rate-Limit Test Determinism:** Testing Nginx's `limit_req_zone` (`10r/s`, `burst=20`) requires sending more than 20 rapid requests in a tight loop; sending 35 sequential requests reliably triggers both `200` and `429` status codes without flaking.

**What Claude contributed, and what I did with it.**
- Mine: Turning the exact manual checks from Weeks 15–16 into automated CI gates so regressions like `/metrics 404` or unhealthy containers fail the PR automatically.
- Claude's: Diagnosing the Alpine IPv6 `::1` vs. `127.0.0.1` quirk, structuring the four Pytest smoke assertions, and drafting the `docker compose up -d --build --wait` GitHub Actions workflow.

**What I understand now, and what I still do not.**
- Understood: Manual verification catches today's bug, but CI smoke testing against real containers prevents yesterday's bugs from ever re-entering `main`.