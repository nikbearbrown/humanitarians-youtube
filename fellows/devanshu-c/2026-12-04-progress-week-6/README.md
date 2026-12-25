# Progress Week 6

**Project:** Verifier Frontier (vertical: Intelligence Measurement)
**Project Manager:** Shilpa V., under Dhruv and Dev supervision
**Week covered:** Friday 2026-12-04 to Thursday 2026-12-10
**Status:** Report written on 2026-12-13 for the week 2026-12-04 to 2026-12-10, late.
**Reviewer who merges pull requests:** Dhruv

## What I am working on

Part 4. Experiment S is merged, so I started a set of experiments tied to decisions a practitioner faces when choosing a checker. The work log has dated entries for 2026-12-07. I plan four experiments:

- C (budget): at an equal number of checks, how much cheaper must a noisier checker be to match an exact one?
- F (surface): do two measurable numbers of a checker, the purity and the yield of what it accepts, predict how useful it is, including for checkers not used to fit the prediction?
- T (timing): does noise in rounds 1 to 3 cost more or less than noise in rounds 4 to 6?
- Z (scale): does the main dose-response survive a larger learner?

## What I completed so far

- Wrote `P4_PLAN.md` (the plan, with the decision each experiment informs and what each result cannot show) and `METHOD_X.md`, one pre-registration for C, F, T and Z.
- Wrote the runner (`scripts/run_x.py`), the analysis (`scripts/analyze_x.py`) and its tests (`scripts/test_analyze_x.py`, 127 synthetic-data tests, all passing at freeze).
- Two independent reviews before any registered data. A design audit of draft 0.1 gave nine blocking findings, all addressed. A review of the analysis code against the text gave five blocking findings, all addressed in draft 0.4.
- Pilots on spare seeds (901 to 904) timed the runs and checked the matching and schedule specs. No pilot result is used in any decision.
- Froze and signed on 2026-12-07 at 14:10:23 UTC. METHOD_X.md 1.0 has sha256 starting b92a287f, and the freeze changed one line (the status line). I confirmed the listed choices in chat (thresholds, a scope of 2,328 runs, a budget of 60 process-hours with a stop line of 72) and signed the hashes of the method text and the analysis script before any registered run.
- Phase A (the exact checker on every registered unit, for both learners) finished: 96 small-learner runs and 36 large-learner runs, all with integrity "ok", 7.5 process-hours. This is a control check on the testbed. It is not an experiment outcome.
- Phase A control check result. With the small learner, all three domains keep room to learn. The exact checker's mean gain over 20 seeds was ADD 0.188, MODADD 0.156, SAT 0.092, with mean final accuracy 0.55, 0.51 and 0.53 (none near saturation). The large learner does not leave room to learn in this testbed: its warm start already reaches 0.85 (ADD) and 0.73 (MODADD) test accuracy. ADD ends at 0.995 (saturated) and SAT gains 0.017 (below the 0.05 floor). Only MODADD passes. The frozen rules need at least 2 domains, so experiment Z is not concluded. The Phase B runs for Z are not being run, which follows the frozen rules.
- W stays parked. I recorded a disclosure: on 2026-12-07 I fetched a snapshot of the EvalPlus leaderboard only to see counts and ranges. I computed no correlation or slope. One model's four pass values appeared in a terminal preview. The snapshot is stale (no model newer than December 2024) and the independent population is likely 35 to 55 families, so W would be underpowered. The data is not committed.

- 2026-12-10, found and fixed a fault in my runner. I had paused the runs with a stop signal, and a run in flight at the pause kept its clock running. Six runs recorded their paused time as run time, the budget check read about 286 process-hours, hit the stop line of 72 and stopped all four shards. I capped each run's counted time at 30 minutes, added a pause switch, disclosed the six affected rows in the work log and restarted. The analysis does not read run time, so no result is affected. The fix is in `scripts/run_x.py`, which is not one of the signed files.
- 2026-12-10, added a "What the data shows so far" section to the progress dashboard with three charts from the project's existing result files (how much learning is kept as a checker gets less accurate, the Experiment S difference against the 20 percent bar, and run progress). Commits 0f50f68 and ce1f4a4 on my branch.
- 2026-12-10, wrote a one-page progress report and a dashboard for the project manager, who had asked for both.

## Result of the Part 4 runs (added 2026-12-13)

The runs finished on 2026-12-13 (2,112 runs, all with integrity ok; the Z experiment runs were not run, as the frozen rules require). I ran the frozen analysis once. A separate reviewer reimplemented it from the raw files and every number matched. All of this concerns small learners on exact-answer tasks.

- C (budget): no break-even. A checker that accepts 20 percent of wrong answers reaches at most 0.49 of the exact checker's gain, at any budget up to 4 times the reference.
- F (surface): no difference resolved. Purity-and-yield and error-rate models predict about equally well on the external test (RMSE 0.083 and 0.071, against 0.238 with no checker information).
- T (timing): noise in rounds 4 to 6 costs less than the same noise in rounds 1 to 3 (0.77 against 0.47 of the exact checker's gain).
- Z (scale): not concluded, because the larger learner leaves no room to learn on this testbed.

The report (`X_REPORT.md`) and the independent check (`signoff_x.md`) are committed in my branch of the private team repository and went to review in pull request #55, opened 2026-12-17. The earlier pull request, which carries the plan, the pre-registration and the analysis code, was merged on 2026-12-13.

## Evidence

All items below are in the private team repository.

- Plan, pre-registration draft, runner, analysis and dashboard section: commit ec99dc9 (2026-12-07). (repository: Nenyax-AI/team-work, private; the project manager has access)
- Freeze and signed hash for METHOD_X 1.0: commit 4f8d725 (2026-12-07). (repository: Nenyax-AI/team-work, private; the project manager has access)
- Phase A control check log entry: commit cc125a9 (2026-12-07), `WORK_PROGRESS.md`. (repository: Nenyax-AI/team-work, private; the project manager has access)
- These three commits are in pull request #45 of the private team repository, opened 2026-12-07 and awaiting review. (repository: Nenyax-AI/team-work, private; the project manager has access)

## Hours

About 20 hours this week, my own estimate. Dated activity in the project files: 2026-12-07 (design freeze, signature, Phase A, control check, pull request), 2026-12-10 (progress report, dashboard, runner fix and restart), 2026-12-12 (restart of the runs and this report). A dated breakdown will be added in a follow-up commit.

## Videos

Videos: the links will be added in a follow-up commit.

## Slides

See [../2026-12-07-weekly-presentation/README.md](../2026-12-07-weekly-presentation/README.md).

## What was not done

- Z is not concluded and its experiment runs were not run.
- W is parked.
- No plain-language guide to the results was written. The report is the only write-up.

## Frictional log

See [FRICTIONAL.md](FRICTIONAL.md).
