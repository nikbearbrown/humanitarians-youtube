# 2027-01-01 - Fixing how the agent reads existing company debt

**Project:** Mycroft - AI Debt Tracker

**Project manager:** Durga Sai Tanmay Sangam

**Fellow:** Om Mali

**Week covered:** 2026-12-28 - 2027-01-03 · **Report date:** 2027-01-01

**Slides:** [slides.html](./slides.html)

**Report:** [report.md](./report.md)

**Video:** [Mycroft_OmMali_01_01_2027.mp4](https://drive.google.com/drive/u/1/folders/1ueu5Fy9flEOYmzNXVpHvwfMPR76A4LKv)

**Process log:** [FRICTIONAL.md](./FRICTIONAL.md)

## Result

The AI Debt Tracker is an AI agent, run entirely on a laptop, that reads companies' public
filings to keep an up to date record of every bond and loan owed by 25 AI-sector companies, and
is graded against the debt each company later reports officially.

This is the second week of the six-week extension. Last week showed that most misses outside AI
happen when the agent reads the debt a company already owes: real bonds filed as the wrong kind.
This week fixed that reading, measured the fixes on practice data only, and froze the new version
(version 3) for one test next week.

- **The daily job is protected.** It now runs version 2 from a locked copy outside the project
  (53 of 53 files match version 2's fingerprints), so this week's code changes cannot stop it.
- **Three fixes** to how the starting debt is read: rows that clearly name a bond are kept as bonds
  (Devon's "5.25% due September 15, 2024" had been saved as "other"); Hertz's car-financing notes
  are not bonds; due dates in their own column are read when the heading does not line up.
- **A fair comparison:** every starting report was re-read with the new code, reusing the model's
  saved answers (471 reports, the model asked again 0 times), so only the code can explain a change.
- **Outside AI (75 companies):** version 3 finds 87.2% of bonds against 77.2% for version 2 (+9.9
  points, 95% interval +6.7 to +13.5), with the same precision. It is still 6.7 points behind copying
  last quarter forward (93.8%).
- **Misses in the starting debt** fell from 621 to 345; Hertz's car-financing notes no longer appear
  as bonds (4 cases to 0).
- **AI companies (25):** no change in bonds found (96.2%); one extra wrong bond for Core Scientific.
- **One fix went too far** in its first version (Core Scientific's loans read as bonds); it was
  caught on the practice data and narrowed. All three tries are kept in the records.
- **The week's gate is cleared.** I set the week's plan, delegated parts of the work to Claude
  Code, reviewed everything it did, approved freezing version 3 and cleared the gate (2027-01-01).

## What I did

- **Chose the week's three fixes** on 2026-12-25 from last week's sorted misses
  ([manifests/week11_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week11_gate.json)).
- **Had the daily job moved to a locked copy of version 2** before any code changed
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L461)).
- **Had the fixes built, run and graded on practice data only**, and checked the side effects
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L467)).
- **Reviewed the results** (`docs/v3_dev.md`) and found them good, **approved freezing version 3**
  and **cleared the gate (2027-01-01)**
  ([manifests/week12_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week12_gate.json),
  [RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L477)).

Claude Code wrote the code, ran the jobs and drafted the records to this plan; I reviewed all of it.

## Links to the work

All on the `feature/ai-debt-tracker` branch of the project repository.

- **The week's full change:** [diff from week 11 (commit c79e72d) to this week](https://github.com/nikbearbrown/mycroft/compare/c79e72d...feature/ai-debt-tracker)
- **Results report:** [docs/v3_dev.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v3_dev.md) - the practice set
  ([line 7](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v3_dev.md#L7)), the starting-debt misses
  ([line 25](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v3_dev.md#L25)), the AI companies
  ([line 56](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v3_dev.md#L56))
- **Code:** the fixes in [src/ai_debt_tracker/graph/nodes/opening.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/src/ai_debt_tracker/graph/nodes/opening.py);
  the re-reading, runs, grading and freeze in [scripts/run_week12.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/run_week12.py);
  the locked copy in [scripts/v2_copy.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/v2_copy.py) and
  [scripts/live_daily.ps1](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/live_daily.ps1)
- **Tests:** [tests/test_opening_v3.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/tests/test_opening_v3.py)
- **The freeze:** [manifests/v3_freeze.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/v3_freeze.json)

## Files

```
slides.html            the slides for this week
report.md              the week's report: results, decisions, review, what is left
narration_script.md    the 2-3 minute script, with notes and where every number comes from
adt-w12-fixes.*        the three fixes to how the starting debt is read
adt-w12-result.*       share of bonds found on the practice set: copy-forward, version 3, version 2
adt-w12-misses.*       misses in the starting debt before and after the fixes
adt-w12-week.*         what the week delivered; next week's test highlighted
FRICTIONAL.md          the process log for the week
```
