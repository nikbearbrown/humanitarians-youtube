# PEDAGOGY — Gate P

*When the Agent Should Stop and Ask* · Friday 2026-11-13 · Agentic AI track

## The one idea

Escalation belongs to the consequence of the action, never to the model's confidence.

## PROOF criteria

- **Framework before example.** B01 separates confidence (a property of the model, measured at runtime) from danger (a property of the action, decidable in advance) before any table is shown.
- **Worked example is real printed output.** B05 and B06 are a real run of escalate.py, which ships in this folder: across nine actions the two policies disagree on 8, and the confidence rule authorises all three irreversible actions, up to 120,000 people affected.
- **Falsifiability beat.** B08 is unusually direct: the confidence numbers are mine, not measured from any model, and the video says so on screen. The claim defended is structural, that a threshold on self-reported confidence is not a safety boundary.
- **Active task.** BHTF asks the viewer to list their agent's tools with two columns, undoable in five minutes and people affected if wrong, then check which it already does unsupervised.

## ACTUAL-CODE LAW

B04 shows both policy functions from escalate.py, verbatim, badge set to python, so the viewer can see that one reads a confidence score and the other reads nothing from the model.

## Honesty

The limit beat concedes the weakest part of the demonstration (invented confidence values) rather than leaving the viewer to notice it.

## Numbering and standalone

No episode or week number is spoken or shown. No back-reference to any earlier video.

## Verdict

- Plan: APPROVED — 13 beats, framework first, real run, named limit, viewer task.
- Narration: APPROVED — intro line verbatim, no em dashes, no numbering, no back-references.

> VERDICT: PASS
