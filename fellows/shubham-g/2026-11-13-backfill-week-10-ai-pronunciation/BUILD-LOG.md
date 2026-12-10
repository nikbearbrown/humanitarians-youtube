# BUILD-LOG — backfill-week-10-ai-pronunciation

## 2026-12-10 — first build (Windows 11, Git Bash + PowerShell, Python/Pillow/ffmpeg)

Decisions
- Weekly-learning reel (ESL Homes of Hope), one of four built for the same week. Greeting "Moi" (Finnish); none of the earlier greetings (Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam, Konnichiwa, Annyeong, Sawubona, Shalom, Kia ora, Kumusta, Yassou, Xin chao, Dia duit, Ahoj, Szia, Czesc, Salut) reused. Opening hook is the author's verbatim; the body and closing line were drafted by Claude from the hook and need the author's review.
- Channel chip **@Shubh & @HumanitariansAI** on every content page; outro "HandleTitleOutro" shows the handle, title and a follow line. Voice `Microsoft David Desktop` (Windows SAPI, rate -1), Plain register.
- Opening hook and closing line follow the brief (PROMPTS.md). Narration 108 s over 8 beats; total 1:58.9 with greeting (2.8 s), outro (4.0 s) and 0.45 s padding per beat.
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
- 16:9 — 3840×2160, 118.9 s, SHA-256 e85cb53df2e5c00d7281f99996873aea4f1a9b875570d77c9317cc4db417a1aa
- 9:16 — 2160×3840, 118.9 s, SHA-256 77a73742e71eb5529fe9d90862a753eb47bc8653702b06a1431faf8c7f7d38d8
