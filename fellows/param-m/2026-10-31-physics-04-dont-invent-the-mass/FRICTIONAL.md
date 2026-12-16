# FRICTIONAL - Don't Invent the Mass (Physics Engine, 4 of 12)

**Built 2026-10-31, submitted 2026-11-02.** Written from the build record in this folder (BUILD-LOG.md, SOURCES.md, PEDAGOGY.md, beat_sheet.json). Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Why the engine must not invent values (like a mass) the problem never gave. Every figure ledgered in SOURCES.md and hand-checked where arithmetic is involved.

## Where it resisted, and what was done next

- Preview QC caught three layout faults before the 4K render: B01 flow row overflowing both edges, B04 strip orphaning "is wrong.", B02 "Before the fix" label wrapping.
- The docs disagree with each other: `PHASE2.md`'s status table still lists the invented-values bug as known, while its "Symbolic input mode" section says fixed and shows output. The video follows the section with evidence.
- The repo's Python could not be run; the pulley formula hand-checked against MECH-003.

## What Claude contributed, and what Param decided

- Claude: source reading at the pinned commit, beat sheet, PEDAGOGY.md, SOURCES.md, Remotion scenes, Kokoro audio, faster-whisper pronunciation checks, frame QC and the 4K render.
- Param: standing GATE P approval for the series; host name and credit line.

## What is understood, and what is still open

- The project's own Python was never run for this video (the auto-mode permission check blocked it). Results are cited as repo-reported; re-running them is still open.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
