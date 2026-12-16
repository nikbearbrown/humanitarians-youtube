# SOURCES - Why I Didn't Use the Vector Index (Donor-Assistant Ep. 5)

Primary (repo: donor-assistant):
- DECISIONS.md - D32 (exact cosine, filter first), D30 (HNSW incompleteness + determinism bug), D26 (HNSW vs exact tie; Postgres FTS 100/104; BM25), D18 (Postgres full-text AND matching).
- ARCHITECTURE.md - the served path table (Search: exact cosine, filter first, D32).
- search/retrievers.py - dense_sql_exact (filter first, exact cosine); HNSW index not used in serving.
- reports/step4_retrieval_test_baseline.md - retrieval A/B numbers.

External:
- Charity Navigator Data API (Essentials plan) - the only data source for the project.

All figures are CN fields or counts measured in the repo. No external numbers introduced.
