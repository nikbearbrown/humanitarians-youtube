# The biggest challenge isn't the technology. It's understanding the audience. — Shubham G.

A 2:07.1 explainer (Plain register) in two native layouts, 16:9 and 9:16, in a brutalist look (flat colour, hard borders, Impact + Consolas).

## This week's contribution
- **Question:** The biggest challenge isn't the technology. It's understanding the audience.
- **Built:** a 9-beat sheet (greeting → 7 content beats → outro), a Python/Pillow scene renderer with a brutalist theme, synthetic narration, and native 3840×2160 + 2160×3840 exports.
- **Result:** both exports render at the stated sizes and run 2:07.1. No statistics are used; illustrative visuals are labelled on screen. Brutalist/Remotion toolkit gates (beat lint, frame QC, type-lock) were **not** run: this build did not use that toolkit.
- **Next:** human watch-through, PM review, Drive upload.

## Human and AI work
- **My decisions:** topic and brief (opening hook, structure and closing line as in PROMPTS.md); chip "@Shubh & @HumanitariansAI" on every page; outro `HandleTitleOutro`; a new world-language greeting ("Xin chao" — not one of Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam, Konnichiwa, Annyeong, Sawubona, Shalom, Kia ora, Kumusta, Yassou, Xin chao, Dia duit); 16:9 + 9:16 deliverables; brutalist restyle.
- **AI tools/voices:** Claude (Claude Code) drafted the script and beat sheet, wrote the renderer, ran the pipeline and reviewed frame contact sheets; narration is the synthetic Windows voice `Microsoft Zira Desktop` (Windows SAPI; AI voice, not a recording of me).
- **Rejected or corrected:** nothing needed reworking after the first full render except memory use: rendering four 4K files at once ran the machine out of memory, so they were run two at a time (BUILD-LOG.md). The 4K files are the 1080p layout upscaled 2x (see CHECKS-REPORT.md).
- **Unverified / open:** a full human watch-and-listen review is pending (frames were checked on contact sheets, audio was not listened to end to end). No external reference video was used.

## Reproduce
- **Pipeline:** custom Python — `scenes/tts.py` (Windows SAPI → per-beat WAV), `scenes/render.py` (Pillow frames → ffmpeg, 24 fps, H.264 + AAC), `scenes/render_b.py` (brutalist theme), `scenes/content.py` (copy for every reel built so far). Windows 11, Python 3.12, ffmpeg 9.0. Details: TOOLKIT-CHANGES.md.
- **Beat sheets:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16).
- **Commands:** see BUILD-PROMPT.md.
- **Checks:** CHECKS-REPORT.md, FACTCHECK.md. No approvals are claimed.

## Watch and review
- Landscape — 3840×2160 — 2:07.1 — SHA-256 `5fe08f7fad82aa1a82ed73cb07dff976c5d386d402fd2a861cd86e974f156e7c` — Drive: pending upload
- Vertical — 2160×3840 — 2:07.1 — SHA-256 `b0ff43c4a01d6cd6203ff60c8d00a1f097c361077b1513edab08509c64c2ff68` — Drive: pending upload
- PM review status: pending
- YouTube processing check: pending YouTube upload
- Professors' publication decision: pending
