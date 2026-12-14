# Influencer marketing is changing. Followers don't matter as much as you think. — Shubham G.

A 1:56.1 explainer (Plain register) in two native layouts, 16:9 and 9:16, in a brutalist look (flat colour, hard borders, Impact + Consolas).

## This week's contribution
- **Question:** Influencer marketing is changing. Followers don't matter as much as you think.
- **Built:** a 9-beat sheet (greeting → 7 content beats → outro), a Python/Pillow scene renderer with a brutalist theme, synthetic narration, and native 1920×1080 + 1080×1920 exports.
- **Result:** both exports render at the stated sizes and run 1:56.1. No statistics are used; illustrative visuals are labelled on screen. Brutalist/Remotion toolkit gates (beat lint, frame QC, type-lock) were **not** run: this build did not use that toolkit.
- **Next:** human watch-through, PM review, Drive upload.

## Human and AI work
- **My decisions:** topic and brief (opening hook, structure and closing line as in PROMPTS.md); chip "@Shubh & @HumanitariansAI" on every page; outro `HandleTitleOutro`; a new world-language greeting ("Kia ora" — not one of Namaste, Hola, Hej, Ciao, Bonjour, Olá, Aloha, Jambo, Merhaba, Salaam, Konnichiwa, Annyeong, Sawubona, Shalom); 16:9 + 9:16 deliverables; brutalist restyle.
- **AI tools/voices:** Claude (Claude Code) drafted the script and beat sheet, wrote the renderer, ran the pipeline and reviewed frame contact sheets; narration is the synthetic Windows voice `Microsoft David Desktop` (Windows SAPI; AI voice, not a recording of me).
- **Rejected or corrected:** narration was first generated at +1 speed and ran about 1:30, so it was regenerated one step slower to land near 2 minutes; contact-sheet review found no layout defects (BUILD-LOG.md).
- **Unverified / open:** a full human watch-and-listen review is pending (frames were checked on contact sheets, audio was not listened to end to end). No external reference video was used.

## Reproduce
- **Pipeline:** custom Python — `scenes/tts.py` (Windows SAPI → per-beat WAV), `scenes/render.py` (Pillow frames → ffmpeg, 24 fps, H.264 + AAC), `scenes/render_b.py` (brutalist theme), `scenes/content.py` (copy for every reel built so far). Windows 11, Python 3.12, ffmpeg 9.0. Details: TOOLKIT-CHANGES.md.
- **Beat sheets:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16).
- **Commands:** see BUILD-PROMPT.md.
- **Checks:** CHECKS-REPORT.md, FACTCHECK.md. No approvals are claimed.

## Watch and review
- Landscape — 1920×1080 — 1:56.1 — SHA-256 `5141ab9329fa18104f4b8b34e64bd87fba7b1e52268a71acb7ea0fa1bee7a1bf` — Drive: pending upload
- Vertical — 1080×1920 — 1:56.1 — SHA-256 `cf086e3628f9de593798d5b25b5e43c764c5075aeefe139eef56f20dcaa65fd6` — Drive: pending upload
- PM review status: pending
- YouTube processing check: pending YouTube upload
- Professors' publication decision: pending
