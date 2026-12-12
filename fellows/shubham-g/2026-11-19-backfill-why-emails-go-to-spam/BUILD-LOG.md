# BUILD-LOG — backfill-why-emails-go-to-spam

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- New reel in the third batch of four (topics 08-11). Greeting "Czesc" (Polish) - none of the earlier greetings reused. Body copy and closing line follow the brief; sentences connecting the talking points were drafted by Claude.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft Zira Desktop` (Windows SAPI, rate -1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 123 s over 7 beats; total 2:13.5 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
- No statistics. Illustrative examples are labelled on screen.
- Each beat's duration comes from the length of its generated narration WAV, so visuals and voice stay in step; elements reveal in order across each beat.
- Native layouts: 16:9 side-by-side cards; 9:16 stacked cards with reel-safe margins (top 270 px, bottom 330 px). Layout auto-shrinks type if a beat would overflow.

Build history
- Built in the brutalist theme (`scenes/render_b.py`). Narration generated once at SAPI rate -1.
- 4K: `UHD=1` encodes the 1080p-layout frames through ffmpeg `scale=...:flags=lanczos` to 3840x2160 / 2160x3840; text is an upscale, not re-laid-out at 4K. Renders run two at a time because four parallel 4K encodes ran out of memory earlier.

Environment notes
- Windows only (SAPI voices, system fonts: Impact, Consolas, Segoe UI, YuGothic, Malgun Gothic).
- Source folder holds scripts and docs only; renders are not committed (see .gitignore).

Results (final exports)
- 16:9 — 3840×2160, 133.5 s, SHA-256 ea87d513d8e7714f28dfbd792022b3991877cb47cfa859d7e8c290dac1b8d63d
- 9:16 — 2160×3840, 133.5 s, SHA-256 b32e754ba3d3df7caf4753f9c4d1c0b5a2040eceacab6b798e67c20bddac7f27
