# BUILD-PROMPT — influencer-marketing-shift

Run from the `scenes/` folder of this reel (PowerShell or Git Bash, Python 3.12, ffmpeg on PATH). Paste into Claude Code:

> Rebuild the reel `v07_influencer` end to end from `scenes/content.py`.
> 1. `python tts.py` — synthesise per-beat narration (Windows SAPI, voice `Microsoft David Desktop`) into `audio/` and write `durations.json`.
> 2. `OUT_DIR=output_brutalist python render_b.py v07_influencer h` and `... v` — final brutalist 16:9 (1920×1080) and 9:16 (1080×1920) exports.
> 3. Extract a frame every 9 s with ffmpeg `tile` and read the contact sheets; fix overflow or clipping in the renderer.
> No statistics may be added. Never publish; report the two output paths.
