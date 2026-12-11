# PEDAGOGY — Gate P

*The Loop That Gathers Evidence* · Wednesday 2026-11-18 · weekly work track

## The one idea

An agent that plans but never computes keeps every figure reproducible without it.

## PROOF criteria

- **Framework before example.** B01 states the plan/compute split and why an agent that calculates cannot be audited, before the loop is shown.
- **Worked example is real printed output.** B02, B05 and B07 are read from agent.py: three read-only tools and no write path, the five fields each trace entry records, and the terminal status string COMPLETED_PENDING_HUMAN_REVIEW.
- **Falsifiability beat.** B09 states that a step budget bounds how long a wrong investigation runs and does nothing about whether the question was worth asking. Termination and a trail are promised; relevance is not.
- **Active task.** BHTF asks the viewer to read their own agent's terminal state and ask who decided that value means success.

## ACTUAL-CODE LAW

B04 is the investigation loop from mycroft_finance_investigator/agent.py, verbatim, badge set to python, including the budget check that raises before the step rather than after.

## Honesty

The verdict ends on the limit. The video also notes the terminal status is the strongest claim the agent makes, which is deliberately weaker than 'done'.

## Numbering and standalone

No episode or week number is spoken or shown. No back-reference to any earlier video.

## Verdict

- Plan: APPROVED — 13 beats, framework first, real run, named limit, viewer task.
- Narration: APPROVED — intro line verbatim, no em dashes, no numbering, no back-references.

> VERDICT: PASS
