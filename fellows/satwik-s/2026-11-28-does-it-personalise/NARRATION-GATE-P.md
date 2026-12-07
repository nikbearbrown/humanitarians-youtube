# NARRATION — GATE P — Week 17: Making It Reproducible

Voice: Kokoro `af_bella` ("Bella"). Register: pragmatist / skeptical-explainer. Numbers spelled out for TTS; digits/hashes in the on-screen props. Greeting "Hello, fellows"; sign-off "This is Satwik for Humanitarians AI."

- **B00 (hook/ASK):** a methods paper has to replicate — see what produced it, rerun it, swap the model without editing code.
- **B01 (three requirements):** self-describing (manifest) / deterministic (same output) / swap-by-config.
- **B02 (the manifest):** run_manifest.json — embedder, input SHA-256, config, versions, commit 988d4c3; content-based.
- **B03 (why content hashes):** a path can point at changed data; a hash cannot — "same inputs" becomes verifiable.
- **B04 (determinism):** two runs byte-identical across md/json/csv/exclusions; input hashes match.
- **B05 (drift risk):** models update → every embedding silently changes → embedder behind one interface.
- **B06 (the swap):** config-only, sentence_transformer → hashing; 93→93 selected; Jaccard 0.722; manifest records which.
- **B07 (closes the loop):** the manifest records which model produced which run — a changed result is explained.
- **B08 (honest boundary):** determinism is the result; biomedical model not run (offline); name+version not revision hash; no learning claim.
- **B09 (outro):** reproducible = self-describing, deterministic, swap-by-config; rerun your own result and hash it.

GATE P: PASS (see PEDAGOGY.md). Cleared for audio.
