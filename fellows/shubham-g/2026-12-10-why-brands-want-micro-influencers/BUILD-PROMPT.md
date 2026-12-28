# BUILD-PROMPT — why-brands-want-micro-influencers

Run from the `scenes/` folder of this reel (PowerShell or Git Bash, Python 3.12, ffmpeg on PATH). Paste into Claude Code:

> Rebuild the reel `v13_micro_influencers` end to end from `scenes/content.py`.
> 1. `python tts.py` — synthesise per-beat narration (Windows SAPI, voice `Microsoft David Desktop`) into `audio/` and write `durations.json`.
> 2. `UHD=1 OUT_DIR=output_4k python render_b.py v13_micro_influencers h` and `... v` — final brutalist 16:9 (3840×2160) and 9:16 (2160×3840) exports.
> 3. Extract a frame every 9 s with ffmpeg `tile` and read the contact sheets; fix overflow or clipping in the renderer.
> No statistics may be added. Never publish; report the two output paths.
