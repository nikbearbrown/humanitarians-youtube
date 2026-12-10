# FRICTIONAL - Five Steps, One Answer (Physics Engine, 3 of 12)

**Built 2026-10-31, submitted 2026-11-02.** Written from the build record in this folder (BUILD-LOG.md, SOURCES.md, PEDAGOGY.md, beat_sheet.json). Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- The engine's five pipeline steps, walked through one golden-set problem (MECH-001; video 11 owns Atwood). Cards counted from the code, not the docs: 8 + 8 + 9 + 6 = 31. 11 beats, 222.7 s.

## Where it resisted, and what was done next

- "One half" was heard as "1.5". B05 rephrased to "half of acceleration, times time squared" and regenerated.
- Another sentence break after "A.I." ("any AI. Answer, ask…"). B07 rephrased to "Whenever an A.I. model gives you an answer, ask…".
- B03's "Electricity & magnetism" label ran into "Waves" in the preview still; shortened to "Electricity & mag.".
- `engine/README.md` still calls Parse a placeholder; `parse.py` at the same commit implements it. The video follows the code.

## What Claude contributed, and what Param decided

- Claude: source reading at the pinned commit, beat sheet, PEDAGOGY.md, SOURCES.md, Remotion scenes, Kokoro audio, faster-whisper pronunciation checks, frame QC and the 4K render.
- Param: standing GATE P approval for the series; host name and credit line.

## What is understood, and what is still open

- The project's own Python was never run for this video (the auto-mode permission check blocked it). Results are cited as repo-reported; re-running them is still open.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
