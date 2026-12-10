# FRICTIONAL - Hints, Not Answers (Physics Engine, 11 of 12)

**Built 2026-10-31, submitted 2026-11-02.** Written from the build record in this folder (BUILD-LOG.md, SOURCES.md, PEDAGOGY.md, beat_sheet.json). Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Tutor mode: giving hints rather than answers (the tutor-mode and Physics Engine mode code and docs).

## Where it resisted, and what was done next

- "no second A.I. call" made Kokoro insert a sentence break; B05 changed to "no second model call", regenerated and re-checked.
- 5 beats timed out under background-QoS throttling overnight. Added `--timeout=300000` to the Remotion render call and re-ran the missing beats.
- Deliberately not claimed: no student has used tutor mode yet. B06 says so.

## What Claude contributed, and what Param decided

- Claude: source reading at the pinned commit, beat sheet, PEDAGOGY.md, SOURCES.md, Remotion scenes, Kokoro audio, faster-whisper pronunciation checks, frame QC and the 4K render.
- Param: standing GATE P approval for the series; host name and credit line.

## What is understood, and what is still open

- Tutor mode has not been tried with real students.
- YouTube upload is still pending (the channel hit its daily upload limit).
- The project's own Python was never run for this video (the auto-mode permission check blocked it). Results are cited as repo-reported; re-running them is still open.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
