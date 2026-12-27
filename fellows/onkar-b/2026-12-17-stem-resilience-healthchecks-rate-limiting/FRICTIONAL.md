# Frictional log — Resilience Engineering

## 2026-12-17 — the project update, in two aspect ratios

**What I was working on.** A STEM explainer covering resilience engineering patterns (healthchecks, rate limiting, and graceful degradation) for production AI microservices.

**What I tried, and what I expected.**
- I initially drafted Scene 3 around token-bucket vs. leaky-bucket mathematical algorithms for rate limiting.

**Where it resisted, and what I did next.**
- Explaining token-bucket math inside a 2:45 explainer pulled focus away from *why* AI workloads specifically need edge protection.
- I cut the algorithm math and focused on the practical systems takeaway: AI inference is CPU/GPU-heavy, so rejecting burst traffic at the Nginx edge (`429`) protects the entire pipeline from resource exhaustion.

**What Claude contributed, and what I did with it.**
- Mine: Connecting `RUNNING ≠ READY` directly to the cold-start delay of loading ML models and connecting to Redis/ChromaDB.
- Claude's: The cold-oven restaurant hook and pairing liveness/readiness, edge rate limiting, and graceful degradation into one cohesive resilience arc.

**What I understand now, and what I still do not.**
- Understood: Resilience isn't about preventing every component from ever failing—it's about isolating failures, gating traffic until dependencies are ready, and keeping the core service alive under load.