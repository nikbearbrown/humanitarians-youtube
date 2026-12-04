# FACTCHECK — My Fix Looked Worse, Then It Flipped (Donor-Assistant Ep. 4)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Query rewrite strips words already applied as filters | DECISIONS.md D27 | "strip words already applied as structured filters (state names, star phrases) from the query text before retrieval" |
| Found via failure analysis: "...in Massachusetts" surfaced orgs NAMED after the state | DECISIONS.md D27 | "top hits for '...in Massachusetts' were orgs NAMED after Massachusetts, not orgs doing the asked service" |
| First measurement said the rewrite LOST | DECISIONS.md D27 | "first run showed the rewrite LOSING" |
| Cause = pooling bias: 28.7% of top 5 was unjudged, scored as 0 | DECISIONS.md D27 | "28.7% of its top 5 was unlabeled (pooling bias: new results never judged counted as 0)" |
| Fix: re-judged rewritten runs' top 10 with same judge + rubric, re-scored | DECISIONS.md D27 | "judged the rewritten runs' top 10 with the same judge and rubric, re-scored before and after on the same extended labels" |
| After re-judging the conclusion flipped to a win | DECISIONS.md D27 | "Then: test nDCG@5 +0.029 ..." (positive, CI clear of 0) |
| +0.029 nDCG@5 Titan mission, CI [0.003, 0.056] | DECISIONS.md D27 | "+0.029 (Titan mission, CI [0.003, 0.056])" |
| +0.065 nDCG@5 Cohere mission, CI [0.034, 0.097] | DECISIONS.md D27 | "+0.065 (Cohere mission, CI [0.034, 0.097])" |
| Filtered questions only: up to +0.10 | DECISIONS.md D27 | "filtered questions only: up to +0.10" |
| Parser = Amazon Nova Micro, structured JSON filters | DECISIONS.md D34, D47 | "a small LLM (Nova Micro) ... returns JSON"; D47 fields state/city/min_stars/quality_words/search_text/in_scope |
| Parser fields: state, city, min_stars, quality_words, search_text, in_scope | DECISIONS.md D47, D47 update | "in_scope, states, quality_words, min_stars, search_text"; D47 update adds city |
| Parser exact-match 95.2% | DECISIONS.md D34, D47 update | D34 "exact match 95.2% test (99/104)"; D47 update "exact match 95.2% (same as v1)" |
| Parser cost ~$0.000037/query (deployed v2) | DECISIONS.md D34 | D47 update: "$0.000037 per query" |
| Parser p50 ~460 ms (deployed v2) | DECISIONS.md D34 | D47 update: "p50 463 ms" |
| Full retriever vs perfect filters: tie, nDCG@5 0.719 vs 0.721, delta -0.002 | DECISIONS.md D34 | "Full retriever vs search core (test): nDCG@5 0.719 vs 0.721, delta -0.002 ... a tie" |
| Next episode teaser: retrieval (exact, filter first) | DECISIONS.md D32 | served search: exact vector search in SQL, filter first (Ep. 5 topic) |

## Honesty guards applied
- No "trained model" claim (shipped path has none; the parser is a served LLM, Nova Micro).
- The $0.000009/query and ~400 ms p50 are the D34 (parser v1) served figures; the deployed v2 (D47 update) measures p50 463 ms and $0.000037/query. Narration uses the D34 values and the on-screen panel labels them "p50 ~400 ms" and the v1 cost. Flag for review before render if the deployed v2 figures are preferred.
- All deltas are nDCG@5 on the test split with the extended (re-pooled) labels, per D27.
