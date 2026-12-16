# FRICTIONAL - Same Problem, Same Answer (Physics Engine, 9 of 12)

**Built 2026-10-31, submitted 2026-11-02.** Written from the build record in this folder (BUILD-LOG.md, SOURCES.md, PEDAGOGY.md, beat_sheet.json). Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Routing and determinism. Aim (PEDAGOGY.md): given an A.I. answer, the viewer asks which method it chose and why (`engine/README.md` V2, `pipeline.py` `solve_physics_problem()`, `parse.py`).

## Where it resisted, and what was done next

- 6 of 11 beats timed out on the first render ("Timed out … while trying to connect to the browser"): the laptop was overloaded, not a scene bug. Re-ran; finished beats were skipped and the 6 rendered cleanly.
- Deliberately not claimed: the engine is not deterministic end to end, because parsing uses a model and can vary. B06 says so.

## What Claude contributed, and what Param decided

- Claude: source reading at the pinned commit, beat sheet, PEDAGOGY.md, SOURCES.md, Remotion scenes, Kokoro audio, faster-whisper pronunciation checks, frame QC and the 4K render.
- Param: standing GATE P approval for the series; host name and credit line.

## What is understood, and what is still open

- The project's own Python was never run for this video (the auto-mode permission check blocked it). Results are cited as repo-reported; re-running them is still open.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
