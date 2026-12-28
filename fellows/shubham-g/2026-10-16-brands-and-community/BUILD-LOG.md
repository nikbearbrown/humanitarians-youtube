# BUILD-LOG — brands-and-community

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- New reel in the second batch of four (topics 04–07). Greeting "Privet" (Russian) — none of the earlier greetings (Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam, Konnichiwa, Annyeong, Sawubona, Shalom) reused.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft David Desktop` (Windows SAPI, rate -1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 119 s over 7 beats; total 2:09.7 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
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
- 16:9 — 1920×1080, 129.7 s, SHA-256 564442d5e47542f5445d1d2542d67e60deeb2c9bc53ead70c7f24d7dc6000420
- 9:16 — 1080×1920, 129.7 s, SHA-256 0b6191b433499ea69909616b00be6032ba9416fc2046b6ecf06fe6e858a47228
