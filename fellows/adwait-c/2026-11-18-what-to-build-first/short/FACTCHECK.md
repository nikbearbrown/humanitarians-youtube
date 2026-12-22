# FACTCHECK — "What to Build First"

Source of truth is `first.py`, which ships in this folder, and one real run of it captured in
`SOURCES.md`. No dependencies.

| # | Claim (beat) | Verdict | Basis |
|---|---|---|---|
| 1 | "Zero of four ready today" (B05) | **ACCURATE** | Live run: `tasks ready for an agent today: 0 of 4`. |
| 2 | Per-task first build and missing counts (B05) | **ACCURATE** | Live run, column for column. |
| 3 | "Each fails at a different gate" (B05) | **PARTLY — stated carefully** | Three distinct first-gates appear across four tasks: escalation policy, evaluator (twice), measured run. The narration says each needs a different thing first; two tasks in fact share "an evaluator". Treated as the weaker claim on screen, which is that the first thing differs by task. |
| 4 | "None of the five things to build is the agent" (B06, BVDT) | **ACCURATE** | `GATES` lists evaluator, retrieval with citations, escalation policy, trace schema, measured run. |
| 5 | The four components that each refuse something (B07) | **ACCURATE** | Each is documented in its own reel: validation.py refuses to compute, the engine refuses to approve, the distribution gate refuses to release, agent.py refuses to conclude. |
| 6 | **The five gates and their order** | **ASSUMPTION, stated on screen** | Chosen by the author. B08 says so and invites disagreement; the verdict card repeats it as its last line. |
| 7 | **The four task scorings** | **ASSUMPTION, authored** | The boolean properties in `TASKS` are the author's assessment of typical projects, not a survey. |
| 8 | "Capability arrives for free, judgement does not" (B01) | **EDITORIAL** | An argument about where engineering effort now goes, phrased as one. |

## Correction noted during fact-check

Row 3: an early narration draft implied all four tasks fail at four different gates. The run
shows three distinct gates across four tasks. The shipped narration says only that each needs
a different thing first and the screen shows the real per-task results, including the repeat.

## What this video does not claim

- No empirical study underlies the gates or the task scorings. The video defends only that
  some ordering question exists and is usually skipped, and says so in the limit beat.
