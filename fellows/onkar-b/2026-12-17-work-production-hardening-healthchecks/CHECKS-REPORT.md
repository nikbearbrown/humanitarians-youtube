# Explainer — Production Hardening: Healthchecks, Rate Limiting & Telemetry Recovery

**Week:** 14 Dec – 20 Dec 2026
**Type:** Work update

- **Drive:** https://drive.google.com/drive/folders/17isvlzMhJAALzt4FLs_Mt_AThrgfoiJo
- **Code & Verification PR:** <paste your mycroft Week 16 PR URL here>

## What it covers
Resolving the `GET /metrics 404` regression caught during Week 15 verification, adding a dependency-aware `/health` readiness endpoint (Redis + SQLite), upgrading `docker-compose.yml` to enforce `condition: service_healthy` startup ordering, and configuring Nginx edge rate limiting (`429`) and HTTP security headers.

## Why this topic, this week
Continues Phase 4 (Production Deployment). Launching five containers is only half the battle; production AI microservices must verify dependency readiness before accepting traffic, protect heavy ML inference endpoints from burst abuse, and guarantee continuous Prometheus telemetry.

## Limits
- Source files for the video: see the Drive folder.