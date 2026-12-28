# FACTCHECK — research-assistant-part-10

Status: checked 2026-11-20 by Claude against the Stage 3 doc (`Stage 3 - Keyword Search.md`: Part 3B, Steps 7–12; Stage 3 Wrap-Up) and the code at commits 57ef997..578d8cd (Nov 16–20); signed off by Rishabh.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00 | Part 9 (3A) filled the index; this week makes it answer; the settings question answered with a number | PASS | Stage 3 schedule (3A indexing, 3B search); Step 11 "Why" | — |
| 2 | B02 | Request validated once (`SearchQuery`); pure builder and pure parser, both tested without OpenSearch; only the client does I/O | PASS | Step 7 Decisions ("A pure function"); Step 8 Decisions ("Build and parse live together in `query.py`, both pure") | — |
| 3 | B02 | Brainstormed each step with Claude; Rishabh wrote the code | PASS | Claude's role as Rishabh stated it | Credit reworded |
| 4 | B03 | title^3, abstract^2, authors; comment: starting guesses, Step 11 measures them; text in `must` (scored), category/date in `filter`; no fuzziness | PASS | src/services/opensearch/query.py @57ef997, verbatim excerpt (… = omitted, two lines wrapped, one comment trimmed with …); Step 7 Decisions | Labelled |
| 5 | B04 | Expected `lte 2026-09-04` to mean midnight; `lte "2026-09-04"`, `lt "2026-09-05"`, `lte "2026-09-04‖/d"` all counted 198; OpenSearch rounds a date-only upper bound to end of day; dates UTC; no +1 day workaround | PASS | Step 7 "Checked first" | — |
| 6 | B05 | A field's highlight is missing when it didn't match (author-only match); `_score` survives date sort because it's the tie-breaker; a live surname search returned `title_highlight=None`, `abstract_highlights=[]` | PASS | Step 8 "Checked first" + Verify | — |
| 7 | B06 | GET because search reads; `NotFoundError` → 503 "not built yet", `ConnectionError` (covers timeouts) → 503 "temporarily unavailable"; anything else stays a 500 | PASS | src/routers/search.py @653b3d6, verbatim excerpt (docstring omitted, lines wrapped, one detail message trimmed with …); Step 9 Decisions | Labelled |
| 8 | B07 | Six bad inputs (blank q, size 51, offset 9995 + size 10, reversed dates, sort=newest, no q) all 422; same model validates and feeds the builder; alias removed → 503; OpenSearch stopped → 503, 200 again after start | PASS | Step 9 Decisions + "Verify" table | — |
| 9 | B08 | Bad requests 422 and `search()` never called; 11 tests, fake OpenSearch, 0.04 s; branch switched to 500 → exactly one test failed; restored; 69 tests in total | PASS | tests/test_search_api.py @784559c, verbatim excerpt (one inline comment moved to its own line, lines wrapped, … = omitted); Step 10 How + Verify | Labelled |
| 10 | B09 | 16 queries each with a written need; 5 variants each changing one thing; pooled top 5 = 115 papers; P@5 and MRR@5; judgments valid only for Sep 1–4, 803 papers | PASS | Step 11 Method; eval/search_judgments.json @3435e46 `corpus`; scripts/eval_search.py @3435e46 (`VARIANTS`, `DEPTH = 5`) | — |
| 11 | B10 | Judgments were Claude's at Rishabh's request, to save time, rechecked by him; the file says so; Claude also designed the variants; judged against the written need, title and abstract only, blind; 61 of 115 relevant; re-judging is a true/false edit | PASS | Step 11 "Judgments: by Claude, not by me"; eval/search_judgments.json @3435e46 verbatim excerpt (lines wrapped, … = omitted) | Labelled |
| 12 | B11 | baseline 0.62/0.89 · equal_boosts 0.65/0.88 · title_heavy 0.59/0.83 · fuzzy 0.60/0.89 · all_terms 0.59/0.88; +0.03 ≈ one paper every two queries, lower MRR; noise on 16 AI-judged queries; settings kept | PASS | Step 11 Results + Decisions | — |
| 13 | B12 | Fuzziness helped no query, hurt two (RAG 0.6 → 0.4; federated learning privacy 0.8 → 0.6); title_heavy worse on both; all_terms helps some, "prompt injection jailbreak" 1.0 → 0.2 (papers say one or the other); `minimum_should_match` 2-of-3 a possible later experiment | PASS | Step 11 Decisions | — |
| 14 | B13 | "RAG" 0.6 vs "retrieval augmented generation" 0.8; "multi-agent reinforcement learning" 0.2 in every variant (agents + RL without being multi-agent); BERT has no papers in the corpus | PASS | Step 11 "What keyword search can't do" | — |
| 15 | B14 | 803 papers indexed behind one alias; 69 tests, mypy on 44 files; 13 commits (3A 7, 3B 6), Nov 9–20; README commands run as written before committing; baseline P@5 0.62, MRR 0.89 | PASS | Wrap-Up "Numbers at the End of Stage 3", Build Log; Step 12 | — |
| 16 | B15 | A small AI-judged set can reject a clear loss but not crown a 0.03 lead; needs more queries and human judgments | PASS | Step 11 Decisions; Wrap-Up Deferred ("More queries and human judgments") | — |
| 17 | B16 | Verdict lines restate B03–B15 | PASS | as rows above | — |
| 18 | B17 | Handoff prompt: the viewer's own judged set | EXEMPT | Viewer task, built on row 10 | — |

Omitted by design: 3A details (Part 9), the course reference, results dated after Nov 20, and Learning 6 ("Save before running"), whose two breakages were in 3A.
