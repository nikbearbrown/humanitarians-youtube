# SOURCES - +0.046 Quality for +2 Seconds (Donor-Assistant Ep. 6)

Primary (repo: donor-assistant):
- DECISIONS.md - D33 (reranker A/B on complete served search; +0.046; latency; cost), D31 (reranker setup), D33 update (not adopted; switchable), D41 (RERANK_ENABLED off).
- app/settings.py - RERANK_ENABLED default off, switchable without a redeploy; RERANK_INPUT_K = 20.
- ARCHITECTURE.md - reranker row (Cohere Rerank 3.5, OFF by default, config flag).

External:
- Charity Navigator Data API (Essentials plan) - the only data source for the project.

All figures are CN fields or counts measured in the repo. No external numbers introduced.
