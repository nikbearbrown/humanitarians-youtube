# FACTCHECK — research-assistant-part-11-short

Status: checked 2026-11-27 by Claude; every claim restates a row of the parent `../FACTCHECK.md`; signed off by Rishabh.

| Beat | Claim | Verdict | Parent row |
|---|---|---|---|
| S00 | Papers found by meaning; words aren't tokens | PASS | 1, 12 |
| S01 | Paper → chunks → local embeddings → vector index | PASS | 2 |
| S02 | Smaller model ~3× faster, fit every chunk, higher P@5 (0.64 vs 0.54; 219 s vs 751 s) | PASS | 5 |
| S03 | Vectors: RAG 0.6 → 0.8; BM25 wins exact phrases; they fail differently | PASS | 6 |
| S04 | A table rule = 1 word, hundreds of tokens; the chunk overflowed | PASS | 12 |
| S05 | Table rules dropped before counting; a rejected paper is reported, not a failed run | PASS | 13, 14 |
| S06 | One day of papers: 2.6 h parsing vs 25 min embedding | PASS | 11 |
| S07 | Outro pointer to the full version | EXEMPT | — |
