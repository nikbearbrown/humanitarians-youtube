# FACTCHECK - Why I Didn't Use the Vector Index (Donor-Assistant Ep. 5)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Served retriever = exact cosine, filter first in SQL (Titan 512, mission, rewrite v1) | DECISIONS.md D32; ARCHITECTURE.md | "Postgres filters by state and stars in the WHERE clause, then ranks every matching charity by exact cosine distance ... Titan 512, mission text and query rewrite v1 stay" |
| Served nDCG@5 = 0.721; p50 54 ms, p95 111 ms | DECISIONS.md D32 | "nDCG@5 0.721 ... retrieval p50 54 ms, p95 111 ms" |
| HNSW returned <20 results on 33 of 104 queries (some 0) | DECISIONS.md D32, D30 | "33 of 104 queries return fewer than 20 results (some 0): pgvector scans the HNSW index first and filters after" |
| Exact filter-first has 0 short queries | DECISIONS.md D32 | "0 short queries (was 33)" |
| HNSW vs exact: tie on nDCG@5 | DECISIONS.md D26 | "HNSW vs exact: tie on nDCG@5 (+0.001)" |
| HNSW kept as the scaling path for CN's ~2.4M orgs | DECISIONS.md D32 | "HNSW stays the scaling path for CN's 2.4M orgs" |
| Postgres full-text returns <5 results on 100 of 104 questions (AND matching) | DECISIONS.md D26; D18 | "Postgres full-text returns fewer than 5 results on 100 of 104 questions (AND matching)" |
| BM25 beats Postgres full-text by 0.49 nDCG@5 | DECISIONS.md D26 | "BM25 beats it by 0.49" |
| Determinism bug: prepared statements gave a generic plan blind to filter values; fixed with prepare_threshold=None | DECISIONS.md D30 | "prepared statements gave Postgres a generic plan that cannot see the filter values. Fixed: prepare_threshold=None; 3 runs now identical" |

## Honesty guards applied
- No "trained model" claim (the shipped path has none).
- Served/final figures only (D32/D33/D39/D37/D41, ARCHITECTURE.md), not superseded runs.
- No em dashes in narration.
