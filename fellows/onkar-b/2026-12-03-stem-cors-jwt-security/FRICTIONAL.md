# Frictional log — CORS & JWT Security

## 2026-12-03 — the project update, in two aspect ratios

**What I was working on.** A STEM explainer covering CORS, stateless JWT authentication, and defense-in-depth security for full-stack AI apps.

**What I tried, and what I expected.**
- I initially drafted Scene 2 around HTTP `OPTIONS` preflight headers (`Access-Control-Allow-Methods`, `Access-Control-Max-Age`), thinking the protocol-level detail would make it feel more authoritative.

**Where it resisted, and what I did next.**
- Listing raw HTTP header names bogged down the pacing in a 2:45 video and hid the *why* behind CORS.
- I reframed Scene 2 around the malicious-tab attack scenario so viewers immediately grasp *why* the browser blocks cross-origin reads, then tied CORS + JWT + AI Guardrails together as three concentric layers of defense in depth.

**What Claude contributed, and what I did with it.**
- Mine: Connecting web security primitives (CORS/JWT) directly to AI governance rather than treating AI safety as purely prompt-level.
- Claude's: The three-ring defense-in-depth visual in Scene 4 and the closing warning against wildcarding `allow_origins=["*"]` in production.

**What I understand now, and what I still do not.**
- Understood: CORS is a browser-enforced protection for the user, not a server firewall—pairing strict CORS origins with cryptographic JWT validation is what actually secures an AI API.