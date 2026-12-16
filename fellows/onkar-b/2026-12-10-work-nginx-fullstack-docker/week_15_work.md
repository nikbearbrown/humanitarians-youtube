# Week 15: Production Full-Stack Docker & Nginx Reverse Proxy

**Series:** Provenance Gatekeeper Development Log
**Runtime target:** 2:45
**Format:** 3840 × 2160 (4K UHD), 24 fps. Dual Render: 16:9 AND 9:16.

### SCENE 1 — HOOK
**VISUAL** — Ground fill. Two PowerShell windows sit side-by-side: one running Docker Compose, the other manually running `npm run dev` on port 5173. A red stamp slams over `npm run dev`: `DEV SERVER ONLY`.
**VO:**
Hi, I am Onkar Bhujbal. Last week, we wired our React dashboard to our live JWT-protected FastAPI backend. It works great locally—but running Vite's development server in a separate terminal is not production architecture. This week, we are kicking off Phase 4 by containerizing our React portal with a multi-stage Dockerfile and putting an Nginx reverse proxy in front of the entire Provenance Gatekeeper stack.

### SCENE 2 — MULTI-STAGE DOCKER BUILD
**VISUAL** — `dashboard/Dockerfile` splits into two panes. Left: `Stage 1 (node:22-alpine)` compiling `node_modules` into `dist/` (800 MB). An arrow carries only the tiny `dist/` folder into Right: `Stage 2 (nginx:1.27-alpine)` (~25 MB).
**VO:**
If you ship Node.js and `node_modules` inside a frontend container, you end up with an 800-megabyte image full of build tools your production server never needs. Instead, we wrote a multi-stage Dockerfile. Stage one uses Node 22 Alpine to compile our Vite bundle into static HTML, CSS, and JavaScript. Stage two discards Node completely and copies only that tiny `dist` folder into an Alpine Nginx container.

### SCENE 3 — THE NGINX REVERSE PROXY
**VISUAL** — `dashboard/nginx.conf` highlights `location /api/ { proxy_pass http://gatekeeper:8000/; }`. Browser traffic hits `localhost:3000`—static assets load from Nginx, while `/api/token` and `/api/dashboard/summary` route seamlessly inside Docker to FastAPI.
**VO:**
Next, we configured Nginx as a reverse proxy. Every browser request hits port 3000. Standard routes serve our React interface, while any request to `/api/` is forwarded across Docker's private network straight to our FastAPI container on port 8000. Because the browser now talks to a single origin, cross-origin CORS preflight headaches disappear completely.

### SCENE 4 — ONE-COMMAND ORCHESTRATION
**VISUAL** — Terminal runs `docker compose up -d --build`. Five green containers light up in `docker ps`: `gatekeeper-dashboard`, `provenance-gatekeeper`, `redis-cache`, `prometheus-telemetry`, and `n8n-automation`. Browser opens `localhost:3000` with crisp white headings and live telemetry.
**VO:**
With the new `dashboard` service wired into `docker-compose.yml`, one single command launches our entire five-container AI governance stack. Zero manual terminals, zero local Node version mismatches, and a clean, production-ready web portal at port 3000.

### SCENE 5 — SCAFFOLDED TASK & CLOSE
**VISUAL** — Hard cut to mono text.
`TASK: Ship static builds, not dev servers.`
**VO:**
Never deploy a development server. Compile in stage one, serve with Nginx in stage two, and unify your stack behind a reverse proxy.
Liam, for Onkar Bhujbal and Humanitarians AI.