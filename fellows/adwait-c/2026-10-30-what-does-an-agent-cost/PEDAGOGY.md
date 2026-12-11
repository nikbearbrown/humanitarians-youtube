# PEDAGOGY — Gate P

*What Does an Agent Cost?* · Friday 2026-10-30 · Agentic AI track

## The one idea

An agent bill is steps times an accumulating context times retries, not tokens times price.

## PROOF criteria

- **Framework before example.** B01 states the three facts that produce the bill (per-token
  billing, one request per step, a stateless model that re-sends history) before a single
  figure appears. The first real number is B02, and it is deliberately the *wrong* one: the
  estimate everybody makes.
- **Worked example is real printed output.** B05 and B06 are a live run of `cost.py`, which
  ships in this folder. 4.1x at three steps, 11.5x at six, 36.2x at twelve, and 14.7x for six
  steps with one retry. Captured in `SOURCES.md`. Nothing on screen was typed by hand.
- **Falsifiability beat.** B08 names the limit plainly: every figure depends on constants at
  the top of the file, and changing them changes all of them. The claim that survives is the
  shape, because the shape comes from re-sending history rather than from the constants. The
  viewer is told to re-run it with their own numbers.
- **Active task.** BHTF asks the viewer to log step count and retries over twenty real runs of
  an agent they already operate, and compare against the figure they quoted somebody.

## ACTUAL-CODE LAW

B04 is `agent_run` from `cost.py`, verbatim, with the language badge set to python. `cost.py`
has no dependencies and runs with `python3 cost.py`.

## Honesty

The verdict card carries the limit as its last line, and the one counter-intuitive result is
stated rather than buried: changing model moves the unit price and leaves the multiplier alone.

## Numbering and standalone

No episode or week number is spoken or shown. No back-reference to any earlier video.

## Verdict

- Plan: APPROVED — 13 beats, framework first, real run, named limit, viewer task.
- Narration: APPROVED — intro line verbatim, no em dashes, no numbering, no back-references.

> VERDICT: PASS
