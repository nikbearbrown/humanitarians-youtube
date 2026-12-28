# FACTCHECK — It Flipped (Short, 9:16) — Donor-Assistant Ep. 4

Same facts as ../FACTCHECK.md; this is the 7-beat portrait cut. Every claim traces to a repo source.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Rewrite strips words already handled as filters | DECISIONS.md D27 | "strip words already applied as structured filters ... before retrieval" |
| First measurement said it hurt | DECISIONS.md D27 | "first run showed the rewrite LOSING" |
| 28.7% of top 5 unjudged, scored as wrong | DECISIONS.md D27 | "28.7% of its top 5 was unlabeled (pooling bias ... counted as 0)" |
| Extend the key, same judge, re-score -> flip | DECISIONS.md D27 | "judged the rewritten runs' top 10 with the same judge and rubric, re-scored" |
| +0.029 Titan, +0.065 Cohere; up to +0.10 filtered | DECISIONS.md D27 | "+0.029 (Titan mission ...), +0.065 (Cohere mission ...)"; "filtered ... up to +0.10" |
| Nova Micro parser, 95% exact, nearly free, retrieval tie | DECISIONS.md D34 | "exact match 95.2% ... $0.000037 per query (deployed v2) ... delta -0.002 ... a tie" |

Honesty guards: no "trained model" claim (Nova Micro is a served LLM; the rewrite is deterministic code); served/final figures only; no em dashes in narration. Cost/latency use the D34 parser v1 served figures.
