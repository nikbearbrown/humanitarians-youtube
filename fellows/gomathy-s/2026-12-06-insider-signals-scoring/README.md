# From 50,000 Insider Buys to 518 Strong Signals — Gomathy S.

Handoff name (both aspects share it; see FELLOWS-SUBMISSION.md):
`landscape/InsiderSignalsScoring_GomathyS.mp4` · `vertical/InsiderSignalsScoring_GomathyS.mp4`.
Exported 2026-12-06. Text and code only here; **the masters are in the shared Google Drive** (link below).

## This week's contribution
Question: how does the Mycroft SIGNALS stage turn eligible insider buys into labelled clusters?
Prediction: not applicable (this is a method walkthrough, not a result).
What I built/tried: fund-issuer exclusion (Rule 12), clusters / scores / labels (Rule 13), gates G4 and G5.
Observed result: 50,446 eligible buys → 4,341 clusters → 518 STRONG, 3,823 WATCH; G4 28/28, G5 25/25.
Next experiment: G6 attestation, then the pre-registered Rule 14 backtest. **No return has been computed.**

## Human and AI work
My decisions, implementation and verification: Mycroft rules, code, runs and gate decisions (see the Mycroft RUN_LOG); script wording and trims approved by me.
AI tools/voices used and what they generated: Claude (Claude Code) drafted the script, beat sheet, Manim scenes and paperwork from my committed files; Kokoro `af_bella` (AI voice) speaks the narration. The on-screen disclosure "Narration: AI voice (Kokoro)" appears inside the safe area on B01 (near the start) and B11 (the closing card).
What I rejected or corrected: Removed terracotta emphasis in B04 (it fails the contrast check in earlier reels); changed B07 to 'about forty-three hundred' so a rounded number isn't heard as exact; chose six narration trims to keep the runtime near 65 seconds instead of speeding up the voice; confirmed the required opening line.
What remains unverified or failed: PM review, YouTube 4K check; see PEDAGOGY.md "Known weaknesses".

## Reproduce
Brutalist version/commit and date checked: `ad329089` with uncommitted local toolkit changes (listed in BUILD-LOG.md), 2026-12-06.
Source commit used for this export: GomathySelvamuthiah/mycroft `2c52d54` (also 9a21a37, 838dde3, 78872e5).
Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py`; `vertical/beat_sheet.json`, `vertical/scenes.py`.
Commands: `python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.08`; `./art run <reel>`; `./art run <reel>/vertical`; `python3 runtime/scripts/type_check.py <reel>`; `./art final <reel>`; `./art final <reel>/vertical --height 3840`.
Approvals and checks: FACTCHECK.md, SOURCES.md, BUILD-LOG.md (both aspects; gate results recorded there), PEDAGOGY.md (PASS, reviewed and approved by me). The QC reports (`_qc/`, `TYPECHECK.md`) are build outputs and stay out of this repository.

## Watch and review
- **Landscape:** [Drive](https://drive.google.com/drive/folders/1qwzpxPSMe3w1PWXcISjZv7U_F1PfT5AW?usp=drive_link) — 3840×2160 — 65.7 s — SHA-256 `15d3e662d749f6c01df05e93f11ff019dc513ee53f9873a755ebcf8ec49809c9` (`landscape/InsiderSignalsScoring_GomathyS.mp4`). Hashed from the local master on 2026-12-06; it matches the build record. The Drive copy was not hashed.
- **Vertical:** [Drive](https://drive.google.com/drive/folders/1qwzpxPSMe3w1PWXcISjZv7U_F1PfT5AW?usp=drive_link) — 2160×3840 — 65.7 s — SHA-256 `522be1e816a70b00a97b1f3fdacfdf2e21bb0a3ac39b299dbb44b521c2af4f18` (`vertical/InsiderSignalsScoring_GomathyS.mp4`). Hashed from the local master on 2026-12-06; it matches the build record. The Drive copy was not hashed.
- **Sources/large assets Drive link:** none; the sources are the committed Mycroft files listed in `SOURCES.md`.
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending
