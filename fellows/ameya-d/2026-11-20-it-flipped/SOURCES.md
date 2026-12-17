# SOURCES — My Fix Looked Worse, Then It Flipped (Donor-Assistant Ep. 4)

Primary (repo: donor-assistant):
- DECISIONS.md — D27 (query rewrite v1: first looked worse, pooling bias 28.7%, re-judged, flipped to +0.029 Titan / +0.065 Cohere), D34 (Nova Micro parser: exact match 95.2%, $0.000009/query, p50 397 ms, full retriever vs search core tie -0.002), D35 (ambiguous rating words), D47 and D47 update (parser v2: fields state/city/min_stars/quality_words/search_text/in_scope; exact match 95.2%; deployed).
- reports/step4_iteration1_rewrite.md — the rewrite A/B after re-pooling (D27).
- PANEL_NOTES.md — Iteration 1 row ("29% of its top 5 was ungraded; fixed: +0.065 nDCG@5") and Parser row ("95% exact match; retrieval tie -0.002").
- search/query_rewrite.py — deterministic rewrite (no LLM).

External:
- Amazon Bedrock: Nova Micro (the parser model).
- Charity Navigator Data API (Essentials) — the only data source (D4).

All figures are measured in the repo (MLflow experiment donor-retrieval). No external numbers introduced.
