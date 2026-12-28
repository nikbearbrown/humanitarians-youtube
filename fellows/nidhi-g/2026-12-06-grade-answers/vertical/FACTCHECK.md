# FACTCHECK — grade-answers
| Beat | Claim | Source | Status |
|---|---|---|---|
| B02 | Exact match: lowercase, drop punctuation and articles, compare | RESEARCH_PLAN §5.2 / §7.1 (HippoRAG 2 normalization) | ✅ |
| B03 | F1 = 2PR/(P+R); "University of Lyon, France" vs gold "University of Lyon": P 3/4, R 3/3, F1 0.857 → 0.86; "University of Paris": P 2/3, R 2/3, F1 0.667 → 0.67 | §7.1 example names; arithmetic checked; normalization drops only a/an/the, so "of" is shared | ✅ constructed example |
| B04 | Exact match → correct, no model call; else judge model sees only question, accepted answers, prediction; never the system name; returns correct/incorrect | RESEARCH_PLAN §7.1; src/arepl/eval/judge.py | ✅ |
| B05 | 116 decisions hand-labeled, system hidden; agreement 109/116 = 94%; bar 95%, missed by one decision | RESEARCH_PLAN §14 hand-label check; §16.2 item 6 | ✅ |
| B06 | Wrongly accepted: agent 3/35, retrieval 2/28, memory 2/29; kept; EM and F1 reported alongside | RESEARCH_PLAN §14 | ✅ |
| B07 | Numeric rule: parse; ×100 percent/fraction; round to gold decimals or within 1% relative | RESEARCH_PLAN §5.1 | ✅ (0.12 ↔ 12% is the plan's own example; 24.6912 and 693/688 are constructed) |
| B08 | Each fact needs a word-for-word quote found in a cited passage; "correct and supported" | RESEARCH_PLAN §14 support check; §16.1 | ✅ (kitchen example illustrative, as in Inside My Agent) |
