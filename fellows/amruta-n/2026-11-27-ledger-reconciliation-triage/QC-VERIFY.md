# QC-VERIFY — ledger-recon-week-3

**Freeze the Answer Key First — Sprint 3** · @HumanitariansAI · verified 2026-12-15

## Master

| Field | Value |
|---|---|
| File | `ledger-recon-week-3.mp4` (this folder) |
| resolution | **3840x2160** |
| all_beats_4k | **true**: all 9 beat clips in `media/` probe at 3840x2160 (Remotion `--scale=2`, native, no upscale) |
| markers_clean | **true**: frames sampled at 10 s, 75 s, 125 s and 158 s show no timecode and no beat labels (`_qc/final_*.png`) |
| gate_t | **pass** (`TYPECHECK.md`, 0 FAILs) |
| Duration | 162.63 s |
| Video | H.264, 24 fps |
| Audio | AAC; mean -27.3 dB, peak -2.8 dB (no clipping) |
| SHA-256 | `9d43f0229af49256348e9d589830d1a0752d8947c905106e6995468ac25a8d7a` (matches `build-state.json` / `.verified.json`) |
| build-state | `ready` |
| Upload | **not uploaded** (per request) |

## Beats

| Beat | Composition | Resolution |
|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 |
| B01 | ClaudeComposerAsk | 3840x2160 |
| B02 | ClaudeComposerAsk | 3840x2160 |
| B03 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| B04 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| B05 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| BVDT | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| BHTF | ClaudeComposerAsk | 3840x2160 |
| BOUT | HaiTitleOutro (@HumanitariansAI) | 3840x2160 |

## Changes from the supplied beat sheet (author-approved at draft review)

- B03–B05: ClaudeCodeBeat → ClaudeVerdictArtifact with the same words (prose in a code card fails GATE T §8.12; same fix as week 1).
- B04: placeholder hash `a1b2c3...` removed from the card (not a real value).
- BVDT: `textScale: 1.30`.
- BOUT: ClaudeTitleOutro → HaiTitleOutro (title + slug). The supplied subline is not displayed.
- Draft-only Gate V: 18 `edge-bleed` flags, all at the top-right review timecode box; absent from this master.
- Lint note (advisory): "OUTRO LAW wants ClaudeTitleOutro". The @HumanitariansAI outro was explicitly requested.
