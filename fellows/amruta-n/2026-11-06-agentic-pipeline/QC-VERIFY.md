# QC-VERIFY — agentic-pipeline-week-8

Final master verification, 2026-11-23. Clean cut produced by `./art final` with all gates on.

```
resolution:   3840x2160
all_beats_4k: true
status:       ready (build-state.json)
gate_t:       pass
gate_v:       pass (18 frames, 0 BLOCKER, 0 MAJOR)
uploaded:     no
```

## Master

| Field | Value |
|---|---|
| File | `agentic-pipeline-week-8.mp4` (copied here from `brutalist.art-main (3)/brutalist.art-main/renders/`) |
| SHA-256 | `150099c97db19b55c1a03af64c336024ffc4ab963b850de86aabdcac58d22475` (matches `agentic-pipeline-week-8.verified.json`; copy re-hashed and identical) |
| Video | h264, 3840x2160, 24 fps, yuv420p |
| Audio | AAC, 48 kHz, stereo — Kokoro `am_onyx` narration |
| Duration | 180.63 s |
| Review label / timecode | none (spot-checked frames at 1:50 and 2:55) |
| Outro | `HaiTitleOutro` — @HumanitariansAI |

## Per-beat resolution (`media/*.mp4`)

| Beat | Pattern | Audio (s) | Resolution | 4K |
|---|---|---|---|---|
| B00 | ClaudeComposerAsk | 19.97 | 3840x2160 | yes |
| B01 | ClaudeComposerAsk | 19.88 | 3840x2160 | yes |
| B02 | ClaudeComposerAsk | 22.17 | 3840x2160 | yes |
| B03 | ClaudeCodeBeat (`largeText`) | 26.19 | 3840x2160 | yes |
| B04 | ClaudeCodeBeat (`largeText`) | 22.21 | 3840x2160 | yes |
| B05 | ClaudeCodeBeat (`largeText`) | 21.97 | 3840x2160 | yes |
| BVDT | ClaudeVerdictArtifact | 19.14 | 3840x2160 | yes |
| BHTF | ClaudeComposerAsk | 18.30 | 3840x2160 | yes |
| BOUT | HaiTitleOutro | 10.54 | 3840x2160 | yes |

## Gates

| Gate | Result |
|---|---|
| F — paperwork | pass (FACTCHECK.md, SHOTLIST.md, PROMPTS.md) |
| L — beat-mix lint | clean |
| T — type lock | pass (see `TYPECHECK.md`) |
| V — frame QC on the final candidate (edge-bleed, canvas fill, contrast) | pass — 0 BLOCKER, 0 MAJOR; see `_qc/REPORT.md` |

## Changes made to reach a clean final

The 2026-11-17 draft had failed GATE V with 18 BLOCKERs. All 18 were the review cut's timecode box in the top-right corner, not real clipping, and they do not appear in the clean cut. The real defects were in B03–B05:

1. **B03** — GATE T min-size FAIL, prose-in-code, doubled title; GATE V low-contrast (0.30) on the clean candidate. Comment-only pane replaced with verbatim code from `tests/test_break_agentic.py`; title → `tests/test_break_agentic.py`; `largeText: true`.
2. **B04** — GATE T min-size FAIL. Verbatim `ATTESTATION.md` excerpt, re-wrapped to fit; title → `ATTESTATION.md`; `language: markdown`; `largeText: true`.
3. **B05** — GATE T min-size FAIL, prose-in-code, doubled title. Comment-only pane replaced with the human-gate lines of `ATTESTATION.md`; title → `ATTESTATION.md`; `language: markdown`; `largeText: true`.

Narration and audio unchanged; only these three beats were re-rendered. Source line numbers are in FACTCHECK.md. The previous sheet is kept as `beat_sheet.pre-fix.json`.

## Open items (non-blocking)

- FACTCHECK row 7: B03 narration says "nine hundred"; the test uses `score: 999`. Kept as-is.
- Motion mix: Remotion carries 9/9 beats.
- Skin lint: palette=claude with `HaiTitleOutro`. Kept as requested (@HumanitariansAI outro).
- Windows note: `./art final` was run with `PYTHONUTF8=1`; without it `type_check.py` crashes writing `≤` to TYPECHECK.md (cp1252).
- Not staged or uploaded.
