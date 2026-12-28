# FRICTIONAL - Who Does the Math (Physics Engine, 1 of 12)

**Built 2026-10-30, submitted 2026-11-02.** Written from the build record in this folder (BUILD-LOG.md, SOURCES.md, PEDAGOGY.md, beat_sheet.json). Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- First video of the series. Aim (PEDAGOGY.md): given a chatbot answer to a physics question, the viewer can say which of the three questions it fails. Source pinned to `jashshah127/humanitariansai@2dc4aa4` (the separate `jashshah127/physics-engine` repo is empty). 11 beats, Kokoro `af_bella`, 251.9 s.

## Where it resisted, and what was done next

- Kokoro voiced the house spelling "A I" as "eye" (whisper heard "the kind of eye behind a chatbot"). Switched to `A.I.` in B00, B01, B04, B07 and regenerated those four.
- The source disagreed with itself: `EVALUATION.md` says Vibrations and Waves has zero cards, `COVERAGE.md` at the same commit says eight. B06 uses the rigid-body ratio (180 problems : 1 card) instead.
- The first visual QC pass found 8 beats with wrong frames even though every render succeeded: a strike-through crossing the wrong element (B02), dead canvas and a truncated route name (B04), a line touching a card (B07), an orphaned "MADAN" in the credit (B09), and content clustered high (B01, B03, B05, B06). All fixed and re-rendered.
- The repo's Python could not be run; the pulley math was re-derived by hand.

## What Claude contributed, and what Param decided

- Claude: source reading at the pinned commit, beat sheet, PEDAGOGY.md, SOURCES.md, Remotion scenes, Kokoro audio, faster-whisper pronunciation checks, frame QC and the 4K render.
- Param: signed GATE P (the pedagogy gate) before audio; supplied the host name and the credit line "Video by Param Madan · Engine by Jash Shah, Harsh Gujarati, Atharva & Param Madan".

## What is understood, and what is still open

- Frame QC has to be done by eye at p≈0.5 and p≈0.93: a successful render says nothing about layout.
- The project's own Python was never run for this video (the auto-mode permission check blocked it). Results are cited as repo-reported; re-running them is still open.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
