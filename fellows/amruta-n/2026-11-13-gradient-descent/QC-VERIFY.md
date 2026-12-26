# QC-VERIFY — gradient-descent

Final master verification, 2026-12-20. `./art post` is not present in this toolkit, so this file
stands in for `staged.json`. **Not uploaded. Not staged.**

```
resolution:   3840x2160
all_beats_4k: true
status:       ready (renders/gradient-descent.verified.json)
gate_t:       pass (TYPECHECK.md)
gate_v:       pass (16 frames from the master, 0 BLOCKER, 0 MAJOR; fill floor 0.55)
uploaded:     no
```

## Master

| Field | Value |
|---|---|
| File | `gradient-descent.mp4` (this folder; copied from `brutalist.art-main (2)/brutalist.art-main/renders/`) |
| SHA-256 | `1edc1dca63bca93ce51b07a831488a1b8e94d02cab0ac3a24db54f8ed3fa7257` (copy, source and `verified.json` match) |
| Video | H.264, 3840x2160, 24 fps, yuv420p |
| Audio | AAC, 48 kHz, stereo (Kokoro `am_onyx`, per-beat timeline, $0.00) |
| Duration | 124.46 s (2:04) · 7.0 MB |
| Review label / timecode | none (master frames at 5 s, 60 s, 95 s, 122 s viewed) |
| Outro | `HaiTitleOutro` — @HumanitariansAI + HAI mark, dark polarity (seeded from slug by the component) |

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
0 BLOCKER / 0 MAJOR on the first 4K pass (`_qc/precheck/REPORT.md`). B04's `≠` glyph verified at full 4K.

## Changes made to reach a clean final (details in FACTCHECK.md)

1. BOUT `ClaudeTitleOutro` → `HaiTitleOutro` (keep @HumanitariansAI).
2. B03 pseudocode → real gradient descent executed (`evidence/gradient_descent.py`): lr 0.05 → 3.0, lr 0.001 → 0.78, lr 0.15 → −257.21. `largeText: true`.
3. BHTF command `y = x^2` → `y = x²` (MATH-TYPESETTING.md).
4. BVDT `artifactLines` lengthened to full sentences (same four claims), pre-emptively.
Narration unchanged throughout; all runs with `PYTHONUTF8=1`.

## Open warnings (non-blocking)

- Draft Gate V: 16 `edge-bleed` BLOCKERs, all from the draft's burned-in markers; none on clean frames or the master.
- Skin lint: palette=claude with `HaiTitleOutro`; OUTRO LAW prefers `ClaudeTitleOutro`. Kept as requested.
- Motion mix: Remotion carries 8/8 beats (same as sibling STEM reels).
- CHECKS-REPORT.md: NO-SOURCE-NO-VERDICT ✗, B02 hill shown only as text, sheet-level doctrine deviations; shown at the draft stop, author approved the final.
