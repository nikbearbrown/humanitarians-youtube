# Explainer — Production Full-Stack Docker & Nginx Reverse Proxy

**Week:** 07 Dec – 13 Dec 2026
**Type:** Work update

- **Drive:** https://drive.google.com/drive/folders/1Gxwb_WJAMQCoGI9tM87IuHnCEb-J0vt6

## What it covers
Containerizing the React + Vite monitoring dashboard using a two-stage Dockerfile (`node:22-alpine` → `nginx:1.27-alpine`), configuring an Nginx reverse proxy (`nginx.conf`) to route `/api/` traffic to FastAPI over Docker's internal network, and unifying all five microservices inside `docker-compose.yml`.

## Why this topic, this week
Kicks off Phase 4 (Production Deployment). Running `npm run dev` on the host machine is fragile and ties the stack to local Node versions and OS-specific bindings. Multi-stage containerization with Nginx makes the entire Provenance Gatekeeper reproducible with a single `docker compose up -d --build`.

## Limits
- Source files for the video: see the Drive folder.