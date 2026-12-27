# Week 16: Resilience Engineering — Healthchecks, Rate Limiting & Graceful Degradation

**Series:** STEM AI Explainer
**Runtime target:** 2:45
**Format:** 3840 × 2160 (4K UHD), 24 fps. Dual Render: 16:9 AND 9:16.

### SCENE 1 — HOOK
**VISUAL** — Ground fill. A restaurant opens its doors at 8:00 AM sharp—the lights are on, the sign says `OPEN`, but the ovens are cold and the chef hasn't arrived yet. Customers flood in and immediately walk out angry.
**ON SCREEN:** `RUNNING ≠ READY`
**VO:**
Hi, I am Onkar Bhujbal. Just because a server process is running does not mean it is ready to serve users. In AI engineering—where containers have to load multi-hundred-megabyte neural networks and connect to vector databases—that gap between *started* and *ready* causes cascading outages. Today, we are breaking down Resilience Engineering: Healthchecks, Rate Limiting, and Graceful Degradation.

### SCENE 2 — LIVENESS VS. READINESS PROBES
**VISUAL** — Two glowing diagnostic badges side-by-side. Left: `Liveness` ("Is the process alive?"). Right: `Readiness` ("Can it reach Redis, the DB, and is the AI model loaded?"). Traffic only routes when Readiness turns green.
**VO:**
Production orchestrators like Docker and Kubernetes rely on two kinds of healthchecks. A liveness probe asks if the process has crashed. A readiness probe asks a harder question: *are your downstream dependencies connected and is your model actually loaded in memory?* By gating traffic behind readiness checks, load balancers never send live users into a half-booted AI container.

### SCENE 3 — RATE LIMITING AT THE EDGE
**VISUAL** — A flood of 500 red request arrows rushes toward an AI inference server. An Nginx shield steps in, letting 10 green arrows per second through while cleanly bouncing the flood back with `HTTP 429 Too Many Requests`.
**VO:**
AI inference is expensive. A single unthrottled script or accidental infinite loop can pin your CPU at 100% and take down the entire service for everyone else. Rate limiting at the reverse proxy acts as a pressure valve—capping requests per IP and returning `HTTP 429` at the edge before abusive traffic ever reaches your model.

### SCENE 4 — GRACEFUL DEGRADATION
**VISUAL** — The Redis cache node flickers red (`OFFLINE`). Instead of the whole system crashing with a `500`, the Gatekeeper calmly bypasses the cache, logs a warning, and falls back to ChromaDB directly.
**VO:**
Finally, resilient systems plan for failure. Graceful degradation means if a secondary component like Redis goes down, your system doesn't implode—it falls back to a slower, safe path and flags its `/health` endpoint as degraded so engineers can fix it without downtime.

### SCENE 5 — SCAFFOLDED TASK & CLOSE
**VISUAL** — Hard cut to mono text.
`TASK: Design for the day a dependency fails.`
**VO:**
Check readiness, throttle at the edge, and degrade gracefully. That is how prototypes survive production.
Liam, for Onkar Bhujbal and Humanitarians AI.