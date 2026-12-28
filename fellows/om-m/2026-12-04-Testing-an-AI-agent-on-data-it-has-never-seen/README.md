# 2026-12-04 - Testing an AI agent on data it has never seen

**Project:** Mycroft - AI Debt Tracker

**Project manager:** Durga Sai Tanmay Sangam

**Fellow:** Om Mali

**Week covered:** 2026-11-30 - 2026-12-06 · **Report date:** 2026-12-05

**Slides:** [slides.html](./slides.html)

**Video:** [Mycroft_OmMali_04_12_2026.mp4](https://drive.google.com/drive/u/1/folders/1ueu5Fy9flEOYmzNXVpHvwfMPR76A4LKv)

**Process log:** [FRICTIONAL.md](./FRICTIONAL.md)

## Result

The AI Debt Tracker is an AI agent, run entirely on a laptop, that reads companies' public
filings to keep an up to date record of every bond and loan owed by 25 AI-sector companies, and
is graded against the debt each company later reports officially.

This week I froze the agent and tested it, once, on 400 company-quarters it had never seen.

- **The run.** 400 of 400 quarters, 0 crashes, 276 minutes. The laptop ran out of memory
  twice; the run resumed from checkpoints, so every quarter still ran exactly once.
- **It lost to the simplest baseline.** It found 73.8% of the bonds. Copying last quarter's
  record forward found 91.6%, and simple text patterns 95.7%. That is 17.8 points behind
  copying forward (95% interval −22.8 to −13.2). About 91% of what it reports is real, so it
  misses bonds rather than inventing them.
- **The cause is its starting record.** Given the correct starting record, the same run finds
  95.7%. 483 of the 801 bonds it loses were found without the year they are due (Mastercard:
  all 24 bonds found, none with a year), and bonds are matched on that year.
- **Where it holds.** On the 25 AI companies it was developed on, it is close to the baseline
  (82.9% vs 89.2%, no statistical difference); on 75 other companies it is 20.6 points behind.
- **What does not help.** Follow-up investigators add 0.1 points, reading exhibits 0.4; running
  four companies at once is only 1.11× faster on one GPU.
- **The week's gate is cleared.** I set and approved the week's plan and delegated parts of the
  work to Claude Code. I reviewed the week's outputs manually and cleared the gate
  (recorded 2026-12-05). Version 1 is not tagged yet.

## What I did

- **Set the week's plan and its check** from the project design
  ([DESIGN.md §11, week 8](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/DESIGN.md)): run the frozen agent once on the 400 held-back
  quarters, run the baselines and the ablations, and produce a complete results table with
  intervals and a cost table.
- **Monitored the run and kept it valid.** The system stopped the run for low memory twice,
  after 34 and after 81 quarters. A fresh restart would have broken the rule that the test data
  is run only once, so I had it resumed from its checkpoints each time (finished quarters
  skipped, unfinished ones continued). Before the third session I closed other programs to free
  memory. The run then finished all 400 quarters with 0 crashes, in three sessions of
  47, 43 and 185 minutes. Evidence: the `run v1 4`, `run v1 2` and `run v1 3` commands in the
  [RUN_LOG entry for 2026-12-04](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L197), and the session count in
  [docs/test_results.md, "What ran"](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/test_results.md#L7).
- **Approved rebuilding B1 and B2 as full quarterly records** (the starting record, then every
  filing the agent kept, read by text patterns or by one model call), so every method is graded
  the same way ([scripts/run_week8.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/run_week8.py#L249)).
- **Reviewed the runs during the week**, and **reviewed the results** in [docs/test_results.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/test_results.md): the results
  table, the paired differences, the diagnosis of where the agent loses bonds, and the cost table.
  My checks on 2026-12-05 ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L243)):
  - **Freeze check:** 48 frozen files, 0 changed.
  - **Opening records:** AMD's bonds carry their due years in the label ("4.212% Senior Notes
    Due 2026"), and the due-year field is filled. Mastercard's bonds have a year filled in, but the
    labels give only a year and the currency of the notes ("2024 USD Notes", "2022 EUR Notes"),
    not a due date. That does not match the report's description of Mastercard (24 bonds with no
    year), so I logged it as an open question for week 9.
  - **Rejected record:** Goodyear's 2025-09-30 record fails the signal check with total debt of
    -$1m. The record shows the totals but not why they went below zero; the cause given in the
    report (wrong opening balance-sheet lines, then repayments taken past zero) is a reading.
- **Cleared the gate (2026-12-05)** with the result reported as it is: the agent below the
  simplest baseline, two runs (B2 and A2) on the 25 AI companies only, and A5 not run, as the
  design's time rule allows. Record: the
  [RUN_LOG entry for 2026-12-05](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L227). The version 1 git tag is not made yet.

Claude Code wrote the code and ran the jobs to this plan. The gate record written on 2026-12-04,
[manifests/week8_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week8_gate.json), predates my review and is kept
unedited as the record of that day. It says I did not review the runs; that is wrong, and the
[2026-12-05 correction](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L238) in the RUN_LOG records it, along with my
approval of the B1/B2 rebuild.

## Links to the work

All on the `feature/ai-debt-tracker` branch of the project repository.

- **The week's full change:** [diff from week 7 (commit ad075d3) to this week](https://github.com/nikbearbrown/mycroft/compare/ad075d3...feature/ai-debt-tracker)
- **Test result:** [docs/test_results.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/test_results.md) - the results table
  ([line 21](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/test_results.md#L21)), the loss diagnosis
  ([line 80](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/test_results.md#L80)), the cost table ([line 107](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/test_results.md#L107))
- **Code:** [scripts/run_week8.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/run_week8.py) (the runs, with the freeze check before
  each one) and [scripts/week8_report.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/week8_report.py) (grading, intervals, diagnosis)
- **Freeze record:** [manifests/v1_freeze.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/v1_freeze.json) - 48 files, 0 changed
- **Run log:** [logs/RUN_LOG.md, 2026-12-04 run](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L197) and
  [2026-12-05 gate clearance](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L227)
- **Defects found this week:** P69-P71 in [DESIGN.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/DESIGN.md)

## Files

```
slides.html            the slides for this week
narration_script.md    the 2-3 minute script, with notes and where every number comes from
description.txt        the video description
adt-w8-once.*          the run: 400 of 400, 0 crashes, three sessions, the signal contract
adt-w8-results.*       v1 against B1 and B0 on recall, and the paired difference
adt-w8-where.*         the 801 bonds v1 loses, by cause; Mastercard's bonds without a year
adt-w8-groups.*        the AI-25 against the other 75 companies; what does not help
FRICTIONAL.md          the process log for the week
```
