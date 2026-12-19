# Backfill: Why AI video production is harder than AI image generation — Shubham G.

A 2:23.5 explainer (Plain register) in two native layouts, 16:9 and 9:16, in a brutalist look (flat colour, hard borders, Impact + Consolas).

## This week's contribution
- **Question:** Why AI video production is harder than AI image generation
- **Built:** a 11-beat sheet (greeting → 9 content beats → outro), a Python/Pillow scene renderer with a brutalist theme, synthetic narration, and native 3840×2160 + 2160×3840 exports.
- **Result:** both exports render at the stated sizes and run 2:23.5. No statistics are used; illustrative visuals are labelled on screen. Brutalist/Remotion toolkit gates (beat lint, frame QC, type-lock) were **not** run: this build did not use that toolkit.
- **Next:** human watch-through, PM review, Drive upload.

## Human and AI work
- **My decisions:** topic and brief (opening hook, structure and closing line as in PROMPTS.md); chip "@Shubh & @HumanitariansAI" on every page; outro `HandleTitleOutro`; a new world-language greeting ("Halo" — not one of Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam, Konnichiwa, Annyeong, Sawubona, Shalom, Kia ora, Kumusta, Yassou, Xin chao, Dia duit, Ahoj, Szia, Czesc, Salut); 16:9 + 9:16 deliverables; brutalist restyle.
- **AI tools/voices:** Claude (Claude Code) drafted the script and beat sheet, wrote the renderer, ran the pipeline and reviewed frame contact sheets; narration is the synthetic Windows voice `Microsoft Zira Desktop` (Windows SAPI; AI voice, not a recording of me).
- **Rejected or corrected:** nothing needed reworking after the first full render except memory use: rendering four 4K files at once ran the machine out of memory, so they were run two at a time (BUILD-LOG.md). The 4K files are the 1080p layout upscaled 2x (see CHECKS-REPORT.md).
- **Unverified / open:** a full human watch-and-listen review is pending (frames were checked on contact sheets, audio was not listened to end to end). No external reference video was used.

## Reproduce
- **Pipeline:** custom Python — `scenes/tts.py` (Windows SAPI → per-beat WAV), `scenes/render.py` (Pillow frames → ffmpeg, 24 fps, H.264 + AAC), `scenes/render_b.py` (brutalist theme), `scenes/content.py` (copy for every reel built so far). Windows 11, Python 3.12, ffmpeg 9.0. Details: TOOLKIT-CHANGES.md.
- **Beat sheets:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16).
- **Commands:** see BUILD-PROMPT.md.
- **Checks:** CHECKS-REPORT.md, FACTCHECK.md. No approvals are claimed.

## Watch and review
- Landscape — 3840×2160 — 2:23.5 — SHA-256 `621cf2714645b74f4c66fca8b50fafc827f76370837284955a1ebab175027179` — Drive: pending upload
- Vertical — 2160×3840 — 2:23.5 — SHA-256 `78c62e27cf1702a61778855cdc3aad89303811ce5ebd8a4b3b623df188ba0813` — Drive: pending upload
- PM review status: pending
- YouTube processing check: pending YouTube upload
- Professors' publication decision: pending
