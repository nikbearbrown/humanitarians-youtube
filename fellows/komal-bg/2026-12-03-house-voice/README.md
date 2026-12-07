# The House Voice.

**Fellow:** Komal BG
**Date:** 2026-12-03
**Format:** Claude-branded ai-explainer (Brutalist)
**Runtime:** 1:55 · **Master:** 4K 16:9 (3840×2160) + 4K 9:16 (2160×3840)
**Narrator:** Max (`am_onyx`), in for Komal
**Channel chip / handle on cut:** Komal
**Greeting:** Namaste, Max

## What this video is about

Most brands now write with the same tools, so they start to sound like
the same brand. A 2026 marketing academy paper used Italy’s ChatGPT ban:
restaurant Instagram in Milan got **less alike** when the tool was gone
(lexical similarity down 15 percent). Distinctiveness now is a **specified
house voice** — examples, bans, voice constant / tone variable — not an
adjective. Worked examples: Mailchimp’s published guide and Liquid Death’s
public slogan. **The model does not invent a house.**

Body plates are drawn cards, not photographs.

## Package contents (fellows checklist)

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan (source of truth) |
| `short/beat_sheet.json` | 9:16 companion plan |
| `README.md` | This file |
| `SOURCES.md` | Primary sources |
| `FACTCHECK.md` | Claim-level verdicts |
| `BUILD-PROMPT.md` | Reproducible rebuild instructions |
| `PEDAGOGY.md` | GATE P — narration signed **PASS** |
| `NARRATION-GATE-P.md` | Line-by-line narration review sheet |
| `SHOTLIST.md` | Per-beat visual plan |
| `PROMPTS.md` | Handoff prompt |
| `CHECKS-REPORT.md` | Teaching-arc / SHOW check |
| `FRICTIONAL.md` | Process log for this cut |
| `description.txt` | Short blurb / caption draft |
| `assets/render_plates.py` | Plates (16:9 + 9:16) |

The clean 4K master (`claude-liam-house-voice.mp4`) and 9:16 companion stay
local and are gitignored.

## Toolkit (rebuild)

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install
./setup
```

Repo: https://github.com/nikbearbrown/brutalist.art

Audio-first, Kokoro-only, no API keys. Full rebuild path is in `BUILD-PROMPT.md`.

## Publishing

Not authorized by this package. Master stays local until a human decides to share
or upload.
