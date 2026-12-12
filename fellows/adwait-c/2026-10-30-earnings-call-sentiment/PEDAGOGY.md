# PEDAGOGY — Gate P

*Scores You Can Point At* · Friday 2026-10-30 · weekly work track

## The one idea

A sentiment score is only actionable if it opens into the exact sentences that produced it.

## PROOF criteria

- **Framework before example.** B01 states what has to be attached to a tone number (a readable
  unit, a named speaker, a placed section) before any output appears. The first real figure is
  not shown until B05.
- **Worked example is real printed output.** B05, B06 and B07 are a live run of
  `parse_transcript` over `sample-data/sample-transcript.txt`, captured in `SOURCES.md`.
  4885 characters, 25 chunks, the section and role splits, the chunk-length spread. Nothing on
  screen was typed by hand.
- **Falsifiability beat.** B07 is the failure, from that same run: 4 chunks with no section and
  2 speakers with no role. It is shown as a count, not described. B09 names the limit the tool
  cannot fix at all, that FinBERT reads language and not truth.
- **Active task.** BHTF asks the viewer to take one number off a dashboard they already trust
  and trace it to its inputs.

## ACTUAL-CODE LAW

B04 is `_chunk_paragraph` from `worker/app/text_processing.py`, verbatim, sixteen lines, with
the language badge set to python. The constant on screen (three sentences, or 1200 characters)
is the constant in the file, and the narration calls it a judgement rather than a tuned value.

## Honesty

The verdict card carries three limits, not only capabilities: the boundary rule is a judgement,
six of twenty five chunks were not placed, and tone is not truth.

## Numbering and standalone

No episode or week number is spoken or shown. No back-reference to any earlier video.

## Verdict

- Plan: APPROVED — 13 beats, framework first, real run, named failure, viewer task.
- Narration: APPROVED — intro line verbatim, no em dashes, no numbering, no back-references.

> VERDICT: PASS
