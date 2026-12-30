# QC-VERIFY — label-errors

Final master verification, 2026-12-20. `./art post` is not present in this toolkit, so this file
stands in for `staged.json`. **Not uploaded. Not staged.**

```
resolution:   3840x2160
all_beats_4k: true
status:       ready (renders/label-errors.verified.json)
gate_t:       pass (TYPECHECK.md)
gate_v:       pass (16 frames from the master, 0 BLOCKER, 0 MAJOR; fill floor 0.55)
uploaded:     no
```

## Master

| Field | Value |
|---|---|
| File | `label-errors.mp4` (this folder; copied from `brutalist.art-main (2)/brutalist.art-main/renders/`) |
| SHA-256 | `f81fda5beff73fd9ef647276200a88a6621fee577a2e228051f19ac34794d495` (copy, source and `verified.json` match) |
| Video | H.264, 3840x2160, 24 fps, yuv420p |
| Audio | AAC, 48 kHz, stereo (Kokoro `am_onyx`, per-beat timeline, $0.00) |
| Duration | 126.92 s (2:07) · 7.3 MB |
| Review label / timecode | none (master frames at 5 s, 62 s, 98 s, 124 s viewed) |
| Outro | `HaiTitleOutro` — @HumanitariansAI + HAI mark (author request, overriding the @NikBearBrown lock) |

## Per-beat resolution (`media/*.mp4`, ffprobe)

| Beat | Pattern | Resolution | 4K |
|---|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 | yes |
| B01 | ClaudeComposerAsk | 3840x2160 | yes |
| B02 | ClaudeComposerAsk | 3840x2160 | yes |
| B03 | ClaudeCodeBeat (largeText) | 3840x2160 | yes |
| B04 | ClaudeComposerAsk | 3840x2160 | yes |
| BVDT | ClaudeVerdictArtifact (textScale 1.3) | 3840x2160 | yes |
| BHTF | ClaudeComposerAsk | 3840x2160 | yes |
| BOUT | HaiTitleOutro | 3840x2160 | yes |

## 55% fill pre-check (before `./art final`)

Clean frames at 15/50/85% of every beat media file (24 frames), `final_frame_check.py --fill-min 0.55`:
0 BLOCKER / 0 MAJOR (`_qc/precheck/REPORT.md`). First 4K pass: BVDT just under the floor; lines 2 and 4
extended, re-rendered, then clean.

## Changes made to reach a clean final (details in FACTCHECK.md)

1. BOUT `ClaudeTitleOutro` → `HaiTitleOutro` (keep @HumanitariansAI).
2. B03 pseudocode → the same confident-disagreement method executed on synthetic data (`evidence/label_errors.py`,
   numpy, seed 0): 97 planted errors, 72 flagged, 0.92 true errors. `largeText: true`.
3. BVDT `artifactLines` lengthened to full sentences (same four claims, plus points from the BVDT narration).
Narration unchanged throughout; all runs with `PYTHONUTF8=1`.

## Build notes

- Draft `./art run`: first run stopped by Claude Code for low system memory; its orphaned ffmpeg concat (6.4 GB)
  was stopped. The re-run's concat stalled ~4.5 h under memory pressure (0.5 GB free) before completing.
  `./art final` completed normally with 4.7 GB free.
- Draft Gate V: 16 `edge-bleed` BLOCKERs, all from the draft's burned-in markers; none on clean frames or the master.

## Open warnings (non-blocking)

- Skin lint: palette=claude with `HaiTitleOutro`; OUTRO LAW prefers `ClaudeTitleOutro`. Kept as requested.
- Motion mix: Remotion carries 8/8 beats (same as sibling STEM reels).
- CHECKS-REPORT.md: NO-SOURCE-NO-VERDICT ✗ and sheet-level doctrine deviations; shown at the draft stop, author approved the final.
