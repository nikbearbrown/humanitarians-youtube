# Week 15: Reverse Proxies & Multi-Stage Containers in Production AI

**Series:** STEM AI Explainer
**Runtime target:** 2:45
**Format:** 3840 × 2160 (4K UHD), 24 fps. Dual Render: 16:9 AND 9:16.

### SCENE 1 — HOOK
**VISUAL** — Ground fill. A restaurant kitchen has no front counter or host stand—customers walk straight past the stoves, open the fridge, and grab plates directly from the chefs.
**ON SCREEN:** `NO FRONT DOOR`
**VO:**
Hi, I am Onkar Bhujbal. You would never let restaurant guests wander straight into the kitchen to talk to the chefs. Yet many developers deploy AI projects by exposing every raw database, API port, and development server directly to the internet. Today, we are breaking down Reverse Proxies, Multi-Stage Docker Builds, and how production AI architectures stay fast, lean, and locked down.

### SCENE 2 — WHAT A REVERSE PROXY DOES
**VISUAL** — A sleek single doorway labeled `NGINX REVERSE PROXY (Port 80/443)` stands in front of a private network wall. Behind the wall sit `React UI`, `FastAPI`, `Redis`, and `ChromaDB`—all unreachable directly from the outside.
**VO:**
A Reverse Proxy—like Nginx—sits at the edge of your infrastructure as a single controlled front door. External users only ever talk to Nginx. Based on the URL path, Nginx serves static web files directly or quietly forwards `/api/` requests to your internal AI microservice. Your databases, caches, and internal ports stay completely hidden inside a private network.

### SCENE 3 — WHY MULTI-STAGE BUILDS MATTER
**VISUAL** — A shipping crate labeled `Single-Stage Build (900 MB)` packed with hammers, saws, blueprints, and one tiny finished chair. Next to it, `Multi-Stage Build (25 MB)` holds only the finished chair.
**VO:**
Meanwhile, Multi-Stage Docker builds solve container bloat. Building a modern AI dashboard or Python service requires heavy compilers, package managers, and gigabytes of build tools. In a multi-stage build, you compile your app in stage one, then copy *only* the final artifact into a stripped-down stage two image. Smaller images deploy faster, cost less to store, and leave attackers with almost nothing to exploit.

### SCENE 4 — DEV SERVER VS. PRODUCTION RUNTIME
**VISUAL** — Side-by-side comparison. Left: `Dev Server (Vite/Uvicorn --reload)` — hot reloading, single-threaded watchers, unminified code. Right: `Production (Nginx + Compiled Bundle)` — minified assets, high-concurrency event loop, sub-millisecond static delivery.
**VO:**
Development servers are built for convenience—watching files and hot-reloading on save. Production servers like Nginx are built for concurrency, caching, and resilience. Separating how you *build* software from how you *serve* it is what turns a laptop prototype into an enterprise AI platform.

### SCENE 5 — SCAFFOLDED TASK & CLOSE
**VISUAL** — Hard cut to mono text.
`TASK: Put one clean door in front of your stack.`
**VO:**
Keep your images lean, hide your internal services, and put a reverse proxy at the front door.
Liam, for Onkar Bhujbal and Humanitarians AI.