# FACTCHECK — 512 vs 1024 (Short, 9:16) — Donor-Assistant Ep. 3

Same facts as ../FACTCHECK.md; this is the 7-beat portrait cut. Every claim traces to a repo source.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| 8 embedding arms, built for $0.25 | DECISIONS.md D17 | "8 arms ... $0.25 total" |
| 512 vs 1024: tie, +0.004 nDCG@5, CI [-0.011, 0.019] | DECISIONS.md D30 | "512 tied 1024: +0.004, CI [-0.011, 0.019]" |
| Index 47 MB vs 141 MB | DECISIONS.md D30 | "HNSW index 47 MB (was 141 MB at 1024)" |
| A tie goes to the cheaper setup (pre-registered) | DECISIONS.md D24 | "a tie and the cheaper or faster arm wins. Fixed before any results" |
| Titan vs Cohere tie; Cohere ~6x the price | DECISIONS.md D26, D30 | "a tie (+0.006, CI [-0.027, 0.039])"; "6x the embedding price" |
| Composed text hurt Titan; mission text only ships | DECISIONS.md D26 | "name + tags HURTS Titan (-0.09, CI [-0.128, -0.054])" |
| Served: Titan V2, 512 dims, nDCG@5 0.797 | DECISIONS.md D30, D26 | "Titan V2 512 dims, mission text"; "Titan mission 512 0.797" |

Honesty guards: no "trained model" claim (Titan is a served model); served/final figures only; no em dashes in narration.
