# QC-VERIFY — simpsons-paradox

Final master verification, 2026-12-20. `./art post` is not present in this toolkit, so this file
stands in for `staged.json`. **Not uploaded. Not staged.**

```
resolution:   3840x2160
all_beats_4k: true
status:       ready (renders/simpsons-paradox.verified.json)
gate_t:       pass (TYPECHECK.md)
gate_v:       pass (16 frames from the master, 0 BLOCKER, 0 MAJOR; fill floor 0.55)
uploaded:     no
```

## Master

| Field | Value |
|---|---|
| File | `simpsons-paradox.mp4` (this folder; copied from `brutalist.art-main (2)/brutalist.art-main/renders/`) |
| SHA-256 | `3a45d5fdc5c1e561c57c4c9cb1054670b5dcd753362662779b0604b084c8d283` (copy, source and `verified.json` match) |
| Video | H.264, 3840x2160, 24 fps, yuv420p |
| Audio | AAC, 48 kHz, stereo (Kokoro `am_onyx`, per-beat timeline, $0.00) |
| Duration | 129.17 s (2:09) · 7.2 MB |
| Review label / timecode | none (master frames at 5 s, 62 s, 98 s, 127 s viewed) |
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
0 BLOCKER / 0 MAJOR on the first 4K pass (`_qc/precheck/REPORT.md`).

## Changes made to reach a clean final (details in FACTCHECK.md)

1. BOUT `ClaudeTitleOutro` → `HaiTitleOutro` (keep @HumanitariansAI).
2. B03 comment-only table → real Python computing the rates from Charig et al. (BMJ 1986) counts, source on screen (`evidence/simpsons.py`). `largeText: true`.
3. BVDT `artifactLines` lengthened to full sentences (same four claims), pre-emptively.
Narration unchanged throughout; all runs with `PYTHONUTF8=1`.

## Open warnings (non-blocking)

- Draft Gate V: 16 `edge-bleed` BLOCKERs, all from the draft's burned-in markers; none on clean frames or the master.
- Skin lint: palette=claude with `HaiTitleOutro`; OUTRO LAW prefers `ClaudeTitleOutro`. Kept as requested.
- Motion mix: Remotion carries 8/8 beats (same as sibling STEM reels).
- CHECKS-REPORT.md: teaching arc all ✓; sheet-level doctrine deviations remain; shown at the draft stop, author approved the final.
