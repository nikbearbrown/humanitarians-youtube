# Weekly report - 2026-12-25: Finding why the agent misses debt outside AI companies

**Project:** Mycroft - AI Debt Tracker · **Fellow:** Om Mali · **Project manager:** Durga Sai Tanmay Sangam

**Week:** 2026-12-21 - 2026-12-27 (week 11; week 1 of the six-week extension) · **Report date:** 2026-12-25

**Status:** week 11 gate cleared by Om Mali on 2026-12-25

All numbers below come from the project's generated reports on the `feature/ai-debt-tracker` branch:
[docs/gen_dev.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/gen_dev.md) (the practice set) and
[docs/notes/2026-Q3.md](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/docs/notes/2026-Q3.md) (the quarterly note).

---

## 1. Summary

The project was extended by six weeks, to 31 January 2027. The tracker trails copying last quarter
forward on the 75 companies outside AI, and until now there was no practice data for them outside
the final test. This week built 300 practice cases for them from earlier quarters, ran version 2,
unchanged, on all of them, and sorted every miss by cause.

Version 2 found 77.2% of bonds against 93.8% for copying forward (−16.6 points, 95% interval −21.7
to −12.2), with the same precision (92.3% against 92.4%). Most misses are in the starting record,
and most of those are rows the tracker read but filed as the wrong kind, which is fixable in code.

## 2. The week's check (DESIGN.md §11.1, week 11)

| Check | Result | Met? |
|---|---|---|
| The quarterly note exists and passes its check | `docs/notes/2026-Q3.md`; check passes; a changed or invented number fails it | Yes |
| The daily job survives another Ollama | with a model-less Ollama on the usual port, the job used its own on a second port, exit 0, stopped only what it started | Yes |
| A non-AI practice set built from the dev window only | `manifests/gen_dev.csv`: 300 episodes, 75 companies, Sep 2024 – Jun 2025 | Yes |
| v2 and B0 graded on it, every failure classified | `docs/gen_dev.md` | Yes |
| The v3 fixes chosen from the classes | three fixes, chosen by Om Mali (section 7) | Yes |

## 3. What was run

| Run | What | Result |
|---|---|---|
| Daily job | The 25 AI companies each morning, 19 to 25 December | 19 and 20 Dec failed before running (another Ollama without the model); 21 to 25 Dec exit 0; Core Scientific, Vistra, Marvell and Constellation Energy re-run on new filings |
| Daily job fix | A model-less Ollama on the usual port | The job used its own Ollama on a second port, exit 0, 55 s |
| Quarterly note | `quarterly_note.py write` and `check` | 25 of 25 records valid; check passes; break test fails as it should |
| Practice set | `run_week11.py episodes` | 300 episodes from 75 companies; L1 263, L3 33, L2 4 |
| Version 2 on the practice set | v2 exactly as frozen, 4 workers | 300 of 300, 0 crashes, 227.3 minutes |

## 4. Results on the practice set (249 graded bond by bond)

| Run | Bonds found (recall) | Precision | Principal right | New bonds caught | Removed caught | Total debt within 2% |
|---|---|---|---|---|---|---|
| **Version 2** | **77.2%** (71.9–81.7) | 92.3% | 90.5% | 88 of 158 | 61 of 127 | 87 of 267 |
| Copy last quarter forward (B0) | 93.8% (92.1–95.3) | 92.4% | 90.0% | 0 of 158 | 1 of 127 | 119 of 267 |

Paired, same episodes: v2 − B0 recall −16.6 points (−21.7 to −12.2), precision −0.1 (−2.0 to +1.8).
This matches the week 9 test on these companies (−16.3 points).

## 5. Why it misses

621 bonds in the starting report never reach the tracker's starting record. Sorted by what the
reading did:

| What the reading did | Bonds missed |
|---|---|
| Rows read, none kept as bonds | 257 |
| Bonds read with years, but not these | 214 |
| Rows read, most kept as "other" instead of bonds | 86 |
| Read a different report than the starting one | 42 |
| Debt table found, nothing read | 22 |

240 rows that name a coupon or notes and a due year were kept as "offering" (108), "facility" (79)
or "other" (53): for example Devon's "5.25% due September 15, 2024" and O'Reilly's "Senior Notes due
2026". The count uses a text pattern, so these are candidates.

**Hertz (P75):** securitisation notes are held as bonds in all 4 practice quarters (7 to 17 rows each),
3 of them without the annual-report switch where week 9 found the problem. No other company holds such
notes as bonds, and neither do any of the AI companies' practice records. Hertz has no bond-by-bond answer key in these
quarters, so the effect on the score is counted, not measured.

**Corrected during the week:** the first sorting put 579 misses under "nothing read"; the sorting
code looked for rows in a saved record that keeps only tables and totals. Fixed; the table above is
the corrected one.

## 6. The quarterly note

`docs/notes/2026-Q3.md`: the AI companies' debt for the September 2026 quarter, written by code from
the contract 1.0 records and the grades, and read back by a check. It opens with how far to trust
the numbers: 96 of 97 bonds found where graded bond by bond, but totals within 2% for only 6 of 17,
and 15 companies show nothing due in 12 months, 9 of them because bonds were read without a due year.

## 7. Decisions made this week (all by Om Mali)

| Date | Decision |
|---|---|
| 2026-12-25 | The quarterly note reviewed and found clear |
| 2026-12-25 | The project extended by six weeks (weeks 11 to 16, to 31 January 2027), plan in DESIGN.md §11.1 |
| 2026-12-25 | `docs/gen_dev.md` reviewed and found good |
| 2026-12-25 | v3's fixes for week 12: (1) keep rows that name a coupon or notes and a due year as bonds; (2) leave out securitisation notes at every reading of the starting record; (3) the remaining starting-record misses after (1) |
| 2026-12-25 | Week 11 gate cleared |

## 8. How the work was done

I set the week's plan and its checks, and delegated parts of the work to Claude Code: the note
script and its check, 4 new tests (218 pass), the daily-job fix, the practice set, the run and the
grading, and drafts of the records. I reviewed everything it did. My review and decisions are recorded in the
project's run log (2026-12-25) and in
[manifests/week11_gate.json](https://github.com/nikbearbrown/mycroft/blob/feature/ai-debt-tracker/data/raw/AI_Debt_Tracker/manifests/week11_gate.json).

## 9. Risks and what is left

- **The fixes may not close the gap.** If v3 does not beat v2 on the practice set by an interval
  clear of zero, that is recorded as the result.
- **Hertz's fix cannot be scored on the practice data.**
- **The daily job must keep running while v3 is built:** in week 12 it moves to a frozen copy of v2.
- **The first grade of a record made before its report existed** waits for the year-end reports
  (February to April 2027); 8 September-quarter replay cases wait for the December notes data.
- **Open defects:** P74, P66, P67, P71; P75 is in week 12's fixes.
- **Still to do:** committing the week's work; the pull request to the main branch (week 16).

## 10. Hours

21.0 hours: 18.0 on the project and 3.0 on the STEM video
([weekly hours](../weekly-hours/2026-12-25-weekly-hours.md)).
