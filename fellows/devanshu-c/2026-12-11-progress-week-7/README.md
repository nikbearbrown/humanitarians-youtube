# Progress Week 7

**Project:** Verifier Frontier (vertical: Intelligence Measurement)
**Project Manager:** Shilpa V., under Dhruv and Dev supervision
**Week covered:** Friday 2026-12-11 to Thursday 2026-12-17
**Status:** written on 2026-12-17. Part 5 is frozen and its runs are in progress; no Part 5 outcome is reported.
**Reviewer who merges pull requests:** Dhruv

## What I worked on

Finishing Part 4 (experiments C, F, T and Z) and starting Part 5, which follows up the most surprising Part 4 result.

## What I completed

- 2026-12-12 and 2026-12-13: the Part 4 runs finished (2,112 runs, all with integrity ok). I ran the frozen analysis once, and a separate reviewer reimplemented it from the raw files without reading my code. Every decision number matched. All results are for small learners on exact-answer tasks.
  - C (budget): a checker that accepts 20 percent of wrong answers never catches up with an exact one. It reaches at most 0.49 of the exact checker's gain at any budget up to 4 times the reference.
  - F (surface): purity and yield predict a checker's usefulness about as well as its error rates (RMSE 0.083 and 0.071, against 0.238 with no checker information). No difference resolved.
  - T (timing): noise in rounds 1 to 3 costs far more than the same noise in rounds 4 to 6 (0.47 against 0.77 of the exact checker's gain; difference -0.305, 95 percent interval -0.351 to -0.258).
  - Z (scale): not concluded, because the larger learner started too strong to show learning.
- 2026-12-13: wrote `X_REPORT.md` with every deviation disclosed (the pause clock fault, one cut-off run). The Part 4 plan and analysis pull request (#45) was merged by the reviewer.
- 2026-12-17: opened pull request #55 with the Part 4 results, the independent check and the report.
- 2026-12-17: designed Part 5 (`METHOD_Y.md`). Experiment M asks why early noise costs more: because the wrong examples stay in training longer, or because wrong data does lasting harm when the learner is weak. It changes what the learner trains on (keep everything, keep one round only, audit once with the exact checker, filter as data arrives) while the checkers stay fixed. Experiment Z2 retries the scale question with a larger learner whose head start is shortened, chosen from exact-checker pilots.
- 2026-12-17: an independent audit of the first draft found 12 blocking problems. The two most important: an audit alone could not separate lasting damage from examples lost to the checker, so I added a filter arm; and the scale test would have failed again (the larger learner saturates ADD at any head start), so the pilot rule now removes a saturating domain before the freeze and the test uses a checker that accepts nothing as a floor. All 12 were fixed before the freeze.
- 2026-12-17: pilots (exact checker and a checker that accepts nothing, spare seeds only) showed that the larger learner's gains come almost entirely from further training on its warm-start examples: a checker that accepts nothing gained almost as much as the exact checker. By the rule written before the freeze, the scale experiment was dropped, and its compute went to experiment M (30 seeds, and the same "accepts nothing" control for the small learner).
- 2026-12-17: a code review of the analysis against the pre-registration found that the runner and the analysis named the experiment arms differently, which would have made every result "not concluded". Fixed, with a test that keeps the two in step. The analysis passes 139 synthetic-data tests. I froze the pre-registration (`METHOD_Y.md` 1.0) and committed it before the first registered run.

## Running now

Part 5 runs for experiment M (810 runs), sharded in the background. No outcome is reported here.

## Evidence

All items are in the team repository (Nenyax-AI/team-work, private; the project manager has access).

- Part 4 results, report and independent check: pull request #55; files `X_REPORT.md`, `signoff_x.md`.
- Part 4 plan, pre-registration and analysis: pull request #45 (merged 2026-12-13).
- Part 5 pre-registration and code: `METHOD_Y.md`, `scripts/run_y.py`, `scripts/train_p5.py`, `scripts/analyze_y.py`, `scripts/test_analyze_y.py`; dated entries in `WORK_PROGRESS.md` for 2026-12-13 and 2026-12-17.

## Hours

A dated hour record will be added in a follow-up commit.

## Videos

The links will be added in a follow-up commit.

## Slides

No deck saved for this week yet. It will be added as `slides.html` in a follow-up commit if one was presented.

## What was not done

- No Part 5 result exists yet.
- The plain-language guide to the results was not written.

## Frictional log

See [FRICTIONAL.md](FRICTIONAL.md).
