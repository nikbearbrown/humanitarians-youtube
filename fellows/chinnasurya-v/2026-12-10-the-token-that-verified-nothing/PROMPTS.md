# PROMPTS — The Token That Verified Nothing

**No generative prompts were used in this reel.**

No image model, video model or generative tool produced any frame. Every visual
is drawn procedurally by `scenes/render_scenes.py` using Pillow: text, rules and
rectangles in the four-colour palette the script specifies.

Narration audio is Kokoro text-to-speech (`am_onyx`) reading the script's
narration verbatim. No text was generated at synthesis time; the model reads the
lines as written in `script.md`.

Every `shot.source` in `beat_sheet.json` is `"own"` for this reason, so the
toolkit's archive/AI desaturation treatment does not apply.
