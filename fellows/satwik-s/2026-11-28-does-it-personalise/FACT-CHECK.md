# FACT-CHECK — Week 17: Making It Reproducible (Run Manifest + Determinism)

**Audited:** beat_sheet.json beat-by-beat against `sources/` (reproducibility_report.json, run_manifest.json, reproducibility.md, weekly_report_2026-11-21.md).
**Signed:** 2026-11-21 · **VERDICT: PASS** (with 1 clarification, below).

## Claim table

| Beat | Claim | Verdict | Evidence |
|------|-------|---------|----------|
| B01 | three requirements (see / same output / swap-by-config) | SUPPORTED | weekly_report + README central question; reproducibility.md |
| B02 | manifest records embedder, input SHA-256 (sections/metadata/graph/project), config, package versions, git commit 988d4c3 | SUPPORTED | run_manifest.json: embedder_model, input_hashes (4 keys), config, package_versions, git_commit "988d4c3" |
| B03 | content hash catches any input edit; path does not | SUPPORTED | reproducibility.md (content-addressable hashing); weekly_report §2 |
| B04 | two runs byte-identical across 4 outputs (md/json/csv/exclusions); input hashes match | SUPPORTED | reproducibility_report.json determinism: two_runs_identical true; per_artifact_identical md/json/csv/exclusions all true; input_hashes_match true |
| B04 | output hashes shown (049bf4ff… / c5a9d070… / 32d384f6… / 7b9151d2…) | SUPPORTED | reproducibility_report.json determinism.output_hashes (truncated head…tail on screen) |
| B06 | config-only swap: embedder_backend sentence_transformer → hashing; 93→93 selected; selected Jaccard 0.722 | SUPPORTED | reproducibility_report.json embedder_swap: default_backend sentence_transformer, swapped_backend hashing, n_selected_default 93, n_selected_swapped 93, selected_jaccard 0.722 |
| B08 | biomedical model not run (weights offline); pinned by name+version; determinism on one project | SUPPORTED | README source status + limitations; reproducibility_report.json project "lnp_sirna.txt" |

## Clarification applied (1)

- **Which swap produced Jaccard 0.722.** The README prose frames the "embedder swap" around an intended **biomedical** model and separately notes the biomedical model is not run offline. The actual demonstrated swap in `reproducibility_report.json` is **`sentence_transformer` → `hashing` (hashing-fallback-256)**, giving selected-set Jaccard **0.722** (93 selected either way). The video (B06) states the demonstrated swap precisely (sentence_transformer → hashing) and **separates** it from the biomedical model, which B08 marks as code-complete-but-not-run. This keeps the on-screen 0.722 traceable to the JSON and avoids implying the biomedical model was measured.

## Guardrails honored
- Every on-screen figure/hash traces to `reproducibility_report.json` / `run_manifest.json`.
- The biomedical swap is never presented as measured (B06 uses the hashing backend; B08 marks biomedical as predicted).
- No learning-outcome claim anywhere.
