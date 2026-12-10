# TOOLKIT-CHANGES — backfill-week-11-ai-video-continuity

This reel was **not** built with the brutalist.art/Remotion toolkit, so there are no toolkit patches. It uses a standalone pipeline, copied into `scenes/` as it stood at build time:
- `scenes/content.py` — copy and narration for every reel built so far (this reel: `w11_video_continuity`).
- `scenes/tts.py` — Windows SAPI narration per beat (`System.Speech`, 24 kHz mono).
- `scenes/render.py` — Pillow layouts + ffmpeg encode (24 fps, libx264 CRF 20, AAC 192k, quiet ambient pad).
- `scenes/render_b.py` — brutalist theme over `render.py` (flat colour, hard borders/shadows, Impact + Consolas).
Requires Python 3.12 with `numpy` and `Pillow`, ffmpeg, and Windows system fonts.
