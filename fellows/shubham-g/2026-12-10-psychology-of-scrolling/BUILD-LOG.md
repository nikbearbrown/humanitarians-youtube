# BUILD-LOG — psychology-of-scrolling

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- New reel in a four-video batch (positioning, viral, scrolling psychology, AI in video production). Greeting "Sawubona" (Zulu) — none of the ten earlier greetings reused.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft Zira Desktop` (Windows SAPI, rate +1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 132 s over 8 beats; total 2:22.6 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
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
- 16:9 — 1920×1080, 142.6 s, SHA-256 a01b15b6785cae14d4b951a986b938ab39250c2d20672e8730ebca73c2a165de
- 9:16 — 1080×1920, 142.6 s, SHA-256 8a0aa6ef15468587245cfa5dd1edb395d5c4d00ab392051e78ada93df680252d
