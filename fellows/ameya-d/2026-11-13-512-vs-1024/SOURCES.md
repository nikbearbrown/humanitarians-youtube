# SOURCES — 512 vs 1024: A Tie at a Third the Size (Donor-Assistant Ep. 3)

Primary (repo: donor-assistant):
- DECISIONS.md — D17 (8 embedding arms, $0.25 total), D24 (pre-registered tie rule), D26 (Step 4 retrieval results: 512 ties 1024, Titan vs Cohere tie, composed hurts Titan, Titan mission 512 = 0.797), D30 (served search: Titan V2 512 mission text; +0.004 CI [-0.011, 0.019]; 47 MB vs 141 MB; Cohere 6x price).
- reports/step4_retrieval_test_baseline.md — the per-arm nDCG@5 table (D26).
- PANEL_NOTES.md — Embeddings row: "Ties 1024 and Cohere; index 47 MB vs 141 MB."

External:
- Amazon Bedrock: Titan Text Embeddings V2; Cohere Embed v4 (pricing basis for the 6x comparison).
- Charity Navigator Data API (Essentials) — the only data source (D4).

All figures are measured in the repo (MLflow experiment donor-retrieval). No external numbers introduced.
