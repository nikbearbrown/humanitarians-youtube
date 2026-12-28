# FRICTIONAL - Check It Another Way (Physics Engine, 8 of 12)

**Built 2026-10-31, submitted 2026-11-02.** Written from the build record in this folder (BUILD-LOG.md, SOURCES.md, PEDAGOGY.md, beat_sheet.json). Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- The verify step: checking an answer by a second, independent route (`pipeline.py` `verify()`, `models.py`, the `formula_kb.py` verify functions).

## Where it resisted, and what was done next

- Preview QC caught layout overflows, fixed before the 4K render.
- Hand check: EM-005 9 V × (1 − e⁻¹) = 5.6891 V matches the golden set.

## What Claude contributed, and what Param decided

- Claude: source reading at the pinned commit, beat sheet, PEDAGOGY.md, SOURCES.md, Remotion scenes, Kokoro audio, faster-whisper pronunciation checks, frame QC and the 4K render.
- Param: standing GATE P approval for the series; host name and credit line.

## What is understood, and what is still open

- The project's own Python was never run for this video (the auto-mode permission check blocked it). Results are cited as repo-reported; re-running them is still open.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
