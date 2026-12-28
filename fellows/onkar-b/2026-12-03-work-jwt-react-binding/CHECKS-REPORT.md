# Explainer — Live JWT API Binding & CORS Integration

**Week:** 30 Nov – 06 Dec 2026
**Type:** Work update

- **Drive:** https://drive.google.com/drive/folders/15vNOQ5xd3aYyWJqidhoIQOGJy0UlAmjr

## What it covers
Replacing the React dashboard's mock telemetry with live, JWT-authenticated FastAPI endpoints. Covers configuring `CORSMiddleware`, exposing a SQLite + Redis-backed `/dashboard/summary` route, building an OAuth2 form-encoded `/token` login flow in React, and handling `401 Unauthorized` session expiration.

## Why this topic, this week
Completes Phase 3 (Visualization) and brings the entire Provenance Gatekeeper stack—FastAPI, ChromaDB, Redis, Prometheus, n8n, and React—together as a live, secure full-stack system.

## Limits
- Source files for the video: see the Drive folder.