# FACTCHECK - +0.046 Quality for +2 Seconds (Donor-Assistant Ep. 6)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Optional second stage: Cohere Rerank 3.5 over top 20 -> top 10/5 | DECISIONS.md D33, D31 | "served search top 20 -> Cohere Rerank 3.5 ... -> top 10 (nDCG@5, P@5, recall@5 use the first 5)" |
| Shipped behind flag RERANK_ENABLED, default OFF | app/settings.py; DECISIONS.md D41 | RERANK_ENABLED = os.environ.get("RERANK_ENABLED", "0") == "1"  # D33 update: off; switchable without a redeploy |
| +0.046 nDCG@5 (0.721 -> 0.767), 95% CI [+0.009, +0.087] | DECISIONS.md D33 | "nDCG@5 0.721 -> 0.767, delta +0.046, 95% CI [+0.009, +0.087]: B wins under D24" |
| Measured on the complete served search, 104 questions | DECISIONS.md D33 | "re-run on the complete served search ... input = D32 top 20 ... 104 questions, golden v1.4" |
| Latency p50 2,009 ms, p95 4,654 ms | DECISIONS.md D33 | "Added latency p50 2,009 ms, p95 4,654 ms" |
| $0.002 per query ($2 per 1,000) | DECISIONS.md D33, D31 | "Cost $0.002 per query" / "$2 per 1,000" |
| Not worth defaulting on; ships behind a flag, toggle without redeploy | DECISIONS.md D33 update; app/settings.py; ARCHITECTURE.md | "no reranker in the served path for now ... stays a measured, switchable option"; "switchable without a redeploy"; ARCHITECTURE: "Cohere Rerank 3.5, OFF by default, config flag" |
| Revisit once the generator's own latency is known | DECISIONS.md D33 update | "it adds about 2 s per query (p95 4.7 s) before the generator starts. Revisit once the generator's own latency is known" |

## Honesty guards applied
- No "trained model" claim (the shipped path has none).
- Served/final figures only (D32/D33/D39/D37/D41, ARCHITECTURE.md), not superseded runs.
- No em dashes in narration.
