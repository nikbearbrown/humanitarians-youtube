# QC-VERIFY — ledger-recon-week-2

**Decide the Rules Before the Data — Sprint 2** · @HumanitariansAI · verified 2026-12-14

## Master

| Field | Value |
|---|---|
| File | `ledger-recon-week-2.mp4` (this folder) |
| resolution | **3840x2160** |
| all_beats_4k | **true**: all 9 beat clips in `media/` probe at 3840x2160 (Remotion `--scale=2`, native, no upscale) |
| markers_clean | **true**: frames sampled at 10 s, 80 s, 140 s and 172 s show no timecode and no beat labels (`_qc/master_sheet.png`) |
| gate_t | **pass** (`TYPECHECK.md`, 0 FAILs) |
| Duration | 178.33 s |
| Video | H.264, yuv420p, 24 fps |
| Audio | AAC; mean -27.2 dB, peak -2.7 dB (no clipping) |
| SHA-256 | `3a93b9f960a8c56d3e996b64db0a86e98cbb7f618ff5c07c046af565e5b41415` (matches `build-state.json`) |
| build-state | `ready` |
| Upload | **not uploaded** (per request) |

## Beats

| Beat | Composition | Resolution |
|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 |
| B01 | ClaudeComposerAsk | 3840x2160 |
| B02 | ClaudeComposerAsk | 3840x2160 |
| B03 | ClaudeCodeBeat (`schema.py`, largeText) | 3840x2160 |
| B04 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| B05 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| BVDT | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| BHTF | ClaudeComposerAsk | 3840x2160 |
| BOUT | HaiTitleOutro (@HumanitariansAI; dark polarity, seeded by slug) | 3840x2160 |

## Changes from the supplied beat sheet (all author-approved at draft review)

- B01: output line "Tiny invisible rounding errors creep in" → "Tiny, invisible rounding errors accumulate" (GATE T §8.9 flags a trailing preposition as truncation).
- B03: kept as real code; title → `schema.py`, `largeText: true` (GATE T §8.1 min-size).
- B04–B05: ClaudeCodeBeat → ClaudeVerdictArtifact with the same words (prose in a code card, GATE T §8.12).
- BVDT: `textScale: 1.30`.
- BOUT: ClaudeTitleOutro → HaiTitleOutro (title + slug). The supplied subline is not displayed.
- Lint note (advisory): "OUTRO LAW wants ClaudeTitleOutro". The @HumanitariansAI outro was explicitly requested.
