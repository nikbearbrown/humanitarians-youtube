# 2026-12-11 - Fixing the agent's mistakes and testing it again

**Project:** Mycroft - AI Debt Tracker

**Project manager:** Durga Sai Tanmay Sangam

**Fellow:** Om Mali

**Week covered:** 2026-12-07 - 2026-12-13 · **Report date:** 2026-12-11

**Slides:** [slides.html](./slides.html)

**Report:** [report.md](./report.md)

**Video:** [Mycroft_OmMali_11_12_2026.mp4](https://drive.google.com/drive/u/1/folders/1ueu5Fy9flEOYmzNXVpHvwfMPR76A4LKv)

**Process log:** [FRICTIONAL.md](./FRICTIONAL.md)

## Result

The AI Debt Tracker is an AI agent, run entirely on a laptop, that reads companies' public
filings to keep an up to date record of every bond and loan owed by 25 AI-sector companies, and
is graded against the debt each company later reports officially.

Last week it lost to the simplest baseline on data it had never seen. This week I fixed what went
wrong, on practice data only, then froze it and tested it once more.

- **Five fixes, found by sorting every mistake by cause.** The one that mattered most: some
  companies (Oracle, Intel) list their bonds one by one only in their annual report, so the agent
  now looks back to it when the quarterly report does not.
- **On practice data:** 96.2% of bonds found, against 85.8% last week and 90.9% for copying last
  quarter forward (+5.3 points, 95% interval +3.0 to +7.9). That is where the fixes were made, so
  it is not the real test.
- **On the 400 unseen quarters, run once:** 79.1% found, up from 73.8% (+5.3 points, +2.3 to
  +9.0). 0 crashes, 30.6 minutes. Precision 89.1% (last week 91.0%).
- **Still not the best.** On the 25 AI companies it is level with copying forward (92.7% vs
  89.2%, no difference shown); on the 75 other companies it is still 16.3 points behind.
- **Seven companies gained bonds and none lost any** (Gilead +74, Carnival +43, Oracle +36,
  Intel +33). The precision cost is mostly Hertz: the agent took its car-fleet financing notes
  from the annual report, which the answer key leaves out. I decided they are out of scope; it is
  logged to fix in the next version.
- **The week's gate is cleared.** I set the week's plan, delegated parts of the work to Claude
  Code, reviewed everything it did, made the week's decisions and cleared the gate (2026-12-11).

## What I did

- **Set the week's plan and its check** from the project design
  ([DESIGN.md §11, week 9](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/DESIGN.md)): sort every failure by cause, fix the top causes
  using practice data only, run the test split once more as version 2, and build the read-only
  signal server.
- **Reviewed the code changes and the practice-data report** ([docs/v2_dev.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_dev.md)) on
  2026-12-10, and made two decisions
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L314)):
  - **A lone year in a bond's name stays unread.** It can be a series year, not a due date
    (Mastercard's "2024 USD Notes", the question I raised last week).
  - **Fix the annual-report look-back now** (P73), in version 2, rather than later.
- **Checked Meta's result against Meta's 2023 annual report** (2026-12-10). The notes the agent
  took were the report's own list, but in one quarter they were listed beside the offerings that
  already hold them ($18.5 bn twice). I decided the look-back should not apply when the latest
  report already lists offerings
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L331)).
- **Tagged version 1, committed the week's work, and approved the version 2 freeze and its single
  test run** (2026-12-10). The approval is in
  [manifests/v2_freeze.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/v2_freeze.json)
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L339)).
- **Reviewed the test report** ([docs/v2_test.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_test.md)) on 2026-12-11 and
  decided that Hertz's car-fleet financing notes are out of scope, as in the answer key. Logged as
  P75 for the next version; version 2's result stands as run
  ([RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L363)).
- **Cleared the gate (2026-12-11)**
  ([manifests/week9_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week9_gate.json),
  [RUN_LOG](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/logs/RUN_LOG.md#L371)).

Claude Code wrote the code, ran the jobs and drafted the records to this plan; I reviewed all of it.

## Links to the work

All on the `feature/ai-debt-tracker` branch of the project repository.

- **The week's full change:** [diff from week 8 (commit 06ef1e3, tagged v1) to this week](https://github.com/nikbearbrown/mycroft/compare/06ef1e3...feature/ai-debt-tracker)
- **Test result:** [docs/v2_test.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_test.md) - the results tables
  ([line 18](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_test.md#L18)), where the change came from
  ([line 57](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_test.md#L57)), the remaining failures by cause
  ([line 97](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_test.md#L97))
- **Practice-data result:** [docs/v2_dev.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_dev.md)
- **Code:** the annual-report look-back in [graph/nodes/opening.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/src/ai_debt_tracker/graph/nodes/opening.py#L440);
  the runs in [scripts/run_week9.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/run_week9.py); grading in
  [scripts/week9_report.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/scripts/week9_report.py); the signal server in
  [mcp_servers/debt_signals.py](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/src/ai_debt_tracker/mcp_servers/debt_signals.py)
- **Freeze record:** [manifests/v2_freeze.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/v2_freeze.json) - 53 files, the same model as version 1
- **Defects fixed and found:** P68-P73 fixed, P74 and P75 open, in [DESIGN.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/DESIGN.md#L261)

## Files

```
slides.html            the slides for this week
report.md              the week's report: results, decisions, review, what is left
narration_script.md    the 2-3 minute script, with notes and where every number comes from
adt-w9-fixes.*         the five fixes, the annual-report look-back highlighted
adt-w9-dev.*           practice data: version 2 against version 1 and copying forward
adt-w9-test.*          unseen data: all 400 quarters, the AI companies and the others
adt-w9-gains.*         bonds gained by company; Hertz's extra bonds
FRICTIONAL.md          the process log for the week
```
