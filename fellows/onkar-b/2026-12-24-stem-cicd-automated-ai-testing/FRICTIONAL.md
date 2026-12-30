# Frictional log — CI/CD & Automated Smoke Testing

## 2026-12-24 — the project update, in two aspect ratios

**What I was working on.** A STEM explainer on CI/CD pipelines, automated smoke testing, and fail-fast quality gates for containerized AI applications.

**What I tried, and what I expected.**
- I initially drafted Scene 2 to cover the full CI/CD spectrum—including canary deployments, blue-green rollouts, and Kubernetes ArgoCD syncs.

**Where it resisted, and what I did next.**
- Packing canary and blue-green deployment strategies into a 2:45 explainer crowded out the core practical lesson for builders: how CI runners and black-box smoke tests stop broken containers before merge.
- I trimmed the scope to three tight beats: clean CI runners, mocked unit tests vs. live container smoke tests, and fail-fast PR merge gates.

**What Claude contributed, and what I did with it.**
- Mine: Grounding the explainer in real failures we hit earlier in Phase 4 (Windows bindings, silent `/metrics` 404s, and unhealthy containers).
- Claude's: The single-gear vs. assembled-car ignition metaphor for unit tests vs. black-box smoke tests.

**What I understand now, and what I still do not.**
- Understood: CI is not just automation for speed—it is an objective, reproducible verification receipt that runs on a neutral machine for every single Pull Request.