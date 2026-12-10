# BUILD-LOG — why-brands-chase-viral

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- New reel in a four-video batch (positioning, viral, scrolling psychology, AI in video production). Greeting "Annyeong" (Korean) — none of the ten earlier greetings reused.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft David Desktop` (Windows SAPI, rate +1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 116 s over 7 beats; total 2:06.3 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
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
- 16:9 — 1920×1080, 126.3 s, SHA-256 3cc757a5a5d93cd3e2b7a90e039d678555a946b90b8bf5c9e38f5815209fef95
- 9:16 — 1080×1920, 126.3 s, SHA-256 907a7f48796e59c5c39132915c263689f5849d0b66ad83e9bc541e21f740813a
