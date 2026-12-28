# BUILD-LOG — week-8-meaningful-technology

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- Weekly-learning reel (ESL Homes of Hope), one of four built for the same week. Greeting "Dia duit" (Irish); none of the earlier greetings (Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam, Konnichiwa, Annyeong, Sawubona, Shalom, Kia ora, Kumusta, Yassou, Xin chao, Dia duit) reused. Opening hook is the author's verbatim; the body and closing line were drafted by Claude from the hook and need the author's review.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft David Desktop` (Windows SAPI, rate -1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 117 s over 7 beats; total 2:07.5 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
- No statistics. Illustrative examples are labelled on screen.
- Each beat's duration comes from the length of its generated narration WAV, so visuals and voice stay in step; elements reveal in order across each beat.
- Native layouts: 16:9 side-by-side cards; 9:16 stacked cards with reel-safe margins (top 270 px, bottom 330 px). Layout auto-shrinks type if a beat would overflow.

Build history
- Built in the brutalist theme (`scenes/render_b.py`) with the same layouts as earlier reels. Narration generated once at SAPI rate -1.
- 4K: `UHD=1` makes `render.py` encode the 1080p-layout frames through ffmpeg `scale=...:flags=lanczos` to 3840x2160 / 2160x3840. Text is therefore an upscale, not natively re-laid-out at 4K.
- First attempt rendered four 4K files in parallel; x264 ran out of memory (malloc failure). Re-run two at a time.

Environment notes
- Windows only (SAPI voices, system fonts: Impact, Consolas, Segoe UI, YuGothic, Malgun Gothic).
- Source folder holds scripts and docs only; renders are not committed (see .gitignore).

Results (final exports)
- 16:9 — 3840×2160, 127.5 s, SHA-256 d48e4e273dcffe20ce6ae1270c5e23156069d0a82238da62de741d78a8a85df7
- 9:16 — 2160×3840, 127.5 s, SHA-256 e71cf7edd2893ea13de090a2a2f986b2665e9e456c7fe7865fe0d475b1d11016
