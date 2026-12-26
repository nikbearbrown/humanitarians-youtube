# 2026-12-25 - Finding why the agent misses debt outside AI companies

**Project:** Mycroft - AI Debt Tracker

**Project manager:** Durga Sai Tanmay Sangam

**Fellow:** Om Mali

**Week covered:** 2026-12-21 - 2026-12-27 · **Report date:** 2026-12-25

**Slides:** [slides.html](./slides.html)

**Report:** [report.md](./report.md)

**Video:** [Mycroft_OmMali_25_12_2026.mp4](https://drive.google.com/drive/u/1/folders/1ueu5Fy9flEOYmzNXVpHvwfMPR76A4LKv)

**Process log:** [FRICTIONAL.md](./FRICTIONAL.md)

## Result

The AI Debt Tracker is an AI agent, run entirely on a laptop, that reads companies' public
filings to keep an up to date record of every bond and loan owed by 25 AI-sector companies, and
is graded against the debt each company later reports officially.

This is the first week of a six-week extension (weeks 11 to 16). The tracker trails a simple
baseline on the 75 companies outside AI, and there was no practice data to work on them without
using the final test. This week built that practice data, measured the tracker on it, and sorted
every miss by cause.

- **The plan is extended by six weeks**, to 31 January 2027 (my decision, 2026-12-25).
- **Practice data for the other 75 companies:** 300 cases from earlier quarters (September 2024
  to June 2025). No final-test quarter is used.
- **The tracker, unchanged, on all 300:** 300 of 300 ran, 0 crashes, 227 minutes. It found 77.2%
  of bonds against 93.8% for copying last quarter forward (−16.6 points, 95% interval −21.7 to
  −12.2). Both list about 92% correct bonds, so the gap is in bonds missed.
- **Why it misses:** 621 bonds the company already owed never reach the starting record. In 343
  of them the tracker read rows but filed them as the wrong kind (for example Devon's "5.25% due
  September 15, 2024" kept as "other"). That is fixable in code.
- **Hertz's car-financing notes** are listed as bonds in all 4 of its practice quarters, not only
  in the one case found in week 9. No other company has this problem.
- **Also this week:** a quarterly note on the AI companies' debt, with every number checked back
  by code; and the daily job now keeps running when another copy of the model on the machine
  lacks the project's model.
- **The week's gate is cleared.** I set the week's plan, delegated parts of the work to Claude
  Code, reviewed everything it did, chose next week's fixes and cleared the gate (2026-12-25).

## What I did

- **Extended the project by six weeks** and set the plan for weeks 11 to 16
  ([DESIGN.md §11.1](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/DESIGN.md),
  [RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L437)).
- **Reviewed the quarterly note** (`docs/notes/2026-Q3.md`) and found it clear
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L432)).
- **Had the daily job fixed** after it failed on 19 and 20 December
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L419)).
- **Had the practice set built and the tracker run and graded on it**
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L442)).
- **Reviewed the practice-set report** (`docs/gen_dev.md`) and found it good, **chose the three
  fixes for week 12** and **cleared the gate (2026-12-25)**
  ([manifests/week11_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week11_gate.json),
  [RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L451)):
  - keep rows that name a coupon or notes and a due year as bonds;
  - leave out securitisation notes (like Hertz's) wherever the starting record is read;
  - then work on the remaining misses in the starting record.

Claude Code wrote the code, ran the jobs and drafted the records to this plan; I reviewed all of it.

## Links to the work

All on the `feature/ai-debt-tracker` branch of the project repository.

- **The week's full change:** [diff from week 10 (commit d98c7bf) to this week](https://github.com/nikbearbrown/mycroft/compare/d98c7bf...feature/ai-debt-tracker)
- **Practice-set report:** [docs/gen_dev.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/gen_dev.md) - the result
  ([line 9](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/gen_dev.md#L9)), the misses by cause
  ([line 33](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/gen_dev.md#L33)), Hertz
  ([line 51](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/gen_dev.md#L51))
- **Quarterly note:** [docs/notes/2026-Q3.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/notes/2026-Q3.md)
- **Code:** the practice set, run and grading in [scripts/run_week11.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/run_week11.py);
  the note in [scripts/quarterly_note.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/quarterly_note.py); the daily job in
  [scripts/live_daily.ps1](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/live_daily.ps1)
- **Practice cases:** [manifests/gen_dev.csv](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/gen_dev.csv)
- **The extension plan:** [DESIGN.md §11.1](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/DESIGN.md)

## Files

```
slides.html            the slides for this week
report.md              the week's report: results, decisions, review, what is left
narration_script.md    the 2-3 minute script, with notes and where every number comes from
adt-w11-practice.*     practice cases before and after this week; the new ones highlighted
adt-w11-result.*       share of bonds found on the practice set: the tracker against copying forward
adt-w11-misses.*       the 621 starting-record misses by cause; the wrong-kind causes highlighted
adt-w11-week.*         what the week delivered; next week's fixes highlighted
FRICTIONAL.md          the process log for the week
```
