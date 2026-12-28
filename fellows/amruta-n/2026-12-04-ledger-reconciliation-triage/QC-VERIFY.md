# QC-VERIFY — ledger-recon-week-4

**Reject Bad Data at the Door — Sprint 4** · @HumanitariansAI · verified 2026-12-15

## Master

| Field | Value |
|---|---|
| File | `ledger-recon-week-4.mp4` (this folder) |
| resolution | **3840x2160** |
| all_beats_4k | **true**: all 9 beat clips in `media/` probe at 3840x2160 (Remotion `--scale=2`, native, no upscale) |
| markers_clean | **true**: frames sampled at 10 s, 50 s, 72 s and 170 s show no timecode and no beat labels (`_qc/master_sheet.png`) |
| gate_t | **pass** (`TYPECHECK.md`, 0 FAILs) |
| gate_v (final) | **clean**: 18 frames, 0 BLOCKER, 0 MAJOR (`_qc/REPORT.md`) |
| Duration | 173.71 s |
| Video | H.264, 24 fps |
| Audio | AAC; mean -27.2 dB, peak -2.9 dB (no clipping) |
| SHA-256 | `8ec9666d0261361ba1ae556ad521e3bcbc250e63a66eccf25fea9519ac9d1713` (matches `build-state.json`) |
| build-state | `ready` |
| Upload | **not uploaded** (per request) |

## Beats

| Beat | Composition | Resolution |
|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 |
| B01 | ClaudeComposerAsk | 3840x2160 |
| B02 | ClaudeComposerAsk | 3840x2160 |
| B03 | ClaudeCodeBeat (`checks.py`, largeText) | 3840x2160 |
| B04 | ClaudeVerdictArtifact (textScale 1.70) | 3840x2160 |
| B05 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| BVDT | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| BHTF | ClaudeComposerAsk | 3840x2160 |
| BOUT | HaiTitleOutro (@HumanitariansAI; dark polarity, seeded by slug) | 3840x2160 |

## Changes from the supplied beat sheet

- B02: output line "1. Provenance: record where each file came from" → "1. Provenance: record each file's source" (GATE T §8.9 reads a trailing preposition as truncation).
- B03: kept as real code; title → `checks.py`, `largeText: true`. Code corrected after running it on pandera 0.36.0: `Check.not_null()` (does not exist) → `nullable=False`; `Check.str_length(min=1)` (errors) → `min_value=1`; bare `Decimal` (read as Decimal(28, 0), rejects 10.00) → `pa.Decimal(28, 2)`. The corrected schema accepts a valid row and rejects an empty account, a null amount, a float amount and a missing date column.
- B04–B05: ClaudeCodeBeat → ClaudeVerdictArtifact with the same words (prose in a code card, GATE T §8.12).
- B04: `textScale` 1.70, not 1.30. The first `./art final` was refused by the final frame check: at 1.30 the card filled 42% of the safe area (min 55%); 1.60 reached 53%; 1.70 passes. Same words, larger type.
- BVDT: `textScale: 1.30`.
- BOUT: ClaudeTitleOutro → HaiTitleOutro (title + slug). The supplied subline is not displayed.
- Draft-only Gate V: 18 `edge-bleed` flags, all at the top-right review timecode box; absent from this master.
- Lint note (advisory): "OUTRO LAW wants ClaudeTitleOutro". The @HumanitariansAI outro was explicitly requested.
