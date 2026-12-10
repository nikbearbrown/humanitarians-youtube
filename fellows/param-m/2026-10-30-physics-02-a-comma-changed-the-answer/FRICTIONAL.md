# FRICTIONAL - A Comma Changed the Answer (Physics Engine, 2 of 12)

**Built 2026-10-30, submitted 2026-11-02.** Written from the build record in this folder (BUILD-LOG.md, SOURCES.md, PEDAGOGY.md, beat_sheet.json). Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Aim (PEDAGOGY.md): shown a chatbot's numeric answer, the viewer asks "calculated or predicted?" and knows the fix. Built on Singh & Strouse 2024, *Tokenization counts* (arXiv:2402.14903), checked against the paper itself. 11 beats, 238.7 s.

## Where it resisted, and what was done next

- A search summary gave GPT-4 as 84.4% → 98.9%; the paper has no such pair (its 98.9% is a formatting-adherence figure). Dropped; only the GPT-3.5 numbers are used.
- Kokoro broke the sentence after "A.I." ("ask the AI. To write…"). B07 reworded to "ask it to write…" and regenerated alone.
- Durations were first registered as estimates for preview stills; updated to round(sec × 30) of the measured audio before render.
- The repo's Python could not be run; MECH-003 a = 1.96 re-derived by hand.

## What Claude contributed, and what Param decided

- Claude: source reading at the pinned commit, beat sheet, PEDAGOGY.md, SOURCES.md, Remotion scenes, Kokoro audio, faster-whisper pronunciation checks, frame QC and the 4K render.
- Param: standing GATE P approval for the series; host name and credit line.

## What is understood, and what is still open

- The project's own Python was never run for this video (the auto-mode permission check blocked it). Results are cited as repo-reported; re-running them is still open.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
