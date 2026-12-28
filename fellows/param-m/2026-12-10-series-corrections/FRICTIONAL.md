# FRICTIONAL - Physics Engine series: corrections

**Written 2026-12-10.** Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Re-read the narration of all 12 videos against the engine as it is now (`d56ca20`), expecting a
  few stale counts. The bigger change was that the engine became a live app after the series.

## Where it resisted, and what was done next

- Narration lives in each `beat_sheet.json`; lines were pulled by searching for claims that can
  go stale (deployment, student use, card counts, baseline) rather than re-watching 40 minutes.
- "No student has used it" could not be checked either way from the repo. It is listed as
  unknown instead of being called false.
- My local copy of the engine repo was shallow, so the first card count came from the wrong
  history; fetched the full history and recounted from `engine/formula_kb.py` itself.

## What Claude contributed, and what Param decided

- Claude: pulled the narration lines, checked each against the code and commit history, drafted
  this page.
- Param: reviews this page before it is published. (Publishing corrections beside the videos, rather than re-rendering them, was Claude's proposal.)

## What is understood, and what is still open

- Three videos say the engine isn't deployed; that stopped being true after the series.
- The baseline is still missing, which is what the next pieces of work address.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
