# Week 14: CORS, JWT & Securing Full-Stack AI Systems

**Series:** STEM AI Explainer
**Runtime target:** 2:45
**Format:** 3840 × 2160 (4K UHD), 24 fps. Dual Render: 16:9 AND 9:16.

### SCENE 1 — HOOK
**VISUAL** — Ground fill. A developer finishes building a sleek AI dashboard, hits refresh, and a massive red browser wall slams down: `BLOCKED BY CORS POLICY`.
**ON SCREEN:** `CROSS-ORIGIN BLOCKED`
**VO:**
Hi, I am Onkar Bhujbal. Every full-stack developer has hit the dreaded red CORS error the moment they connect a frontend to an AI backend. It feels like the browser is fighting you—but it is actually saving you. Today, we are breaking down CORS, JSON Web Tokens, and how engineers secure full-stack AI applications from the browser all the way to the model.

### SCENE 2 — WHAT CORS ACTUALLY PROTECTS
**VISUAL** — Two browser tabs side by side: `evil-site.com` tries to send a hidden request to `bank-ai.internal:8000`. The browser's Same-Origin Policy intercepts it with a shield before any data leaks.
**VO:**
By default, browsers enforce the Same-Origin Policy: a web page running on one domain or port cannot silently read data from another. Without it, any malicious website you open could quietly query your internal AI APIs in the background. Cross-Origin Resource Sharing, or CORS, is how your backend hands the browser a strict guest list—explicitly naming which frontend origins are allowed to talk to it.

### SCENE 3 — STATELESS SECURITY WITH JWT
**VISUAL** — A signed JSON Web Token splits into its three glowing color-coded parts: `Header`, `Payload`, and `Signature`. An API server verifies the cryptographic signature without touching a database.
**VO:**
Once the browser allows the connection, the server still needs to know *who* is asking. That is where JSON Web Tokens come in. Instead of storing session state in server memory, a JWT is a cryptographically signed badge. The frontend sends it in the `Authorization: Bearer` header, and any microservice can instantly verify the signature and expiration without a single database lookup.

### SCENE 4 — DEFENSE IN DEPTH FOR AI
**VISUAL** — An incoming request passes through three concentric rings: `1. CORS Origin Check`, `2. JWT Signature & Expiry`, `3. AI Guardrail / Vector Ledger`.
**VO:**
Securing an AI system isn't just about prompt injection—it is about defense in depth. CORS protects your users from rogue browser tabs, JWT protects your endpoints from unauthorized callers, and your AI guardrails protect your business from hallucinations. Every layer has a distinct job.

### SCENE 5 — SCAFFOLDED TASK & CLOSE
**VISUAL** — Hard cut to mono text.
`TASK: Never wildcard your security.`
**VO:**
Respect the browser's guardrails, sign your tokens, and never leave `allow_origins=["*"]` in production.
Liam, for Onkar Bhujbal and Humanitarians AI.