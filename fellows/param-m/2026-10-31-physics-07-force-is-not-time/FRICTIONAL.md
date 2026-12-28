# FRICTIONAL - Force Is Not Time (Physics Engine, 7 of 12)

**Built 2026-10-31, submitted 2026-11-02.** Written from the build record in this folder (BUILD-LOG.md, SOURCES.md, PEDAGOGY.md, beat_sheet.json). Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Unit checking: why a force can't be passed where a time is expected (`engine/units.py`, `variable_glossary.py`, `eval/ci_check.py`, `PHASE1.md`).

## Where it resisted, and what was done next

- Preview QC, three fixes: "The check" wrapping in the B00B tile, "sympy.physics.units" overflowing its B06 card, B05 quote orphaning "trigger.".
- `PHASE2.md` says a Celsius temperature pushes Carnot efficiency outside (0, 1); with typical values it doesn't, so the video doesn't repeat the claim.

## What Claude contributed, and what Param decided

- Claude: source reading at the pinned commit, beat sheet, PEDAGOGY.md, SOURCES.md, Remotion scenes, Kokoro audio, faster-whisper pronunciation checks, frame QC and the 4K render.
- Param: standing GATE P approval for the series; host name and credit line.

## What is understood, and what is still open

- The project's own Python was never run for this video (the auto-mode permission check blocked it). Results are cited as repo-reported; re-running them is still open.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
