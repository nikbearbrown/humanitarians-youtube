# QC-VERIFY — overfitting

Final master verification, 2026-11-05.

```
resolution:   3840x2160
all_beats_4k: true
status:       ready (build-state.json)
gate_v:       pass (16 frames, 0 BLOCKER, 0 MAJOR)
uploaded:     no
```

## Master

| Field | Value |
|---|---|
| File | `overfitting.mp4` (copied here from `brutalist.art-main1/brutalist.art-main/renders/overfitting.mp4`) |
| SHA-256 | `2fcf39507e6db7dc77438a6049e123962baf5f4c8de1f124a82e5277bfc403fd` (matches `overfitting.verified.json`; copy re-hashed and identical) |
| Video | h264, 3840x2160, 24 fps, yuv420p |
| Audio | AAC, 48 kHz, stereo |
| Duration | 132.375 s |
| Review label / timecode | none (spot-checked frames at 1:41 and 2:09) |
| Outro | `HaiTitleOutro` — @HumanitariansAI (kept by request) |

## Per-beat resolution (`media/*.mp4`)

| Beat | Pattern | Resolution | 4K |
|---|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 | yes |
| B01 | ClaudeComposerAsk | 3840x2160 | yes |
| B02 | ClaudeComposerAsk | 3840x2160 | yes |
| B03 | ClaudeCodeBeat | 3840x2160 | yes |
| B04 | Remotion | 3840x2160 | yes |
| BVDT | ClaudeVerdictArtifact | 3840x2160 | yes |
| BHTF | Remotion | 3840x2160 | yes |
| BOUT | HaiTitleOutro | 3840x2160 | yes |

## Gate V (frame-level visual QC, canvas-fill floor 0.55)

Run by `./art final` on the clean candidate: 16 frames (50% / 85% of each beat), **0 BLOCKER, 0 MAJOR**. See `_qc/REPORT.md` and `_qc/contact_sheet.png`.

## Changes made to reach a clean final

1. **BVDT `textScale` 1.45 → 1.30.** At 1.45 the enlarged card ran past the title-safe bottom edge (card bottom ≈ y1036 vs. safe y1026 at 1080p), and Gate V blocked BVDT_50/BVDT_85 on `edge-bleed`. At 1.30 the card sits inside title-safe and still fills the frame.
2. **Encoding repair.** A compile run without UTF-8 mode wrote one Windows-1252 em dash (byte 0x97) into the `skin_warnings` string in `beat_sheet.json` and saved `_qc/REPORT.md` as cp1252, so `./art final` refused to start. That single byte was replaced with a UTF-8 em dash. No narration or prop text was affected. Backup at `%TEMP%\beat_sheet.bak.json`. Later runs used `PYTHONUTF8=1`.
3. **Toolkit.** Rendered and finalised with `Downloads\brutalist.art-main1\brutalist.art-main`, the copy that has the `textScale` prop and Remotion installed.

## Open warnings (non-blocking)

- Motion mix: Remotion carries 8/8 beats, over the ~40% pantry cap (MOTION.md).
- Skin lint: palette=claude with `HaiTitleOutro`; OUTRO LAW prefers `ClaudeTitleOutro`. Kept as requested.
- Not staged: `./art post` / `youtube/TOPOST/staged.json` were not run. The `markers_clean` and `gate_t` fields in that record are therefore not produced here.
