# FACTCHECK — research-assistant-part-12

Status: checked 2026-12-17 by Claude against the Stage 4 doc (`Stage 4 - Hybrid Search.md`: Part 4B, Steps 6–10) and the code at commits ddb54fd..9000af0 (Nov 30, Dec 2); signed off by Rishabh.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B02 | Probes on the real chunk index: plain k-NN 10 hits / 5 papers (one paper took 3 slots); collapse → 10 papers; native hybrid fuses chunks; hybrid + collapse silently ignored the collapse | PASS | Step 6 "Checked first" table | — |
| 2 | B03 | Fusion in the app at paper level: BM25 on the papers index (unchanged, measured) + k-NN on chunks collapsed to best chunk; two ranked lists fused; papers index stays; two requests | PASS | Step 6 Decisions | — |
| 3 | B04 | Ranks only; 2nd in both beats 1st in one; BM25 and cosine never added; k = 60; ties by better single rank then id | PASS | Step 6 RRF decision; fusion.py @ddb54fd verbatim, one comment moved above, … = omitted | Labelled |
| 4 | B05 | "GNN": 3 papers in both lists = fused top 3 (0.0325, 0.0311, 0.0308); single-list ~0.016; one vector hit a section chunk | PASS | Step 6 Verify | — |
| 5 | B06 | mode = bm25 / vector / hybrid; one response shape; matched chunk for vector/hybrid; sort=date only with bm25 (vector has no cut-off) | PASS | Step 7 Decisions 3, 5 | — |
| 6 | B07 | Fixed window of 100 papers per list, then page; a growing window would repeat or skip; offset 0+5 and 5+5 == size 10; offset+size > 100 → 422 | PASS | Step 7 Decision 4 + Verify | — |
| 7 | B08 | Ollama stopped: vector/hybrid 503 with "mode=bm25 still works"; bm25 200; no silent fallback; bm25 never calls the model | PASS | Step 7 Decision 6 + Verify | — |
| 8 | B09 | Dec 2 tests through HTTP with fakes; three deliberate breakages each failed exactly one test; 109 tests | PASS | Step 8 Verify | — |
| 9 | B10 | Same 16 queries and rules; scored on what /search returns; rule written before scoring (P@5 ≥ +0.05, MRR ≥ −0.03); 7 new papers judged by Claude at Rishabh's request to save time, rechecked by him; 175 judgments | PASS | Step 9 Method; judging/rechecking as Rishabh stated it | — |
| 10 | B11 | P@5: bm25 0.625, vector 0.613, hybrid 0.675; MRR 0.887 / 0.812 / 0.875; k 20 ≡ 60 | PASS | Step 9 Results | — |
| 11 | B12 | Hybrid better on RAG, multi-agent RL, GNN (+0.4), chain-of-thought (+0.4), time series; worse on fine-tuning, code generation, mixture of experts (−0.2 each); 8 unchanged | PASS | Step 9 per-query | — |
| 12 | B13 | Hybrid default; cleared the bar with no margin (54 vs 50 relevant); sort=date without mode → bm25; model down + no mode → bm25, visibly | PASS | Step 9 Decision | — |
| 13 | B14 | Explicit mode → 503; default → bm25, response says so | PASS | routers/search.py @b7e48a7 verbatim, comments moved above, … = omitted | Labelled |
| 14 | B15 | Keep one search if one is clearly better or the difference can't be measured | EXEMPT | Editorial judgment | — |
| 15 | B16 | Verdict lines restate B02–B14 | PASS | as rows above | — |

Omitted by design: the README wrap-up details (Step 10), the course reference, Stage 5.
