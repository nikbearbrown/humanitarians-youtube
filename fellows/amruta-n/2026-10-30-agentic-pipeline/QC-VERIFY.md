# QC-VERIFY — agentic-pipeline-week-7

Final master verification, 2026-11-05. Draft approved by the author before `./art final`.

```
resolution:   3840x2160
all_beats_4k: true
status:       ready (build-state.json)
gate_v:       pass (18 frames, 0 BLOCKER, 0 MAJOR)
uploaded:     no
```

## Master

| Field | Value |
|---|---|
| File | `agentic-pipeline-week-7.mp4` (copied here from `brutalist.art-main1/brutalist.art-main/renders/`) |
| SHA-256 | `88ea0aa8b805ca59529dd02c73f8c5dd07edfedbd6a67755e77762f3e23c642a` (matches `agentic-pipeline-week-7.verified.json`; copy re-hashed and identical) |
| Video | h264, 3840x2160, 24 fps, yuv420p |
| Audio | AAC, 48 kHz, stereo — Kokoro `am_onyx` narration |
| Duration | 172.25 s |
| Review label / timecode | none (spot-checked frames at 1:50 and 2:48) |
| Outro | `HaiTitleOutro` — @HumanitariansAI |

## Per-beat resolution (`media/*.mp4`)

| Beat | Pattern | Audio (s) | Resolution | 4K |
|---|---|---|---|---|
| B00 | ClaudeComposerAsk | 19.16 | 3840x2160 | yes |
| B01 | ClaudeComposerAsk | 19.24 | 3840x2160 | yes |
| B02 | ClaudeComposerAsk | 19.50 | 3840x2160 | yes |
| B03 | ClaudeCodeBeat | 21.31 | 3840x2160 | yes |
| B04 | ClaudeCodeBeat | 20.35 | 3840x2160 | yes |
| B05 | ClaudeCodeBeat | 21.53 | 3840x2160 | yes |
| BVDT | ClaudeVerdictArtifact (`textScale` 1.3) | 19.52 | 3840x2160 | yes |
| BHTF | ClaudeComposerAsk | 19.03 | 3840x2160 | yes |
| BOUT | HaiTitleOutro | 12.46 | 3840x2160 | yes |

## Gates

| Gate | Result |
|---|---|
| F — paperwork | pass (FACTCHECK.md, SHOTLIST.md, PROMPTS.md written 2026-11-05) |
| L — beat-mix lint | clean |
| V — frame QC on the final candidate (edge-bleed, 55% canvas fill, contrast) | pass — 0 BLOCKER, 0 MAJOR; see `_qc/REPORT.md` |

## Changes made to reach a clean final

1. **BOUT** `ClaudeTitleOutro` → `HaiTitleOutro` (requested by the author).
2. **BVDT** `textScale: 1.3` added. At the default scale the card filled 46% of the safe area (< 55%). At 1.3 it passes, and the heading stays on one line inside title-safe.
3. **B05** `code` prop: four comment lines replaced with three verbatim lines from `serve/dashboard.py` (lines 35, 53, 66). An all-comment pane scored 0.30 on the contrast check. Same facts, no narration change; logged in FACTCHECK.md.

## Open items (non-blocking)

- Motion mix: Remotion carries 9/9 beats, over the ~40% pantry cap.
- Skin lint: palette=claude with `HaiTitleOutro`. Kept as requested.
- FACTCHECK: Sprint 7 `serve/` is uncommitted in the repo; rows 13–14 and 17 are author-attested.
- Not staged: `./art post` / `youtube/TOPOST/staged.json` were not run (no upload requested; the publisher isn't in this repo).
