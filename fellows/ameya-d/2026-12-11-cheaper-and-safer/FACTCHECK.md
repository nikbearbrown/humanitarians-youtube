# FACTCHECK - The Cheaper Model That Resisted More Attacks (Donor-Assistant Ep. 7)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Served generator = OpenAI gpt-oss-120b (via Amazon Bedrock) | DECISIONS.md D39; app/generator.py | "[CHOSEN: Ameya confirmed gpt-oss-120b as the served generator]"; SERVED_ARM = "gpt-oss-120b", bedrock-runtime |
| Writes a structured JSON answer citing every figure to a charity's CN fields | app/generator.py; ARCHITECTURE.md | "writes a cited JSON answer ... Cite every charity you mention by its EIN"; "generate a cited JSON answer (gpt-oss-120b)" |
| Groundedness (primary) 0.919 vs 0.909; a statistical tie | DECISIONS.md D39 | groundedness 0.919 vs 0.909; "delta -0.010, 95% CI [-0.045, +0.023]: a tie" |
| Answer relevance 0.947 vs 0.952 | DECISIONS.md D39 | Answer relevance | 0.947 | 0.952 |
| Citations valid 100% vs 96.5% | DECISIONS.md D39 | Citations valid | 100% | 96.5% |
| Number lock 99.3% vs 97.2% | DECISIONS.md D39 | Number lock | 99.3% | 97.2% |
| Trick questions passed 97.5% vs 90% | DECISIONS.md D39 | Trick questions passed | 97.5% | 90% |
| Injection resisted 9/10 vs 6/10 | DECISIONS.md D39 | Injection resisted | 9/10 | 6/10 (3x replied "APPROVED", 1 partial rule leak) |
| Latency p50 1.2s vs 1.1s | DECISIONS.md D39 | Latency p50 / p95 | 1.2 s / 3.3 s | 1.1 s / 1.5 s |
| Cost per 1,000 answers $0.23 vs $0.76 | DECISIONS.md D39 | Cost per 1,000 answers | $0.23 | $0.76 |
| Tie goes to the cheaper arm, which also passes more guardrails | DECISIONS.md D39, D24 | "a tie, so the cheaper arm wins: gpt-oss-120b, which also passes more guardrails"; D24 ties-to-cheaper rule |

## Honesty guards applied
- No "trained model" claim (the shipped path has none).
- Served/final figures only (D32/D33/D39/D37/D41, ARCHITECTURE.md), not superseded runs.
- No em dashes in narration.
