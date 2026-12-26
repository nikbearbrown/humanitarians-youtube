# Stage 4B — hybrid search: keywords and meaning, fused by rank

**Week:** 30 Nov – 4 Dec 2026 · commit days Nov 30 · Dec 2
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`9000af0`](https://github.com/RishabhHM/AI-Research-Assistant/commit/9000af0b81aabc2029175b52cea98f1ce40c2084)

- **Drive:** https://drive.google.com/drive/folders/1DCEPyckXR0Xifu1cIT4qdHeZZn1zYrWx
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `research-assistant-part-12.mp4` (16:9, 5:02) · `short/research-assistant-part-12-short.mp4` (9:16, 1:05) — *backfilled video*
- **Previous:** [Stage 4A](../2026-11-27-research-assistant-stage-4a-embeddings/)

## What this stage was for

4A showed keyword search and vectors fail on different queries. 4B combines them: `/search` gains
`mode=bm25|vector|hybrid`, hybrid fuses the two by reciprocal rank fusion, and a judged relevance check
decides the default. Two commit days this week, by choice: Steps 6–7 on Nov 30, Steps 8–10 on Dec 2.

## What was built (5 commits)

| Step | What it does |
|---|---|
| 6 · Vector query + RRF | Probed the real chunk index first (below). Fusion in the app, at paper level: BM25 over the papers index (unchanged, already measured) + k-NN over chunks collapsed to each paper's best chunk, fused by rank (`1 / (60 + rank)` per list). Filters inside the k-NN; vectors never returned in `_source` |
| 7 · `/search?mode=` | One response shape for all modes, plus each paper's best-matching chunk; `sort=date` only with bm25; vector and hybrid rank a fixed window of 100 papers and page through it; a 10 s query timeout; model down → vector/hybrid 503 with "mode=bm25 still works", bm25 unaffected |
| 8 · Mode tests | The rules pinned through the HTTP layer with fake clients; three deliberate breakages each failed exactly one test |
| 9 · Relevance check | Same 16 queries and rules as Stage 3, scored on what `/search` returns; decision rule written before scoring; hybrid became the default |
| 10 · README | Stage 4 wrap-up; the papers index stays (BM25 over papers is half of the fusion) |

## Where fusion can run (probes on the real chunk index)

| Probe | Result |
|---|---|
| Plain k-NN, 10 hits | only 5 distinct papers (one parsed paper took 3 slots) |
| k-NN + `collapse` on `arxiv_id` | 10 distinct papers ✓ |
| Native hybrid query + RRF | works, but fuses **chunks** |
| Native hybrid + `collapse` | `collapse` **silently ignored** |

## Results

| Measure | Value |
|---|---|
| "GNN", fused | the 3 papers in both lists are the fused top 3 (0.0325, 0.0311, 0.0308); single-list ~0.016 |
| Paging | hybrid offset 0 + 5 and 5 + 5 == size 10 |
| Ollama stopped | vector/hybrid 503 with the hint; bm25 200 |
| Tests | 109 after Step 8; 111 after Step 9 |

| Variant | P@5 | MRR |
|---|---|---|
| bm25 (baseline) | 0.625 | 0.887 |
| vector | 0.613 | 0.812 |
| **hybrid** | **0.675** | 0.875 |
| hybrid, k = 20 | 0.675 | 0.875 |

Decision rule, written before scoring: hybrid becomes the default if P@5 ≥ bm25 + 0.05 and MRR ≥ bm25 −
0.03. Hybrid cleared it with no margin (54 relevant papers vs 50). Two consequences handled: no mode with
`sort=date` means bm25, and a search without a mode falls back to bm25 visibly when the model is down; an
explicit vector or hybrid mode is still a 503.

## Limits

Only 38 of 803 papers have body chunks, so this mostly measures vectors over abstracts. The judgments
are on 16 queries; more queries are needed before small differences mean much.
