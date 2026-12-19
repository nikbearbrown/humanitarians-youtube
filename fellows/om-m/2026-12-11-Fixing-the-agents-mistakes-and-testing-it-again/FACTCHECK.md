# FACTCHECK — fixing-the-agents-mistakes-and-testing-it-again

AI Debt Tracker, week 9. Every figure that reaches a frame, with where it comes from and
what asserts it. Row order follows the reel.

Sources: `report.md`, `FRICTIONAL.md`, `narration_script.md` (note block and source table)
and `README.md`, all written by the author before this build; and through them
`docs/v2_dev.md`, `docs/v2_test.md`, `DESIGN.md`, `manifests/v2_freeze.json`,
`manifests/week9_gate.json`, `logs/RUN_LOG.md` in the project.

`figdata.json` is the only place a number is typed. Every frame reads it through
`build_beat_sheet.py`. **Read rows 8, 10, 12, 14, 15 and 24 first** — row 10 is the
subgroup that forbids the week's most tempting sentence, row 12 is the cost that must not
be waved away, row 14 is a claim this build got wrong and had to fix, and row 24 is the
number kept off every frame.

| # | Beat | Figure as drawn | Source | Asserted by |
|---|---|---|---|---|
| 1 | B01 | 5 causes fixed | report.md §3 | `len(FX.rows) == FX.n == 5` |
| 2 | B01 | P69, P72, P70, P68, P73 | DESIGN.md P68–P73 | id allow-list, rows 25–26 |
| 3 | B01 | P73 is the only accented fix | FRICTIONAL.md "where it resisted" | exactly one `hot`, and it is P73 |
| 4 | B01 | 70 of 83 missed bonds, 3 companies | FRICTIONAL.md | `70 < 83` and `70 × 2 > 83` |
| 5 | B01/B02 | 83 before P73, 22 after | narration notes | `after < before` |
| 6 | B02 | dev recall v2 96.2% (94.1–98.0) | docs/v2_dev.md | `lo < point < hi` |
| 7 | B02 | dev v1 85.8%, B0 90.9% | docs/v2_dev.md | `v2 > b0 > v1`; v1 pinned at 0.858 |
| 8 | B02 | dev v2 − B0 **+5.3 (+3.0 to +7.9)** | report.md §4 | `lo > 0` |
| 9 | B02 | "made on this data, not independent" | report.md §4 | drawn as a full-width band, not a footnote |
| 10 | B03 | 53 files, same model, same digest | manifests/v2_freeze.json | — |
| 11 | B03 | run approved 2026-12-10 | README.md, RUN_LOG | — |
| 12 | B03 | 400 of 400, 0 crashes, 30.6 min | docs/v2_test.md | `freeze.quarters == test.quarters == 400` |
| 13 | B03 | contract refused 0 of 400 (v1: 2) | report.md §5 | `0 == refused < v1_refused` |
| 14 | B04 | test recall v2 79.1%, v1 73.8% | docs/v2_test.md | `v2 > v1` |
| 15 | B04 | **+5.3 (+2.3 to +9.0)**, clear of zero | report.md §5 | `GAIN.lo > 0`; agrees with 79.1 − 73.8 ± 0.6 |
| 16 | B04 | **−12.5 (−16.7 to −8.5)**, clear of zero | report.md §5 | `FLOOR.hi < 0`; signs opposite |
| 17 | B04 | B0 91.6%, B1 95.7% | report.md §5 | `v2 < b0 < b1` |
| 18 | B04 | both intervals inside the drawn scale | — | `scaleMin < FLOOR.lo`, `GAIN.hi < scaleMax` |
| 19 | B05 | AI-25 92.7% vs 89.2%, **+3.6 (−0.6 to +8.3)** | report.md §5 | `lo < 0 < hi` — CROSSES ZERO |
| 20 | B05 | other-75 75.9% vs 92.2%, **−16.3 (−21.4 to −11.9)** | report.md §5 | `hi < 0` |
| 21 | B05 | v1 ghosts: 82.9% and 71.6% | docs/v2_test.md | `v2 > v1` in both groups |
| 22 | B05 | the two verdicts differ | — | `crosses` true then false; chips drawn differently |
| 23 | B06 | +74, +43, +36, +33, +6, +2, +1 | docs/v2_test.md "Where the change came from" | all positive; ranked; 7 rows |
| 24 | B06 | four companies are 186 of 195 | derived from the seven rows | `top4 > rest × 10` |
| 25 | B06 | look-back 69, reading fixes 117 | derived | `lookback < reading` and `lookback × 2 < total` |
| 26 | B07 | precision 91.0% → 89.1% | report.md §5 | `v2.precision < v1.precision` |
| 27 | B07 | **−2.0 (−4.3 to −0.3)**, clear of zero | report.md §5 | `COST.hi < 0`; agrees with 89.1 − 91.0 ± 0.3 |
| 28 | B07 | Hertz +2 matched, +59 off the key | report.md §6 | `59 > 2 × 10` |
| 29 | B07 | Verizon, Core Scientific, Corteva +23 | report.md §6 | — |
| 30 | B07 | out of scope, logged P75, result stands | RUN_LOG 2026-12-11 | `logged == "P75"`; "out of scope" in the decision |
| 31 | B08 | 626 bonds left (749 last week) | docs/v2_test.md | `626 < 749` |
| 32 | B08 | open defects P74, P75, P66, P67, P71 | report.md §9 | id allow-list |
| 33 | B08 | gate CLEARED, 2026-12-11 | manifests/week9_gate.json | one token in the state slot |
| 34 | B09 | every figure above, restated | — | all of the above |

---

## Rows that needed a decision

**Row 14 — a claim this build got wrong.** The first cut of B06's narration said the
annual-report look-back was *"one fix, two companies, most of the week's gain"*. It is
not: Oracle + Intel is 69 of the 195 bonds gained, and the reading fixes are 117. The
look-back is the fix that mattered on **practice** data, which is a different claim, and
the two were conflated. The narration was rewritten, B06 now brackets each pair of bars to
the fix that produced it, and an assertion was added so the claim cannot drift back.

**Row 19 — the sentence this week may not say.** On the 25 AI companies the point estimate
is above the baseline and the interval crosses zero. "Better than copying forward" is
false there, and "no difference shown" is the only reading the number allows. The build
refuses the sheet if any of `better than copying`, `beats the baseline`, `beat the
baseline`, `ahead of copying`, `outperforms` or `beats carry forward` appears anywhere in
it.

**Row 27 — the cost is reported with the same grammar as the gain.** Both intervals are
clear of zero. Drawing the gain as a measured result and the precision drop as a caveat in
small type would be choosing which interval to believe by whether it flattered the week.

**Not on a frame — the AI-25 paired v2 − v1, +9.8 (+0.0 to +22.5).** Its lower bound is
exactly zero. It neither clears zero nor plainly crosses it, and any frame would have to
pick a reading the figure does not support. The AI-25 comparison that is drawn is against
the baseline.

**Not on a frame — the `debt_signals` server.** Built this week, four tools, largest answer
2.8 KB, pages of 20, refused records not served. It is in `report.md` §2 and in
`figdata.json`, and no frame spends time on it: it is not part of the week's measured
argument.

**Rounding.** Every percentage is drawn to one decimal, as published. Signed point
differences are drawn with a true minus (U+2212) by `pts()`; signed **counts of bonds** use
`cnt()` and are drawn as whole numbers, because `+59.0` reads as a measurement to one
decimal rather than a tally.
