# Frictional log — Reverse Proxies & Multi-Stage Containers

## 2026-12-10 — the project update, in two aspect ratios

**What I was working on.** A STEM explainer on reverse proxies, multi-stage Docker builds, and production deployment hygiene for AI systems.

**What I tried, and what I expected.**
- I initially tried to explain both forward proxies and reverse proxies alongside Nginx worker-process internals in Scene 2.

**Where it resisted, and what I did next.**
- Explaining forward proxies vs. reverse proxies and Nginx event-loop mechanics ate up too much runtime and diluted the core takeaway.
- I cut forward proxies entirely and used the restaurant front-counter vs. kitchen metaphor to show *why* a reverse proxy hides internal microservices behind a single door, then paired it with the shipping-crate metaphor for multi-stage Docker builds.

**What Claude contributed, and what I did with it.**
- Mine: Pairing reverse proxies with multi-stage builds as the two core pillars of transitioning an AI project from laptop prototype to production.
- Claude's: The restaurant kitchen hook and the shipping-crate-with-tools visual for illustrating container bloat vs. lean runtime images.

**What I understand now, and what I still do not.**
- Understood: Production deployment isn't just about making code run on another machine—it is about shrinking your runtime attack surface and controlling every entry point into your private service network.