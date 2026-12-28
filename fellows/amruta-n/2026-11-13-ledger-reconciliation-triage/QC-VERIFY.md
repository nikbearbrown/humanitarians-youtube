# QC-VERIFY — ledger-recon-week-1

**Measure Before You Build — Sprint 1** · @HumanitariansAI · verified 2026-12-13

## Master

| Field | Value |
|---|---|
| File | `ledger-recon-week-1.mp4` (this folder) |
| resolution | **3840x2160** |
| all_beats_4k | **true**: all 9 beat clips in `media/` probe at 3840x2160 (Remotion `--scale=2`, native, no upscale) |
| markers_clean | **true**: frames sampled at 10 s, 70 s, 130 s and 160 s show no timecode and no beat labels (`_qc/master_sheet.png`) |
| gate_t | **pass** (`TYPECHECK.md`); one advisory: B05 narration closely recites the card (0.84) |
| Duration | 165.54 s |
| Video | H.264, yuv420p, 24 fps |
| Audio | AAC; mean -27.2 dB, peak -2.8 dB (no clipping) |
| SHA-256 | `270aa7c7620f31b7c0fde002835272e46d90c87c3666b2ebb4911edc50649c5a` (matches `ledger-recon-week-1.verified.json`) |
| build-state | `ready` |
| Upload | **not uploaded** (per request) |

## Beats

| Beat | Composition | Resolution | Clip s |
|---|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 | 19.7 |
| B01 | ClaudeComposerAsk | 3840x2160 | 18.8 |
| B02 | ClaudeComposerAsk | 3840x2160 | 20.2 |
| B03 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 | 20.2 |
| B04 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 | 19.8 |
| B05 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 | 21.8 |
| BVDT | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 | 19.2 |
| BHTF | ClaudeComposerAsk | 3840x2160 | 16.3 |
| BOUT | HaiTitleOutro (@HumanitariansAI) | 3840x2160 | 9.5 |

## Changes from the supplied beat sheet

- B03–B05: ClaudeCodeBeat → ClaudeVerdictArtifact with the same words. GATE T failed them as prose in a code card with sub-floor type. Author-approved.
- BVDT: `textScale: 1.30`.
- BOUT: ClaudeTitleOutro → HaiTitleOutro (title + slug). The supplied subline is not displayed (title-restate outro shows no subline).
- Lint note (advisory): "OUTRO LAW wants ClaudeTitleOutro". The @HumanitariansAI outro was explicitly requested.
