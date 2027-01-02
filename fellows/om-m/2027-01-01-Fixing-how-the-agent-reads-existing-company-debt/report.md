# Weekly report - 2027-01-01: Fixing how the agent reads existing company debt

**Project:** Mycroft - AI Debt Tracker · **Fellow:** Om Mali · **Project manager:** Durga Sai Tanmay Sangam

**Week:** 2026-12-28 - 2027-01-03 (week 12; week 2 of the six-week extension) · **Report date:** 2027-01-01

**Status:** week 12 gate cleared by Om Mali on 2027-01-01; version 3 frozen

All numbers below come from the project's generated report on the `feature/ai-debt-tracker` branch:
[docs/v3_dev.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/v3_dev.md).

---

## 1. Summary

Version 3 makes three fixes to how the agent reads a company's existing debt, chosen last week from
the sorted misses. Measured on practice data only, it finds 87.2% of bonds on the 75 companies
outside AI against 77.2% for version 2 (+9.9 points, 95% interval +6.7 to +13.5), with the same
precision, and is unchanged on the 25 AI companies. It is still 6.7 points behind copying last
quarter forward. Version 3 was frozen after review and will be tested once on new reports next week.

## 2. The week's check (DESIGN.md §11.1, week 12)

| Check | Result | Met? |
|---|---|---|
| The daily job moved to a frozen copy of v2 | 53 of 53 v2 files match the freeze; run by hand from the copy, exit 0 | Yes |
| v3 fixes the causes chosen on 2026-12-25 | three fixes in the opening reader; answer key and grader unchanged | Yes |
| Measured on the non-AI practice set and the AI-25 dev split only | `manifests/gen_dev.csv`, `manifests/dev.csv`; no test quarter, no new report | Yes |
| v3 beats v2 on the practice set by an interval clear of zero | +9.9 points (+6.7 to +13.5) | Yes |
| v3 frozen after review | `manifests/v3_freeze.json`, approved by Om Mali | Yes |

## 3. What was run

| Run | What | Result |
|---|---|---|
| Daily job, scheduled | 1 January, 9:00 | interrupted before reading (process ended) |
| Locked copy | `v2_copy.py make` and `check` | 53 of 53 v2 files match; 145 files copied |
| Daily job, by hand | from the locked copy | exit 0; 1 company re-read, 24 unchanged |
| Re-reading | `run_week12.py openings` | 471 starting reports (112 dev, 359 practice), model asked again 0 |
| Version 3 | `run_week12.py run`, practice set and dev | 300 of 300 and 95 of 95, 0 crashes (about 6 and 2 minutes) |
| Grading | `run_week12.py grade` | `docs/v3_dev.md` |
| Freeze | `run_week12.py freeze 2027-01-01` | 56 files and the model fingerprinted; check: nothing changed |

## 4. Results on the practice set (75 companies, 249 graded bond by bond)

| Run | Bonds found (recall) | Precision | Principal right | New bonds caught | Removed caught | Total debt within 2% |
|---|---|---|---|---|---|---|
| **Version 3** | **87.2%** (83.6–90.4) | 92.7% | 88.4% | 93 of 158 | 53 of 127 | 88 of 267 |
| Version 2 | 77.2% (71.9–81.7) | 92.3% | 90.5% | 88 of 158 | 61 of 127 | 87 of 267 |
| Copy last quarter forward (B0) | 93.8% (92.1–95.3) | 92.4% | 90.0% | 0 of 158 | 1 of 127 | 119 of 267 |

Paired, same episodes: v3 − v2 recall +9.9 points (+6.7 to +13.5), precision +0.3 (−0.0 to +0.7);
v3 − B0 recall −6.7 (−10.3 to −3.5).

**Where it came from:** misses in the starting debt 621 → 345; rows naming a bond not kept as one
240 → 77; Hertz cases with car-financing notes as bonds 4 → 0. Biggest gains: Optimum +46, Devon +45,
O'Reilly +35, Danaher +32, Graphic Packaging +27.

**Side effects:** bonds kept that the report no longer holds 62 → 69; bonds held at the start removed
or changed 5 → 10; principal right 90.5% → 88.4%.

## 5. Results on the AI companies (25 companies, 45 graded bond by bond)

| Run | Bonds found | Precision |
|---|---|---|
| **Version 3** | 96.2% (94.1–98.0) | 93.5% |
| Version 2 | 96.2% (94.1–98.0) | 93.7% |
| Copy last quarter forward | 90.9% | 92.8% |

Paired v3 − v2 precision −0.2 (−0.6 to +0.0): one extra wrong bond for Core Scientific.

## 6. Three tries, all on practice data

| Try | What | Result |
|---|---|---|
| 1 | fixes 1 and 2 | +6.8 points (+4.2 to +9.8) |
| 2 | fix 3 added | +9.9 points, but Core Scientific's loans read as bonds on dev (about −10) |
| 3 (final) | fix 3 kept off rows named as loans, financing, facilities, leases or "other" | +9.9 points; Core Scientific −1 |

Earlier runs are archived beside the final one and recorded in the run log.

## 7. Decisions made this week (all by Om Mali)

| Date | Decision |
|---|---|
| 2027-01-01 | `docs/v3_dev.md` reviewed and found good |
| 2027-01-01 | Version 3 frozen as measured (`manifests/v3_freeze.json`), to be run once on the September 2026 reports in week 13 |
| 2027-01-01 | Week 12 gate cleared |

## 8. How the work was done

I set the week's plan and its checks, and delegated parts of the work to Claude Code: the locked copy
for the daily job, the three fixes, 8 new tests (226 pass), the re-reading, runs, grading and freeze,
and drafts of the records. I reviewed everything it did. My review and decisions are recorded in the
project's run log (2027-01-01) and in
[manifests/week12_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week12_gate.json).

## 9. Risks and what is left

- **The gain may not hold on new reports.** Next week's one test on the September 2026 reports
  decides that; the result is recorded either way.
- **The remaining gap to copying forward (−6.7 points):** Mastercard's bonds grouped by issue year,
  and the wrong table or report picked (Owens Corning, Novelis, AMC).
- **The first grade of a record made before its report existed** waits for the year-end reports
  (February to April 2027); 8 September-quarter replay cases wait for the December notes data.
- **Open defects:** P74, P66, P67, P71.
- **Still to do:** committing the week's work and tagging v3; the pull request to the main branch (week 16).

## 10. Hours

21.0 hours: 18.0 on the project and 3.0 on the STEM video
([weekly hours](../weekly-hours/2027-01-01-weekly-hours.md)).
