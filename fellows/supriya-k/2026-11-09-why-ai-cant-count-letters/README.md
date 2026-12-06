# Week 15: Why AI Can't Count Letters

**Date:** 2026-11-09

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-11-09-why-ai-cant-count-letters.mp4 (16:9) | f7884ceb56e3639154520a0be7d877e54838cfdfe015934dbb2f91940d21b462 |
| 2026-11-09-why-ai-cant-count-letters-vertical.mp4 (9:16) | 58e79747e6201c5e3a08de93ae68557111cca4d7f660fc685064fb71c9a5229c |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (real demo scripts + saved
outputs: asking a local llama3.2 to count the r's in "strawberry", the
model's real tokenizer read from its own model file, a 38-word test asked
three ways, and a letter-by-letter run), PLAN.md, PEDAGOGY.md (signed),
FACTCHECK.md, NARRATION-SCRIPT.md, FRICTIONAL.md.

Why a language model miscounts the letters in a word: it never receives
letters. Its tokenizer cuts text into chunks and swaps each for a number,
so "strawberry" arrives as str · aw · berry (496 · 675 · 15717). The
video shows the real failure (llama3.2 says two r's, then spells the word
perfectly), the real tokens, and a 38-word test asked three ways: plain
14/38, letters spaced out 5/38 (worse), one letter at a time with a
running count 31/38. Every claim is checked against the original papers,
and every demo actually runs -- verified deterministic and reproducible.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))
