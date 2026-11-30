# Technical quality control

**Final validation record:** November 23, 2026. **Automated technical QC: PASS for both exports. Final human narration/video approval: pending.**

| Format | Resolution | Duration | Frames | LUFS | True peak dBTP | Minimum scene audio correlation | Full decode | Visual gate |
|---|---|---:|---:|---:|---:|---:|---|---|
| Landscape | 1920×1080 | 235.333333 s | 5648 | -18.34 | -1.94 | 0.979446 | PASS | PASS |
| Portrait | 1080×1920 | 235.333333 s | 5648 | -18.34 | -1.94 | 0.979446 | PASS | PASS |

## Executed checks

- H.264 video, AAC audio, 24 fps, complete ffmpeg decode with error detection; video/audio lengths agree and both formats retain the same narration.
- Measured narration-to-export correlation checked per scene; every sentence has audible RMS energy. Loudness/true peak checked with ffmpeg loudnorm. This is signal/timing verification, not human pronunciation approval.
- Frame counts and complete narration/caption timing match measured Beat Sheets; durations are within the requested 180–240 seconds.
- Motion sampled twice per second in every scene; actual-font caption wrapping and heading allocation checked.
- Repository beat_lint and content_check executed successfully. Gate V sampled 50% and 85% of each scene: zero blockers/majors in each format. Essential-text regional contrast used as in prior illustrated projects; empty-frame, fill and safe-area checks remain active.
- Both native-layout preview sets, all eight scene compositions and ending frames inspected visually during production. Tables, labels, captions, source bands and endings had no visible clipping in those samples. This is sampled AI visual QC, not a full human viewing or guarantee about every frame.
- Synthetic analytics (STEM projects) execute and reconcile SQL/Python; source citations and limitations retained.

## Evidence and limitations

[Structured results and SHA-256 hashes](QC-RESULTS.json). Local raw logs, sampled frames and media are retained in ignored `_qc/`. Original narration resides in ignored `audio/narration.wav`. The final frame holds the closing composition and branding; final-cut and narration acceptance remain with Deepa and the team. No upload or publication is claimed.
