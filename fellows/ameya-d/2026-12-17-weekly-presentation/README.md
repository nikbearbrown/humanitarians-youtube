# Weekly Progress Report, 2026-12-17

**Project:** ESCI GraphRAG (does a product knowledge graph improve e-commerce search?), under the Measured RAG work
**Project Manager:** Sanjana Rao
**Fellow:** Ameya Deshmukh ([@Ameya-Deshmukh26](https://github.com/Ameya-Deshmukh26))
**Reporting period:** 2026-12-11 to 2026-12-17

## Summary

This week I built and measured **ESCI GraphRAG**, a study that asks a specific question and answers it with numbers: does a product knowledge graph actually improve e-commerce search, on Amazon's Shopping Queries (ESCI) dataset?

Repo: https://github.com/Ameya-Deshmukh26/esci-graphrag

What the system does, end to end:
- **LLM entity extraction** (Amazon Nova Lite on Bedrock, temperature 0, cached, closed-vocabulary guardrail) pulls type, category, audience, theme and models from product text.
- **Entity resolution** for brand, type and color, with audit CSVs.
- A **Neo4j product knowledge graph**: 10.5K products, 5.4K brands, 2.0K types, 1.3K models, plus substitute and complement edges mined from training queries only.
- **Query-to-graph linking**, then **graph-aware reranking and expansion** over a hybrid retrieval baseline.
- An **MCP server** (5 read-only tools) over the graph, and a **LangGraph shopping agent** (plan, act, answer, with a grounding check) that uses it.

## Results (the honest headline)

350 held-out test queries; all weights and thresholds tuned on 150 separate dev queries; 95% paired-bootstrap CIs (10,000 resamples) vs the hybrid baseline.

| System | nDCG@10 | Recall@100 (Exact) | vs hybrid |
|---|---|---|---|
| Hybrid (RRF), baseline | 0.599 | 0.898 | |
| + graph rerank | 0.604 | 0.898 | nDCG +0.005, CI [-0.005, +0.016] |
| + graph expand (type only) | 0.604 | 0.905 | Recall +0.0065, CI [+0.0025, +0.0111] |

- **Graph reranking does not significantly move nDCG overall** (the interval includes 0). I report that plainly rather than claiming a win.
- **The graph helps where it understands the query:** on the 80 test queries with a linked brand, nDCG@10 improves +0.027 (borderline, CI [-0.002, +0.056]).
- **Type-based graph expansion gives a small but significant recall gain** (0.898 to 0.905).
- **Error analysis found the real ceiling:** of 275 Exact products the baseline misses, many are typos or vague queries, so the next gain is spelling robustness, not more graph.

## Evidence and links

- **Repo (public):** https://github.com/Ameya-Deshmukh26/esci-graphrag
- **35 design decisions with reasons, alternatives, and measured evidence:** `docs/DECISIONS.md`
- **Full walkthrough from standard RAG concepts:** `docs/HOW_IT_WORKS.md`
- **Eval harness and error analysis:** `eval/run_eval.py`, `eval/diagnose.py`
- **This week's deck:** [slides.html](slides.html)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Hours:** `weekly-hours/2026-12-17-weekly-hours.md`

## Also this week (fellows repo housekeeping)

- Brought all prior weekly reports and the Charity Navigator season onto main (merged PR #483 once write access activated).
- Synced the UX-fixed 9:16 Shorts for all 16 earlier reels directly to main.
- Relocated the profile intro video to `fellows/profiles/ameya-d/` per the profiles convention.

## Presentation

Deck included as `slides.html`. **[Ameya: mark whether this was presented to the team this week.]**
