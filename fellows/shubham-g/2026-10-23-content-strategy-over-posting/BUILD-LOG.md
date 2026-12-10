# BUILD-LOG — content-strategy-over-posting

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- New reel in the second batch of four (topics 04–07). Greeting "Sawasdee" (Thai) — none of the earlier greetings (Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam, Konnichiwa, Annyeong, Sawubona, Shalom) reused.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft Zira Desktop` (Windows SAPI, rate -1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 112 s over 7 beats; total 2:02.4 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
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
- 16:9 — 1920×1080, 122.4 s, SHA-256 179d8784f2b7e357bb09e4c434f137e32159f3a642fe9b284b44176de808e7e0
- 9:16 — 1080×1920, 122.4 s, SHA-256 62eae01743e0dc039bdbb083eb78d26302d01062e92d8f8fedf51629b9f70357
