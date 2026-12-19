# Weekly report - 2026-12-18: Running the agent on new reports and preparing the launch

**Project:** Mycroft - AI Debt Tracker · **Fellow:** Om Mali · **Project manager:** Durga Sai Tanmay Sangam

**Week:** 2026-12-14 - 2026-12-20 (week 10 of the project plan) · **Report date:** 2026-12-18

**Status:** week 10 gate cleared by Om Mali on 2026-12-18

All numbers below come from the project's generated reports on the `feature/ai-debt-tracker` branch:
[docs/live.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/live.md) (live results) and
[docs/demo.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/demo.md) (the demo).

---

## 1. Summary

This is the last week of the plan. Version 2 of the tracker, unchanged since it was frozen last
week, was run on the September 2026 quarter's reports (which nobody had looked at) and graded
automatically, and it now runs every morning on new filings. The output format was frozen as
contract 1.0, and the launch documents and a re-runnable demo were written.

On the new reports the result is the same as on the test: the tracker is ahead of copying last
quarter forward on the 25 AI companies (99.0% of bonds against 89.7%, +9.3 points, 95% interval
+0.0 to +20.3), but behind it overall (81.4% against 95.7%, −13.1 points, −21.8 to −5.6).

## 2. The week's check (DESIGN.md §11, week 10)

| Check | Result | Met? |
|---|---|---|
| The first live episodes graded automatically | September 2026 replay: 99 of 99 run, 91 graded by code; recorded as a replay (decision 2) | Yes |
| Someone else can run the demo from the README | `demo.py --fresh` from an empty data folder: 121 s, transcript identical to `docs/demo.md` (decision 3) | Yes |
| Contract 1.0 frozen | `contracts/signals_1.0.schema.json`; 99 of 99 replay and 25 of 25 daily records valid | Yes |
| The five launch documents exist | proposal, system architecture, data architecture, findings, demo | Yes |

## 3. What was run

| Run | What | Result |
|---|---|---|
| Answer data | The SEC's notes data for October and November 2026 | Last week's test grades unchanged (byte-identical) |
| Replay | 99 companies with a September 2026 quarter report, each cut off at the moment its report was filed | 99 of 99, 0 crashes, 73.3 minutes |
| Daily run | The 25 AI companies as of 2026-12-18 | 25 of 25, 0 crashes, 19.0 minutes; 23 predict 2026-12-31, Oracle and Micron 2027-03-31 |
| Later daily runs | Three more the same day, including one through the scheduler | All 25 carried over (no new filings) |
| Demo | AMD, September 2026 quarter, from an empty data folder | 121 s, same transcript |

The replay is not a job that ran in October. Its claim is "unseen", not "run before the report
existed". Only the daily runs can make that second claim, and their first grades arrive with the
year-end reports.

## 4. Results on the September 2026 quarter (91 graded)

| Run | All 91 | 25 AI companies (19 graded) | Other companies (72) | Precision (all) | Total debt within 2% |
|---|---|---|---|---|---|
| **Version 2** | **81.4%** | **99.0%** | **79.1%** | 91.6% | 24 of 83 |
| Copy last quarter forward (B0) | 95.7% | 89.7% | 96.5% | 95.5% | 34 of 82 |
| Text patterns (B1) | 98.9% | 100.0% | 98.8% | 95.6% | 38 of 82 |

Paired differences in recall on the same quarters (95% intervals, quarters graded bond by bond):

| Comparison | All (72) | 25 AI companies (9) | Other companies (63) |
|---|---|---|---|
| Version 2 − copy forward | −13.1 (−21.8 to −5.6) | +9.3 (+0.0 to +20.3) | −16.0 (−25.1 to −8.0) |
| Version 2 − text patterns | −16.3 (−24.9 to −9.5) | −1.0 (−4.9 to +0.0) | −18.3 (−27.1 to −10.7) |

New bonds caught: 31 of 35 overall and 10 of 10 on the AI companies; copying forward catches none
by construction. 8 reports filed in December (Nvidia, Salesforce, RH, Dell, Snowflake, Broadcom,
Marvell, Dollar General) wait for the December notes data and are graded automatically when it
arrives.

## 5. The demo: AMD

In August 2026 AMD sold four new bonds ($1.25 bn at 4.6% due 2029, $1.5 bn at 5.0% 2031, $1.0 bn
at 5.25% 2033, $1.0 bn at 5.5% 2036), all in one term sheet. The model pointed at the sentences and
table cells; code read the numbers from them.

| | Bonds in the report | Matched | Missed | Extra |
|---|---|---|---|---|
| **Version 2** | 8 | 8 | 0 | 1 |
| Copy last quarter forward (B0) | 8 | 4 | 4 | 1 |

Total debt: $7.976 bn in the tracker's record against $7.079 bn in the report, not within 2%.

## 6. Launch

- **Contract 1.0:** the week 7 draft's rules, only the version changed. Live mode stamps every
  record and checks it; a record that fails is kept and never served as numbers.
- **Launch documents:** `proposal.md`, `system_architecture.md`, `data_architecture.md`,
  `docs/findings.md` (seven findings and what none of them shows) and `docs/demo.md`.
- **The README's *Run it yourself* section**, which the fresh demo run followed.
- **The daily job:** scheduled at 9:00 every morning. It brings in new notes data, runs only
  companies whose filings changed, grades any record whose report has arrived, and starts and
  stops the local model only if it started it. Tested by hand and through the scheduler.

## 7. Decisions made this week (all by Om Mali)

| Date | Decision |
|---|---|
| 2026-12-18 | Contract 1.0 frozen as proposed: the week 7 draft's rules, only the version changed |
| 2026-12-18 | The September 2026 replay counts as the first live episodes graded automatically (option A), recorded as a replay; the first grade of a record made before its report existed is carried forward to the daily runs |
| 2026-12-18 | The demo check is met by the fresh run from an empty data folder following the README (option A) |
| 2026-12-18 | Week 10 gate cleared |
| 2026-12-18 | The daily job scheduled at 9:00 |

## 8. How the work was done

I set the week's plan and its check from the project design, and delegated parts of the work to
Claude Code: live mode and its grading, the runs, the demo script, contract 1.0's schema, the
scheduled job, 3 new tests (214 pass), and drafts of the launch documents and records. I reviewed
everything it did. My review and decisions are recorded in the project's run log (2026-12-18) and in
[manifests/week10_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week10_gate.json).

## 9. Risks and what is left

- **Outside the AI companies** version 2 is still behind both baselines, on the test and on the
  replay. The weak step is the opening record: bonds in the starting report that never reach it.
- **The AI result is thin:** 9 quarters graded bond by bond; the interval touches zero.
- **The first grade of a record made before its report existed** waits for the year-end reports
  (February to April 2027).
- **Open defects:** P75 (securitisation notes taken from annual reports), P74, P66, P67, P71.
- **Not done:** the quarterly written note (DESIGN.md §4.2); the grader was built as a package, so
  there are four MCP servers, not five.
- **Still to do:** committing the week's work and the pull request to the main branch.

## 10. Hours

21.0 hours: 18.0 on the project and 3.0 on the STEM video
([weekly hours](../weekly-hours/2026-12-18-weekly-hours.md)).
