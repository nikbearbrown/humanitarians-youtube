# FACTCHECK — running-the-agent-on-new-reports-and-preparing-the-launch

AI Debt Tracker, week 10. Every figure that reaches a frame, with where it comes from and what
asserts it. Row order follows the reel.

Sources: `report.md`, `FRICTIONAL.md`, `narration_script.md` (note block and source table) and
`README.md`, all written by the author before this build; and through them `docs/live.md`,
`docs/demo.md`, `docs/findings.md`, `manifests/v2_freeze.json`, `manifests/week10_gate.json` and
`logs/RUN_LOG.md` in the project.

`figdata.json` is the only place a number is typed. Every frame reads it through
`build_beat_sheet.py`. **Read rows 6, 9, 12, 14, 16 and 22 first** — row 6 is the caveat the
author cleared the gate on, row 12 is the interval whose lower bound is exactly zero, row 14 is
the denominator that interval actually rests on, row 16 is the baseline that must travel with it,
and row 22 is a figure this build recomputes rather than trusts.

| # | Beat | Figure as drawn | Source | Asserted by |
|---|---|---|---|---|
| 1 | B01 | 4 steps in the daily loop | adt-w10-live.svg | `len(LIVE.steps) == 4` |
| 2 | B01 | step 4 is the only accented one | README.md "Result" | exactly one `hot`, and it is the last |
| 3 | B01 | 9:00 every morning | report.md §6; RUN_LOG | — |
| 4 | B01 | 53 frozen files, code unchanged | manifests/v2_freeze.json | pinned; same value as week 9 |
| 5 | B01 | first in-advance grades Feb–Apr 2027 | narration notes | drawn as the beat's foot, not a footnote |
| 6 | B02 | **"unseen, but not run before the report existed"** | FRICTIONAL.md; report.md §3 | caveat string must reach the sheet; `ran live on` and `the first live run` forbidden |
| 7 | B02 | 99 of 99 ran, 0 crashes, 73.3 min | report.md §3 | `ran == of`, `crashes == 0` |
| 8 | B02 | 91 graded, 8 awaiting | report.md §4 | `graded + awaiting == ran` |
| 9 | B02 | v2 81.4%, B0 95.7%, B1 98.9% | report.md §4 | `v2 < b0 < b1` |
| 10 | B02 | paired v2 − B0 **−13.1 (−21.8 to −5.6)** | report.md §4 | `hi < 0`; `lo < point < hi` |
| 11 | B02 | paired v2 − B1 **−16.3 (−24.9 to −9.5)** | report.md §4 | `hi < 0` |
| 12 | B03 | AI-25 **+9.3 (+0.0 to +20.3)** — lower bound exactly 0 | report.md §4 | `lo == 0.0`; `point > 0`; `touches_zero is True` |
| 13 | B03 | AI-25 v2 99.0% vs B0 89.7% | report.md §4 | `v2 > b0` |
| 14 | B03 | that result rests on **9** quarters | report.md §4 | `paired_n == 9`; `paired_n < n` for every group |
| 15 | B03 | other-72 **−16.0 (−25.1 to −8.0)** | report.md §4 | `hi < 0`; `point < all.point` |
| 16 | B03 | AI-25 v2 − B1 **−1.0 (−4.9 to +0.0)** — level, not beaten | report.md §4 | `vs_b1.hi == 0.0`; `b1 >= v2` |
| 17 | B03 | both bands inside the drawn scale (−28 to +24) | — | `scale.min < lo`, `hi < scale.max` |
| 18 | B03 | 31 of 35 new bonds overall; 10 of 10 on AI-25; B0 0 | report.md §4 | `ai_caught == ai_of`; `all_caught < all_of`; `b0_caught == 0` |
| 19 | B04 | AMD's report holds 8 bonds | report.md §5 | `matched + missed == bonds`, both rows |
| 20 | B04 | v2 8 matched / 0 missed / 1 extra | report.md §5 | — |
| 21 | B04 | B0 4 matched / 4 missed / 1 extra | report.md §5 | `v2.matched − b0.matched == new_bonds` (= 4) |
| 22 | B04 | total debt $7.976 bn vs $7.079 bn = **+12.7%** | report.md §5 | **recomputed** from the two raw figures; `not within_2pct` and `pct > 2` |
| 23 | B04 | the 4 new bonds, one term sheet, 13 Aug 2026 | narration notes (FWP `0001193125-26-349669`) | — |
| 24 | B04 | three word→value pairs the model pointed at | report.md §5 | — |
| 25 | B05 | 5 delivery rows; the 5th is the gap | adt-w10-launch.svg | exactly one `hot`, and it is the last row |
| 26 | B05 | contract 1.0 = the week 7 draft, version only | report.md §6 | — |
| 27 | B05 | demo from an empty folder, 121 s | report.md §3; RUN_LOG | — |
| 28 | B05 | 5 launch documents | report.md §6 | `docs == 5` |
| 29 | B05 | daily run 25 of 25, 0 crashes, 19.0 min | report.md §3 | `ran == of == 25`; `23 + 2 == 25` |
| 30 | B06 | 4 open questions | FRICTIONAL.md | drawn full size, not as a footnote |
| 31 | B06 | open defects P75, P74, P66, P67, P71 | report.md §9 | id allow-list |
| 32 | B06 | gate CLEARED, 2026-12-18 | manifests/week10_gate.json | one token in the state slot; no parenthetical in `where` |
| 33 | B07 | the week's verdict, both halves | — | all of the above |

---

## Rows that needed a decision

**Row 6 — the word this week turns on.** The September run is a **replay**: 99 companies' Q3 2026
reports, each read with the cut-off at the moment its report was filed. Nobody had looked at
them, and they existed before the run. The author cleared the week's gate on the explicit
condition that it is **recorded as a replay everywhere it is reported**, so the build asserts the
caveat string reaches the beat sheet and refuses the sheet if `ran live on` or `the first live
run` appears anywhere in it.

**Row 12 — the interval that is exactly zero.** `+9.3 (+0.0 to +20.3)`. It does not clear zero
and it does not plainly cross it: it **touches** it. The author's own note is *"'Ahead' is fair
but the interval touches zero."* The reel says *ahead*. The build refuses the sheet if any of
`significantly ahead`, `significantly better`, `beats copying forward`, `beat copying forward`,
`beats the baseline`, `better than copying`, `outperforms` or `proves it works` reaches it.
B03 draws the band running precisely to the dashed zero rule, with an **outline** chip; the band
clear of zero gets a **filled** one.

**Row 14 — two denominators, both on the frame.** 91 companies are graded; **72** quarters are
graded bond by bond, and only those can carry a paired difference — 9 of them on the AI-25. A
paired interval printed beneath a recall row without its own n invites the reader to attach it to
the larger number. The build asserts `paired_n < n` for every group and pins the AI-25's at 9.

**Row 16 — the baseline that travels with the good news.** On the AI-25 the pattern reader found
100.0% against the tracker's 99.0%; paired, `−1.0 (−4.9 to +0.0)`. The tracker's one favourable
comparison is against **one** of two baselines, and the other one is level with it. Drawing the
first without the second would let the frame read as a win.

**Row 22 — a figure this build recomputes.** `(7.976 − 7.079) / 7.079 × 100 = 12.7%`. The build
derives it from the two raw figures and asserts the typed value matches, so a transcription slip
in either number fails the build rather than reaching a frame.

**Not on a frame — precision.** v2 91.6%, B0 95.5%, B1 95.6%. It points the same way as recall
and would be a fourth number on an already dense B02. It is in `figdata.json` and in the
description.

**Not on a frame — total debt within 2% across the replay** (24 of 83, against 34 and 38). A
third denominator on top of 91 and 72. B04 carries the idea with AMD's own +12.7%.

**Rounding.** Every percentage is drawn to one decimal, as published. Signed point differences
are drawn with a true minus (U+2212) by `pts()`, bound to their figure with a word joiner so the
operator cannot wrap away from the number. Signed **counts of bonds** use `cnt()` and are drawn
as whole numbers.
