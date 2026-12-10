# BUILD-LOG — brand-losing-customers

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- New reel in the second batch of four (topics 04–07). Greeting "Ni hao" (Chinese) — none of the earlier greetings (Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam, Konnichiwa, Annyeong, Sawubona, Shalom) reused.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft Zira Desktop` (Windows SAPI, rate -1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 113 s over 7 beats; total 2:03.5 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
- No statistics. Illustrative examples are labelled on screen.
- Each beat's duration comes from the length of its generated narration WAV, so visuals and voice stay in step; elements reveal in order across each beat.
- Native layouts: 16:9 side-by-side cards; 9:16 stacked cards with reel-safe margins (top 270 px, bottom 330 px). Layout auto-shrinks type if a beat would overflow.

Build history
- Built in the brutalist theme from the start (`scenes/render_b.py`): flat saturated background, black grid, 6 px black borders, hard 12 px shadows, Impact headlines, Consolas body, quick 0.16 s snap-in reveals, 0.08 s cut fades. Layout bugs found in the earlier batch (chip transparency, clipped descenders, shared temp audio) were already fixed.
- Narration first generated at rate +1 (about 1:30 total); regenerated at rate -1 to reach about 2 minutes. Contact sheets (one frame per 8 s) reviewed for both formats; no layout fixes were needed.

Environment notes
- Windows only (SAPI voices, system fonts: Impact, Consolas, Segoe UI, YuGothic, Malgun Gothic).
- Source folder holds scripts and docs only; renders are not committed (see .gitignore).

Results (final exports)
- 16:9 — 1920×1080, 123.5 s, SHA-256 c1cf704710a2b00d1ccdcf11ed26ab6cf87ca7a9451b257deeb2eff2e0d37065
- 9:16 — 1080×1920, 123.5 s, SHA-256 622d7a858c9c99af1e5228766b11c9ee4ffcc5df38813d7206bd930c0120e571
