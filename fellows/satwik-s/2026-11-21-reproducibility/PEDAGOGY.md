# PEDAGOGY (GATE P) — Week 17: Making It Reproducible

**Reel:** making-it-reproducible · **Register:** Pragmatist / skeptical-explainer · **Voice:** af_bella

## Teaching goal
A viewer should leave understanding that reproducible = three things: (1) self-describing (a per-run manifest), (2) deterministic (same inputs → byte-identical output), (3) swap-by-config (the embedder behind one interface); that content hashes make "same inputs" verifiable; that determinism is the measured result; and that the manifest records which model produced which run.

## Framework-first check
- B01 states the three requirements before any result. PASS. Numbers begin at B04 (determinism).

## Cognitive load
- One idea per beat; 10 beats; ~4:20. Numbers spelled out in narration; digits/hashes in the on-screen props.

## Honesty / falsifiability
- B08: determinism is the measured result; the config-only swap was demonstrated with the hashing backend; the biomedical model is NOT run (weights offline), so its effect is a prediction; determinism shown on one project; pinned by name+version not revision hash; no learning claim. PASS.
- Fact-check reconciles the swap wording to the data: the demonstrated swap is sentence_transformer → hashing (Jaccard 0.722), not the biomedical model (see FACT-CHECK.md).

## Accessibility
- Two-skin palette; colorblind-safe accent roles (crimson = drift, teal = determinism, slate = manifest, gold = byte-identical finding, sage = content hashing); large type; high contrast on CREAM.

## VERDICT: PASS
Signed (GATE P), 2026-11-21. Cleared for audio generation.
