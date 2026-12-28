# FACTCHECK — research-assistant-part-10-short

Status: checked 2026-11-20 by Claude; every claim restates a row of the parent `../FACTCHECK.md`; signed off by Rishabh.

| Beat | Claim | Verdict | Parent row |
|---|---|---|---|
| S00 | My search worked; the question was whether its settings were right, answered with a number | PASS | 1 |
| S01 | Search code pure at both ends: build and parse, both tested without OpenSearch | PASS | 3 |
| S02 | 16 queries with written needs; 5 variants, one change each; pooled top 5, 115 papers | PASS | 10 |
| S03 | Judgments were Claude's, at my request, blind to the variant; Claude also designed the variants; the file says who judged; 61 of 115 relevant; rechecked by Rishabh | PASS | 11 |
| S04 | Baseline P@5 0.62; equal boosts +0.03; noise on 16 queries; baseline kept; all five variants' scores | PASS | 12 |
| S05 | Fuzzy helped no query; RAG 0.6 → 0.4; rejected | PASS | 13 |
| S06 | Limits: acronyms (RAG 0.6, spelled out 0.8) and concepts (multi-agent RL 0.2 in every variant); stage 4's job | PASS | 14 |
| S07 | Outro pointer to the full version | EXEMPT | — |
