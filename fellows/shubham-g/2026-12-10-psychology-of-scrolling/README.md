# The psychology behind why you can't stop scrolling — Shubham G.

A 2:22.6 explainer (Plain register) in two native layouts, 16:9 and 9:16, in a brutalist look (flat colour, hard borders, Impact + Consolas).

## This week's contribution
- **Question:** The psychology behind why you can't stop scrolling
- **Built:** a 10-beat sheet (greeting → 8 content beats → outro), a Python/Pillow scene renderer with a brutalist theme, synthetic narration, and native 1920×1080 + 1080×1920 exports.
- **Result:** both exports render at the stated sizes and run 2:22.6. No statistics are used; illustrative visuals are labelled on screen. Brutalist/Remotion toolkit gates (beat lint, frame QC, type-lock) were **not** run: this build did not use that toolkit.
- **Next:** human watch-through, PM review, Drive upload.

## Human and AI work
- **My decisions:** topic and brief (opening hook, structure and closing line as in PROMPTS.md); chip "@Shubh & @HumanitariansAI" on every page; outro `HandleTitleOutro`; a new world-language greeting ("Sawubona" — not one of Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam); 16:9 + 9:16 deliverables; brutalist restyle.
- **AI tools/voices:** Claude (Claude Code) drafted the script and beat sheet, wrote the renderer, ran the pipeline and reviewed frame contact sheets; narration is the synthetic Windows voice `Microsoft Zira Desktop` (Windows SAPI; AI voice, not a recording of me).
- **Rejected or corrected:** a first render used a dark-gradient look and was replaced by the brutalist one on request; a shared temp-audio file between the two formats was fixed so each format has its own; text sizes were scaled up after review (BUILD-LOG.md).
- **Unverified / open:** a full human watch-and-listen review is pending (frames were checked on contact sheets, audio was not listened to end to end). No external reference video was used.

## Reproduce
- **Pipeline:** custom Python — `scenes/tts.py` (Windows SAPI → per-beat WAV), `scenes/render.py` (Pillow frames → ffmpeg, 24 fps, H.264 + AAC), `scenes/render_b.py` (brutalist theme), `scenes/content.py` (all four reels' copy). Windows 11, Python 3.12, ffmpeg 9.0. Details: TOOLKIT-CHANGES.md.
- **Beat sheets:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16).
- **Commands:** see BUILD-PROMPT.md.
- **Checks:** CHECKS-REPORT.md, FACTCHECK.md. No approvals are claimed.

## Watch and review
- Landscape — 1920×1080 — 2:22.6 — SHA-256 `a01b15b6785cae14d4b951a986b938ab39250c2d20672e8730ebca73c2a165de` — Drive: pending upload
- Vertical — 1080×1920 — 2:22.6 — SHA-256 `8a0aa6ef15468587245cfa5dd1edb395d5c4d00ab392051e78ada93df680252d` — Drive: pending upload
- PM review status: pending
- YouTube processing check: pending YouTube upload
- Professors' publication decision: pending
