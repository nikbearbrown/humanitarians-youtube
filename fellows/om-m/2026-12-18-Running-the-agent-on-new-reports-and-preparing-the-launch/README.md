# 2026-12-18 - Running the agent on new reports and preparing the launch

**Project:** Mycroft - AI Debt Tracker

**Project manager:** Durga Sai Tanmay Sangam

**Fellow:** Om Mali

**Week covered:** 2026-12-14 - 2026-12-20 · **Report date:** 2026-12-18

**Slides:** [slides.html](./slides.html)

**Report:** [report.md](./report.md)

**Video:** [Mycroft_OmMali_18_12_2026.mp4](https://drive.google.com/drive/u/1/folders/1ueu5Fy9flEOYmzNXVpHvwfMPR76A4LKv)

**Process log:** [FRICTIONAL.md](./FRICTIONAL.md)

## Result

The AI Debt Tracker is an AI agent, run entirely on a laptop, that reads companies' public
filings to keep an up to date record of every bond and loan owed by 25 AI-sector companies, and
is graded against the debt each company later reports officially.

This is the last week of the plan. The tracker now runs every morning on new filings, exactly as
frozen last week, and grades itself when the official report arrives. I also froze the format
other agents read and wrote the launch documents.

- **On reports nobody had seen** (the quarter ending September 2026, 99 companies, replayed at the
  moment each report was filed): 99 of 99 ran, 0 crashes, 73.3 minutes. 91 are graded so far; 8
  filed in December wait for the December answer data.
- **Same picture as the test.** Over all 91 it found 81.4% of bonds, against 95.7% for copying
  last quarter forward (−13.1 points, 95% interval −21.8 to −5.6) and 98.9% for a simple text
  pattern reader.
- **On the 25 AI companies it is ahead of copying forward:** 99.0% against 89.7% (+9.3 points,
  +0.0 to +20.3, only 9 quarters graded bond by bond), and it caught 10 of 10 new bonds. On the
  other companies it is still 16.0 points behind.
- **The daily job runs by itself.** The first run (2026-12-18) covered all 25 AI companies in 19
  minutes with 0 crashes. Its 25 records predict the quarter ending 31 December; they are graded
  when those reports arrive, from February 2027.
- **Ready for others to use.** The output format (signal contract 1.0) is frozen and every live
  record passes it. A demo on AMD (four new bonds in August 2026, all caught; copying forward
  caught none of them) re-runs from an empty folder in about two minutes with the same result.
- **The week's gate is cleared.** I set the week's plan, delegated parts of the work to Claude
  Code, reviewed everything it did, made the week's decisions and cleared the gate (2026-12-18).

## What I did

- **Set the week's plan and its check** from the project design
  ([DESIGN.md §11, week 10](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/DESIGN.md)): live mode on new reports, graded
  automatically; a demo someone else can run from the README; the launch documents; and contract
  1.0.
- **Brought the answer data up to date** with the SEC's October and November 2026 notes data; last
  week's test grades came out byte-identical with it
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L379)).
- **Ran version 2, unchanged, on the September 2026 quarter and on today's filings**, and graded it
  beside both baselines
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L385)).
- **Reviewed the live results, the findings and the demo** (`docs/live.md`, `docs/findings.md`,
  `docs/demo.md`) on 2026-12-18 and made three decisions
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L397)):
  - **Signal contract 1.0 is frozen as proposed:** the week 7 draft's rules, only the version
    changed.
  - **The September quarter replay counts as the first live episodes graded automatically,**
    recorded as a replay. The first grade of a record made before its report existed is carried
    to the daily runs.
  - **The demo check is met** by the fresh run from an empty data folder, following the README.
- **Cleared the gate (2026-12-18)**
  ([manifests/week10_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week10_gate.json),
  [RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L397)).
- **Scheduled the daily job** for 9:00 every morning, and tested it by hand and through the
  scheduler ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L405)).

Claude Code wrote the code, ran the jobs and drafted the records to this plan; I reviewed all of it.

## Links to the work

All on the `feature/ai-debt-tracker` branch of the project repository.

- **The week's full change:** [diff from week 9 (commit 1636694) to this week](https://github.com/nikbearbrown/mycroft/compare/1636694...feature/ai-debt-tracker)
- **Live result:** [docs/live.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/live.md) - the replay results
  ([line 15](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/live.md#L15)), the reports still awaited
  ([line 52](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/live.md#L52)), the daily runs
  ([line 65](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/live.md#L65))
- **Launch documents:** [proposal.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/proposal.md),
  [system_architecture.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/system_architecture.md),
  [data_architecture.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/data_architecture.md),
  [docs/findings.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/findings.md),
  [docs/demo.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/demo.md)
- **Code:** live mode in [scripts/live.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/live.py); grading in
  [scripts/live_report.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/live_report.py); the demo in
  [scripts/demo.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/demo.py); the daily job in
  [scripts/live_daily.ps1](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/live_daily.ps1)
- **Contract 1.0:** [contracts/signals_1.0.schema.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/contracts/signals_1.0.schema.json)
- **How to run it:** the *Run it yourself* section of the [README](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/README.md)

## Files

```
slides.html            the slides for this week
report.md              the week's report: results, decisions, review, what is left
narration_script.md    the 2-3 minute script, with notes and where every number comes from
adt-w10-live.*         how the tracker runs each day; grading when the report arrives highlighted
adt-w10-replay.*       the September 2026 quarter: all companies and the AI companies, against both baselines
adt-w10-amd.*          the AMD demo: 8 bonds, the tracker against copying forward
adt-w10-launch.*       what the week delivered; the gap outside AI highlighted
FRICTIONAL.md          the process log for the week
```
