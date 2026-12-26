# Explainer — Resilience Engineering: Healthchecks, Rate Limiting & Graceful Degradation

**Week:** 14 Dec – 20 Dec 2026
**Type:** STEM AI Explainer

- **Drive:** https://drive.google.com/drive/folders/1qSkerAZP6ubT3iR4vpv4_lJTHJQQDmfG

## What it covers
The difference between container liveness and dependency-aware readiness probes, how edge rate limiting (`HTTP 429`) protects expensive AI inference pipelines from burst traffic, and why graceful degradation prevents secondary outages (like a cache failure) from crashing core services.

## Why this topic, this week
Pairs directly with the Week 16 Work update where we added `/health` probes, `condition: service_healthy` startup ordering, and Nginx `limit_req_zone` throttling to the Provenance Gatekeeper stack.

## Limits
- Source files for the video: see the Drive folder.