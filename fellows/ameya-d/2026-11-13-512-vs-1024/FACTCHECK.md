# FACTCHECK — 512 vs 1024: A Tie at a Third the Size (Donor-Assistant Ep. 3)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Served embedder: Amazon Titan Text Embeddings V2, 512 dims, mission text only | DECISIONS.md D30 | "Served search: pgvector HNSW, Titan V2 512 dims, mission text, query rewrite v1" |
| 8 embedding arms (Titan 256/512/1024 + Cohere Embed v4 1024, x2 text recipes) | DECISIONS.md D17 | "Titan Text Embeddings V2 at 256 / 512 / 1024 ... + Cohere Embed v4 at 1024, each with two texts ... (Titan 1024 gives 512 and 256 as prefixes, so 8 arms)" |
| Total embedding build cost all arms = $0.25 | DECISIONS.md D17 | "Cost: ... = $0.25 total" |
| 512 vs 1024: tie, +0.004 nDCG@5, 95% CI [-0.011, 0.019] | DECISIONS.md D30 | "512 tied 1024: +0.004, CI [-0.011, 0.019]" |
| 512 dims also tie in Step 4 (CI includes 0) | DECISIONS.md D26 | "512 and 256 tie 1024 (CI includes 0), so 512 halves storage at no measured cost" |
| Index size 47 MB at 512 vs 141 MB at 1024 | DECISIONS.md D30 | "HNSW index 47 MB (was 141 MB at 1024)" |
| Titan mission 512 nDCG@5 = 0.797 (test) | DECISIONS.md D26 | "Titan mission 512 0.797" |
| Titan 1024 baseline nDCG@5 = 0.793 | DECISIONS.md D26 | "Titan mission 1024 0.793 (baseline)" |
| Titan vs Cohere on mission text: tie, +0.006, CI [-0.027, 0.039] | DECISIONS.md D26 | "Cohere vs Titan on mission text is a tie (+0.006, CI [-0.027, 0.039])" |
| Cohere ~6x the embedding price | DECISIONS.md D30 | "Cohere mission (tie, 6x the embedding price)" |
| Composed text (name + tags) HURTS Titan: -0.09, CI [-0.128, -0.054] | DECISIONS.md D26 | "name + tags HURTS Titan (-0.09, CI [-0.128, -0.054]) but ties for Cohere" |
| Composed helps name lookups only (Hit@1 0.82 vs 0.34) | DECISIONS.md D26 | "Name lookups need it: Hit@1 0.82 (composed) vs 0.34 (mission only)" |
| Decision rule: ties go to the cheaper/smaller setup, pre-registered | DECISIONS.md D24 | "If the CI includes 0, it is a tie and the cheaper or faster arm wins. Fixed before any results are seen (pre-registration)." |
| Next episode teaser: query parsing + rewrite (first flipped) | DECISIONS.md D27 | pooling-bias flip (Ep. 4 topic) |

## Honesty guards applied
- No "trained model" claim (shipped path has none).
- Served/final figures only (D26 test split, D30 served config). Reported scores are nDCG@5 on the test split.
- The B02 panel shows 512 = 0.797 and 1024 = 0.793 (D26); the +0.004 tie figure is D30's reported difference with its CI.
