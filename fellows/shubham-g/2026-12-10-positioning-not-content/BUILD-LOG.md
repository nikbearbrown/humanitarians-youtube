# BUILD-LOG — positioning-not-content

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- New reel in a four-video batch (positioning, viral, scrolling psychology, AI in video production). Greeting "Konnichiwa" (Japanese) — none of the ten earlier greetings reused.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft Zira Desktop` (Windows SAPI, rate +1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 132 s over 7 beats; total 2:22.7 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
- No statistics. Illustrative examples are labelled on screen.
- Each beat's duration comes from the length of its generated narration WAV, so visuals and voice stay in step; elements reveal in order across each beat.
- Native layouts: 16:9 side-by-side cards; 9:16 stacked cards with reel-safe margins (top 270 px, bottom 330 px). Layout auto-shrinks type if a beat would overflow.

Build history
- v1 look: dark gradient, rounded cards. Fixed: chip rendered as a solid white pill (RGBA layer bug), headline descenders clipped, parallel renders of both formats shared one temp WAV (race) — now one WAV per format.
- Type scaled up (x1.3 landscape, x1.2 portrait) after contact-sheet review.
- v2 look (final, `scenes/render_b.py`): brutalist — flat saturated background, black grid, 6 px black borders, hard 12 px shadows, Impact headlines, Consolas body, quick 0.16 s snap-in reveals, 0.08 s cut fades.

Environment notes
- Windows only (SAPI voices, system fonts: Impact, Consolas, Segoe UI, YuGothic, Malgun Gothic).
- Source folder holds scripts and docs only; renders are not committed (see .gitignore).

Results (final exports)
- 16:9 — 1920×1080, 142.7 s, SHA-256 7596785e6fc49eace78513ce559b4f021b5b20a71329dcace3d1827eba867cc1
- 9:16 — 1080×1920, 142.7 s, SHA-256 0e82cad0ea66ae890cfb7b838629428297fb92983555679328a0e08d2f77f84f
