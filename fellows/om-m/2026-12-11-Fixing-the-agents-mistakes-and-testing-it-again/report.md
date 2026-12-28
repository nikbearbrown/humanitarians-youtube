# Weekly report - 2026-12-11: Fixing the agent's mistakes and testing it again

**Project:** Mycroft - AI Debt Tracker · **Fellow:** Om Mali · **Project manager:** Durga Sai Tanmay Sangam

**Week:** 2026-12-07 - 2026-12-13 (week 9 of the project plan) · **Report date:** 2026-12-11

**Status:** week 9 gate cleared by Om Mali on 2026-12-11

All numbers below come from the project's generated reports on the `feature/ai-debt-tracker` branch:
[docs/v2_dev.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_dev.md) (practice data) and
[docs/v2_test.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v2_test.md) (unseen test data).

---

## 1. Summary

Last week version 1 of the tracker lost to the simplest baseline on data it had never seen. This
week every remaining failure was sorted by cause, five causes were fixed on practice data only,
and the result was frozen as version 2 and run once on the same 400 unseen quarters.

Version 2 finds more bonds than version 1 on unseen data: 79.1% against 73.8%, a paired gain of
+5.3 points (95% interval +2.3 to +9.0). It is now level with copying last quarter forward on the
25 AI companies, but still 16.3 points behind it on the 75 other companies.

## 2. The week's check (DESIGN.md §11, week 9)

| Check | Result | Met? |
|---|---|---|
| Classify every failure by cause | Done by code, on practice and test data (§9.6) | Yes |
| Fix the top causes using practice data only | Five fixes (P68, P69 column half, P70, P72, P73) | Yes |
| Re-run the test split once as version 2 | 400 of 400 quarters, 0 crashes, 30.6 minutes | Yes |
| Version 1 and version 2 results both recorded | `docs/test_results.md`, `docs/v2_dev.md`, `docs/v2_test.md` | Yes |
| `debt_signals` server answers four tools with bounded output | Largest answer 2.8 KB; pages of 20; refused records not served | Yes |

## 3. What changed (version 1 → version 2)

| Fix | What was wrong | What it does now |
|---|---|---|
| P69 (column half) | Bonds read without their due year | A due year printed in its own column is read |
| P72 | Dates written as numbers ("6/30/2024") were not read, so IBM's amounts came from last year's column | Numeric header dates name the right column |
| P70 | Total debt summed from the wrong balance-sheet lines | A total under half the bonds read is replaced, and both are kept |
| P68 | Repayments taken past what was owed, giving negative totals | A repayment is capped at the loans held; a negative total is withheld and flagged |
| P73 | Companies that list bonds only in their annual report started with few or none | Looks back to the last annual report, except when the latest report already lists offerings |

## 4. Results on practice data (95 quarters)

| Run | Bonds found (recall) | Listed bonds that are correct (precision) |
|---|---|---|
| **Version 2** | **96.2%** (94.1–98.0) | 93.7% |
| Version 1 | 85.8% | 93.8% |
| Copy last quarter forward (B0) | 90.9% | 92.8% |

Version 2 minus copying forward: +5.3 points (+3.0 to +7.9). Bonds missed: 83 before P73, 22 after.
These fixes were made on this data, so it is not an independent measurement.

## 5. Results on unseen data (400 quarters, run once)

| Run | All 400 | 25 AI companies | 75 other companies | Precision (all) | Total debt within 2% |
|---|---|---|---|---|---|
| **Version 2** | **79.1%** | **92.7%** | **75.9%** | 89.1% | 135 of 358 |
| Version 1 | 73.8% | 82.9% | 71.6% | 91.0% | 133 of 358 |
| Copy last quarter forward (B0) | 91.6% | 89.2% | 92.2% | 92.6% | 163 of 358 |
| Text patterns (B1) | 95.7% | 96.0% | 95.6% | 92.7% | 174 of 358 |

Paired differences on the same quarters (95% intervals):

| Comparison | All | 25 AI companies | 75 other companies |
|---|---|---|---|
| Version 2 − version 1, recall | +5.3 (+2.3 to +9.0) | +9.8 (+0.0 to +22.5) | +4.3 (+1.7 to +7.3) |
| Version 2 − version 1, precision | −2.0 (−4.3 to −0.3) | −0.9 (−2.6 to +0.4) | −2.3 (−4.8 to −0.2) |
| Version 2 − copy forward, recall | −12.5 (−16.7 to −8.5) | +3.6 (−0.6 to +8.3) | −16.3 (−21.4 to −11.9) |

The output check (signal contract) refused 0 of 400 version 2 records (version 1: 2).

## 6. Where the change came from

Seven companies gained matched bonds and none lost any: Gilead +74 and Carnival +43 (from the
reading fixes), Oracle +36 and Intel +33 (from the annual-report look-back), Corteva +6, Hertz +2,
Sunrun +1.

The precision drop is mostly Hertz: +59 bonds the answer key does not hold. They are Hertz's
car-fleet financing notes (asset-backed securitisation series), taken from its annual report by
the look-back. Verizon, Core Scientific and Corteva add 23 more.

## 7. Decisions made this week (all by Om Mali)

| Date | Decision |
|---|---|
| 2026-12-10 | A lone year in a bond's name stays unread: it can be a series year, not a due date (Mastercard) |
| 2026-12-10 | Fix the annual-report look-back (P73) now, in version 2 |
| 2026-12-10 | After checking Meta's 2023 annual report: no look-back when the latest report already lists offerings ($18.5 bn had been counted twice) |
| 2026-12-10 | Version 1 tagged; version 2 frozen and its single test run approved |
| 2026-12-11 | Hertz's car-fleet financing notes are out of scope, as in the answer key; logged as P75 for the next version; version 2's result stands |
| 2026-12-11 | Week 9 gate cleared |

## 8. How the work was done

I set the week's plan and its check from the project design, and delegated parts of the work to
Claude Code: the code changes and tests (211 pass), the runs, the scoring, the signal server, and
drafts of the records. I reviewed everything it did. My reviews and decisions are recorded in the
project's run log (2026-12-10 and 2026-12-11) and in
[manifests/week9_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week9_gate.json).

## 9. Risks and what is left

- **The 75 other companies.** Version 2 is still 16.3 points behind copying forward there. The
  largest failure class is 626 bonds in the starting report but missing from the opening record.
- **Open defects:** P75 (securitisation notes taken by the look-back), P74 (rows of a
  stockholders' equity table kept as 'other' lines at Meta), P66, P67, P71.
- **Not recovered by P73:** bonds issued between the annual report and the quarter.
- **The version 2 git tag** is made when the week's work is committed.

## 10. Hours

21.0 hours: 18.0 on the project and 3.0 on the STEM video
([weekly hours](../weekly-hours/2026-12-11-weekly-hours.md)).
