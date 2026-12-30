# QC-VERIFY — skydive-terminal-velocity

Final master verification, 2026-12-19. `./art post` is not present in this toolkit, so this file
stands in for `staged.json`. **Not uploaded. Not staged.**

```
resolution:   3840x2160
all_beats_4k: true
status:       ready (renders/skydive-terminal-velocity.verified.json)
gate_t:       pass (TYPECHECK.md)
gate_v:       pass (16 frames from the master, 0 BLOCKER, 0 MAJOR; fill floor 0.55)
uploaded:     no
```

## Master

| Field | Value |
|---|---|
| File | `skydive-terminal-velocity.mp4` (this folder; copied from `brutalist.art-main (2)/brutalist.art-main/renders/`) |
| SHA-256 | `bb5fc5aeb393d7b1383d990efc969c9c2381362b8a80f35ef1c3b4ecbd312353` (copy, source and `verified.json` match) |
| Video | H.264, 3840x2160, 24 fps, yuv420p |
| Audio | AAC, 48 kHz, stereo (Kokoro `am_onyx`, per-beat timeline, $0.00) |
| Duration | 129.92 s (2:10) · 7.0 MB |
| Review label / timecode | none (master frames at 5 s, 70 s, 100 s, 127 s viewed) |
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
0 BLOCKER / 0 MAJOR (`_qc/precheck/REPORT.md`). First pass failed only BVDT (41%); fixed by
lengthening `artifactLines` (same claims). Re-checked after the B03 GATE T fix: still 0 / 0.

## Changes made to reach a clean final

1. BOUT `ClaudeTitleOutro` → `HaiTitleOutro` (keep @HumanitariansAI).
2. B03 formula-as-comments → real executed Python (MATH-TYPESETTING.md); then `largeText: true` and two
   blank lines removed after GATE T §8.1 blocked the first `./art final`.
3. BVDT `artifactLines` lengthened to full sentences to clear the 55% fill floor.
Details in FACTCHECK.md. Narration unchanged throughout; all runs with `PYTHONUTF8=1`.

## Open warnings (non-blocking)

- Draft Gate V: 16 `edge-bleed` BLOCKERs, all from the draft's burned-in markers; none on clean frames or the master.
- Skin lint: palette=claude with `HaiTitleOutro`; OUTRO LAW prefers `ClaudeTitleOutro`. Kept as requested.
- Motion mix: Remotion carries 8/8 beats (same as sibling STEM reels).
- CHECKS-REPORT.md: NO-SOURCE-NO-VERDICT ✗ and sheet-level doctrine deviations; shown at the draft stop, author approved the final.
