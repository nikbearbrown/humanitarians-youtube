# PEDAGOGY — Gate P

*An Agent That Cannot Have a Hunch* · Friday 2026-11-06 · weekly work track

## The one idea

A diagnosis is only checkable if every recommendation cites a source that was actually retrieved.

## PROOF criteria

- **Framework before example.** B01 states what makes operational advice checkable (names its signal, names its source, fails loudly) before any run output appears.
- **Worked example is real printed output.** B05 and B06 are the real fixtures: six scenarios each declaring their expected runbook up front, six runbooks on disk, and a suite of 20 tests that passes in 0.03s with no cluster and no API key. Captured in SOURCES.md.
- **Falsifiability beat.** B07 puts benchmark.py's own docstring on screen: it measures agent_seconds, root_cause_hit and grounded, and explicitly does NOT measure a human SRE's triage time, because no such study was run. B09 names the limit that cannot be engineered away: a wrong runbook is cited perfectly.
- **Active task.** BHTF asks the viewer to make any assistant name the document behind a piece of operational advice, then open it.

## ACTUAL-CODE LAW

B04 is the scoring rule from benchmark/benchmark.py, verbatim, badge set to python. The rule shown is the rule that runs: a correct answer with no citation scores as a failure.

## Honesty

The verdict card carries the grounding limit as its last line. The video never claims a speed-up over a human, because the benchmark explicitly refuses to.

## Numbering and standalone

No episode or week number is spoken or shown. No back-reference to any earlier video.

## Verdict

- Plan: APPROVED — 13 beats, framework first, real run, named limit, viewer task.
- Narration: APPROVED — intro line verbatim, no em dashes, no numbering, no back-references.

> VERDICT: PASS
