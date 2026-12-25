# FACTCHECK — research-assistant-part-11

Status: checked 2026-11-27 by Claude against the Stage 4 doc (`Stage 4 - Hybrid Search.md`: Where Stage 4 Starts, Proposed Decisions, Part 4A Steps 1–5) and the code at commits 233b7b2..c0e8dda (Nov 23–27); signed off by Rishabh.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00 | Keyword search can't tell RAG = retrieval augmented generation; chunks + embeddings to find papers by meaning | PASS | "Where Stage 4 Starts" (known BM25 failures: acronyms, concepts) | — |
| 2 | B02 | Abstract + parsed-section chunks; local embeddings; vector index; baseline P@5 0.62 / MRR 0.89; brainstormed with Claude, written by Rishabh | PASS | Goal; Decisions 1–3; Claude's role as Rishabh stated it (2026-11-27) | — |
| 3 | B03 | One parsed paper: 56 sections incl. author-list title, duplicate abstract, ~40 appendix sections after References; rules: drop duplicates, stop at References, merge <80, split >500 into 400/50; 19 chunks | PASS | Step 1 "Checked first", "Rules", "Verify" | — |
| 4 | B04 | The loop stops at a References heading; title block and abstract skipped | PASS | chunking.py @233b7b2 `_body`, verbatim, one comment wrapped | Labelled |
| 5 | B05 | Two local models on all 803 abstracts: mxbai 751 s, 512-token context (6 of 19 chunks too long), P@5 0.54; nomic 219 s (3.4×), 2,048 tokens, P@5 0.64 | PASS | Step 2 measurement tables | — |
| 6 | B06 | Vectors: RAG 0.6 → 0.8; code benchmark 0.2 → 0.0; they fail differently; 53 new papers judged by Claude at Rishabh's request to save time, rechecked by him; 168 judgments | PASS | Step 2 per-query results and judgments; judging/rechecking as Rishabh stated it | — |
| 7 | B07 | truncate=False → oversized text is an error; vector count and dimension checked on every reply; a 5,000-word input rejected | PASS | Step 2 client Decisions + Verify; embeddings.py @5ca0610, verbatim, one line wrapped, … = omitted | Labelled |
| 8 | B08 | One document per chunk with paper fields copied; filters inside vector search; HNSW on lucene, cosine; model name in `_meta`; nmslib deprecated | PASS | Step 3 Decisions | — |
| 9 | B09 | One queue for both indices; rejected batch retried per paper; unreachable model stops at once (not 50 timeouts); write new chunks then delete leftovers; batches of 50, no session open while embedding | PASS | Step 4 Decisions 1–4 | — |
| 10 | B10 | First fill: 803 papers, 821 chunks, 3 min 48 s; "GNN" → graph neural networks; a section chunk in the top 5 for a RAG query | PASS | Step 4 Verify | — |
| 11 | B11 | Nov 27 decision point: 40 PDFs, ~37 s each, 37 parsed; ~20 section chunks per paper; 3.7 chunks/s; one day ≈ 25 min embedding vs 2.6 h parsing | PASS | Step 5 "The run" and "Numbers" | — |
| 12 | B12 | Markdown table rule = 1 word, hundreds of tokens; chunk overflowed; the paper sat alone in the queue; "none indexed → raise" turned runs red; rebuild blocked; >9 chars/word vs ~6 for prose | PASS | Step 5 "Broke" | — |
| 13 | B13 | Table-rule tokens dropped before counting; cell values stay; worst chunk after the fix 8.5 chars/word, none rejected | PASS | Step 5 Fix 1; chunking.py @c0e8dda, verbatim, lines wrapped, … = omitted | Labelled |
| 14 | B14 | Failed (OpenSearch refused, counts against the run) vs rejected (model refused, reported, left queued); rebuild leaves rejected papers out; rebuild after fixes 803 papers, 1,579 chunks, 0 rejected | PASS | Step 5 Fix 2 + "Rebuild after the fixes"; indexing.py @c0e8dda `WriteResult`, comments moved above fields | Labelled |
| 15 | B15 | No Alembic: vectors in `_source` can be copied without re-embedding; full re-embed ~80 min worst case; revisit past ~2 h (~1,200 parsed papers); no extra week | PASS | Step 5 "Decision: no Alembic, no 4C" | — |
| 16 | B16 | Short documents → embed whole; chunk only what's longer than the model reads | EXEMPT | Editorial judgment; every paper keeps a whole abstract chunk (Decision 3) | — |
| 17 | B17 | Verdict lines restate B03–B15 | PASS | as rows above | — |

Omitted by design: the Step 5 rebuild duration, Stage 4B, the course reference.
