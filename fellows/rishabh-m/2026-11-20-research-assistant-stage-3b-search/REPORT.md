# Stage 3B — search: BM25 with filters and highlights, and a baseline in numbers

**Week:** 16–20 Nov 2026 · commit days Nov 16 · 18 · 20
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`578d8cd`](https://github.com/RishabhHM/AI-Research-Assistant/commit/578d8cd9e0a1f64b2022821bb4a7e32ab54983d5)

- **Drive:** https://drive.google.com/drive/folders/1lopNexZi4Dq6w49QvXoyxA_Vlbk94DHG
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** *Measure Before You Tune* — `research-assistant-part-10.mp4` (16:9, 5:29) · `short/research-assistant-part-10-short.mp4` (9:16, 1:13); script in [script.md](script.md), checks in [FACTCHECK.md](FACTCHECK.md)
- **Previous:** [Stage 3A](../2026-11-13-research-assistant-stage-3a-indexing/)

## What this stage was for

3A filled the index; 3B makes it answer. `GET /api/v1/search` ranks papers with BM25, with category and
date filters, date sorting and highlights that show why a paper matched — then a judged relevance check
turns "seems fine" into the numbers Stage 4 has to beat.

## What was built (6 commits)

| Step | What it does |
|---|---|
| Query builder | A pure function, `SearchQuery` → request body: `multi_match` on `title^3`, `abstract^2`, `authors` with `tie_breaker 0.3`; text in `must`, filters in `filter`; no fuzziness; highlights in `<mark>`. Validation lives in `SearchQuery` (`offset + size ≤ 10,000`, date order) |
| Client search | `parse_search_response` (pure) → typed `SearchHit` / `SearchResults`; flat highlights, missing ones handled |
| `GET /api/v1/search` | GET, not POST (reads data, idempotent). Bad input → **422**; no index yet or OpenSearch down → **503** with a reason; any other error stays a 500 so our bugs aren't blamed on OpenSearch |
| API tests | 11 tests with a fake OpenSearch, errors built exactly as `opensearch-py` builds them; breaking the 503 branch makes exactly one test fail |
| Relevance check | 16 judged queries, 5 variants each changing one thing, pooled top-5 judging (115 papers), P@5 and MRR@5; `scripts/eval_search.py` with `pool`, `judge` (blind, saves after every answer) and `score` |
| README | Stage 3 section, Key Learnings, Known Gaps |

## Results

| Variant | P@5 | MRR |
|---|---|---|
| **baseline (kept)** | **0.62** | **0.89** |
| equal_boosts | 0.65 | 0.88 |
| title_heavy (title^5) | 0.59 | 0.83 |
| fuzzy (`AUTO`, as in the course reference) | 0.60 | 0.89 |
| all_terms (`operator: and`) | 0.59 | 0.88 |

- **Kept the current settings.** `equal_boosts`' +0.03 is about one paper every two queries, with lower
  MRR: noise on 16 AI-judged queries, not evidence.
- **Fuzziness rejected with numbers:** it helped no query and hurt "RAG" (0.6 → 0.4).
- **`all_terms` not the default:** it helps some queries but drops "prompt injection jailbreak" 1.0 → 0.2.
- **What keyword search can't do** (the case for Stage 4): acronyms ("RAG" 0.6 vs "retrieval augmented
  generation" 0.8) and concepts ("multi-agent reinforcement learning" 0.2 in every variant).

**Baseline for Stage 4: P@5 0.62, MRR 0.89.**

## Stage 3 end state

| | |
|---|---|
| Papers indexed | 803 (Sep 1–4 cs.AI), one index behind the alias |
| Tests | 69, plus mypy on 44 files |
| Commits | 3A: 7 · 3B: 6 |

## Who did what

I brainstormed each step with Claude and wrote the code myself; Claude helped with error handling, tests and logic checks.
The relevance judgments were made by Claude at my request, to save time, and I rechecked them (`judged_by` in the file says so).
Details in the [frictional log](FRICTIONAL.md).
