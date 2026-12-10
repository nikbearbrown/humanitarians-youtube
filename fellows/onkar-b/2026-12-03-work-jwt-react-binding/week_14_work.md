# Week 14: Live JWT API Binding & CORS Integration

**Series:** Provenance Gatekeeper Development Log
**Runtime target:** 2:45
**Format:** 3840 × 2160 (4K UHD), 24 fps. Dual Render: 16:9 AND 9:16.

### SCENE 1 — HOOK
**VISUAL** — Ground fill. The React dashboard from Week 13 sits on screen, looking sharp—until a red banner stamps over it: `MOCK DATA`.
**VO:**
Hi, I am Onkar Bhujbal. Last week, we built the React monitoring dashboard for our Provenance Gatekeeper, complete with KPI cards, container health strips, and a filterable hallucination ledger. But it was running on static mock JSON. This week, we are closing out Phase 3 by cutting the training wheels: enabling CORS on FastAPI, authenticating the browser with stateless JWT tokens, and streaming live intercepted payloads straight from our backend.

### SCENE 2 — UNLOCKING CORS ON FASTAPI
**VISUAL** — `app/main.py` appears. `CORSMiddleware` highlights `allow_origins=["http://localhost:5173"]`, drawing a clean authorized bridge from port 5173 (Vite) to port 8000 (FastAPI).
**VO:**
Because our React portal runs on port 5173 and our FastAPI microservice runs on port 8000, the browser treats them as two completely different origins and blocks requests by default. To safely open that bridge, we configured FastAPI's `CORSMiddleware` to explicitly whitelist our dashboard origin, keeping the API locked down against unauthorized cross-site traffic.

### SCENE 3 — THE JWT LOGIN FLOW
**VISUAL** — The React Sign-In screen submits credentials to `POST /token`. A glowing JWT Bearer token returns, locks into `sessionStorage`, and attaches to the `Authorization` header of `GET /dashboard/summary`.
**VO:**
Next, we built a dedicated API client in React. When an operator signs in, the frontend sends an OAuth2 form-encoded request to our `/token` endpoint, receives a signed JWT, and attaches it as a Bearer header on every call to `/dashboard/summary`. If a token ever expires and FastAPI returns a `401 Unauthorized`, the UI automatically clears the session and locks the screen.

### SCENE 4 — LIVE END-TO-END VERIFICATION
**VISUAL** — Split screen. Left: Terminal runs `python tests/test_n8n_alert.py`, triggering a Magnitude Error. Right: Operator clicks `Refresh` on the React portal; the Hallucinations Blocked counter ticks up and the new payload instantly appears in the table.
**VO:**
And here is the full pipeline working end-to-end. A fabricated financial claim hits our FastAPI endpoint, gets caught by ChromaDB, triggers an n8n alert, increments our Prometheus counter, and surfaces live in the React governance portal—zero mock data left.

### SCENE 5 — SCAFFOLDED TASK & CLOSE
**VISUAL** — Hard cut to mono text.
`TASK: Close the loop from model to screen.`
**VO:**
From vector database to Redis cache, Prometheus telemetry, and a JWT-secured React control plane—our Provenance Gatekeeper is officially full-stack.
Liam, for Onkar Bhujbal and Humanitarians AI.