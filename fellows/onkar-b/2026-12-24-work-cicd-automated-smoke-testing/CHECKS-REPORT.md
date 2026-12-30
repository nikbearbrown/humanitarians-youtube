# Explainer — Automated CI/CD & Production Smoke Testing with GitHub Actions

**Week:** 21 Dec – 27 Dec 2026
**Type:** Work update

- **Drive:** https://drive.google.com/drive/folders/1jR5sUWhauTTFlV0dNoWHYycog9fEvUew
- **Code & Verification PR:** <paste your mycroft Week 17 PR URL here>

## What it covers
Resolving the Week 16 `gatekeeper-dashboard` IPv6 healthcheck quirk (`localhost` → `127.0.0.1`), building a live black-box Pytest smoke suite (`tests/test_production_smoke.py`) covering `/health`, `/metrics`, Nginx security headers, and `429` rate limiting, and automating full-stack Docker builds and verification inside GitHub Actions (`.github/workflows/ci-gatekeeper.yml`).

## Why this topic, this week
Advances Phase 4 (Production Deployment). Weeks 15 and 16 proved how valuable real terminal receipts are for catching silent regressions. Automating those exact checks in CI guarantees that every future commit is verified on a clean Linux runner before reaching `main`.

## Limits
- Source files for the video: see the Drive folder.