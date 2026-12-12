# PEDAGOGY — Gate P

*Watching an Agent in Production* · Friday 2026-11-06 · Agentic AI track

## The one idea

A trace is the set of questions you will be able to ask later, chosen before the incident.

## PROOF criteria

- **Framework before example.** B01 defines a trace as a set of answerable questions rather than a record of events, and B02 fixes the five questions, before any trace is shown.
- **Worked example is real printed output.** B05 and B06 are a real run of trace.py, which ships in this folder and is seeded so it reproduces exactly: the usual log answers 0 of 5 questions, seven recorded fields answer 4 of 5, slowest step 1 at 880ms, failure at step 4, final context 3240 tokens.
- **Falsifiability beat.** B07 is the question neither schema answers, because no field exists for it. It is shown as a NO in both columns, and the narration states you cannot instrument the past. B09 adds that a recorded reason is the model's testimony, not an observed cause.
- **Active task.** BHTF asks the viewer to take their agent's last bad answer, write the question they wanted to ask, and check whether the field exists.

## ACTUAL-CODE LAW

B04 is the branch from trace.py that is the entire difference between the two schemas, verbatim, badge set to python. trace.py has no dependencies.

## Honesty

The limit beat concedes that logging a reason captures a claim rather than a mechanism, which weakens the richest field in the schema.

## Numbering and standalone

No episode or week number is spoken or shown. No back-reference to any earlier video.

## Verdict

- Plan: APPROVED — 13 beats, framework first, real run, named limit, viewer task.
- Narration: APPROVED — intro line verbatim, no em dashes, no numbering, no back-references.

> VERDICT: PASS
