# FACTCHECK — finding-why-the-agent-misses-debt-outside-ai-companies

AI Debt Tracker, week 11 (2026-12-25). GATE F.

Every figure drawn or spoken in the reel, with where it comes from and how it was checked.
Sources are in this folder: `report.md`, `narration_script.md`, `README.md`, `FRICTIONAL.md`
and the four `adt-w11-*.svg` figures. Project files referenced by those documents live on the
`feature/ai-debt-tracker` branch of `nikbearbrown/mycroft`.

**How these were checked.** Every number reaching a frame passes through `figdata.json`, and
`build_beat_sheet.py` refuses to write a sheet unless its assertions hold. Two figures are
**recomputed from their inputs** rather than trusted: the recall gap (77.2 − 93.8 = −16.6) and
the precision gap (92.3 − 92.4 = −0.1). Four partitions are checked to sum: the miss causes to
621, the kinds to 240, the episode levels to 300, and the two highlighted causes to 343.

---

## Beat by beat

| # | Claim on screen or spoken | Value | Source | Check |
|---|---|---|---|---|
| B00 | Week number | 11 | README.md | — |
| B00 | First week of a six-week extension | weeks 11–16 | README.md, report.md header | asserted `extension.weeks == 6` |
| B00 | Practice cases built | 300 | `manifests/gen_dev.csv` | asserted `== practice.episodes` |
| B00 | Opening misses sorted | 621 | `docs/gen_dev.md` | asserted causes sum to 621 |
| B00 | Nothing fixed this week | — | report.md §1, FRICTIONAL.md | forbidden-phrase scan |
| B01 | AI-25 practice cases | 95 | `manifests/dev.csv` | narration notes |
| B01 | Other-75 practice cases, before | 0 | narration notes | asserted `rows[1].n == 0` |
| B01 | Other-75 practice cases, now | 300 | `manifests/gen_dev.csv` | asserted hot row is the last |
| B01 | Companies in the new set | 75 | `manifests/gen_dev.csv` | — |
| B01 | Dev window | Sep 2024 – Jun 2025 | report.md §2 | — |
| B01 | No final-test quarter used | — | report.md §2, FRICTIONAL.md | drawn verbatim |
| B01 | Episode levels | L1 263, L3 33, L2 4 | report.md §3 | asserted sum == 300 |
| B02 | Episodes graded bond by bond | 249 | report.md §4 | asserted `<= 300` |
| B02 | v2 bonds found (recall) | 77.2% | report.md §4 | 95% CI 71.9–81.7, bracket asserted |
| B02 | B0 bonds found (recall) | 93.8% | report.md §4 | 95% CI 92.1–95.3, bracket asserted |
| B02 | Paired recall gap | −16.6 pts | report.md §4 | **recomputed** from 77.2 − 93.8 |
| B02 | Recall gap interval | −21.7 to −12.2 | report.md §4 | asserted `hi < 0` → FILLED chip |
| B02 | v2 precision | 92.3% | report.md §4 | — |
| B02 | B0 precision | 92.4% | report.md §4 | — |
| B02 | Paired precision gap | −0.1 pts | report.md §4 | **recomputed** from 92.3 − 92.4 |
| B02 | Precision gap interval | −2.0 to +1.8 | report.md §4 | asserted `lo < 0 < hi` → OUTLINE chip |
| B02 | Runs | 300 of 300, 0 crashes | report.md §3 | asserted `ran == of`, `crashes == 0` |
| B02 | Run time | 227.3 minutes | report.md §3 | ≈3.8 h, cross-checked against the figure |
| B02 | Version 2 exactly as frozen | — | report.md §3 | asserted "unchanged" reaches the sheet |
| B03 | Bonds missing from the starting record | 621 | report.md §5 | asserted causes partition it |
| B03 | Rows read, none kept as bonds | 257 | report.md §5 | — |
| B03 | Bonds read, but not these | 214 | report.md §5 | — |
| B03 | Rows read, most kept as "other" | 86 | report.md §5 | — |
| B03 | Read a different report | 42 | report.md §5 | — |
| B03 | Nothing read | 22 | report.md §5 | — |
| B03 | Read, then filed wrong | 343 | derived | asserted `== 257 + 86`, the two hot bars |
| B04 | Rows naming a coupon/notes + due year | 240 | report.md §5 | asserted kinds sum to it |
| B04 | Kept as offering | 108 | report.md §5 | — |
| B04 | Kept as facility | 79 | report.md §5 | — |
| B04 | Kept as other | 53 | report.md §5 | — |
| B04 | 240 is a subset of 343 | — | — | asserted `kinds.total < misses.fixable` |
| B04 | Candidates, found by a text pattern | — | report.md §5, narration notes | caveat asserted to reach the sheet |
| B04 | Devon's row | "5.25% due September 15, 2024" | narration notes | quoted verbatim |
| B04 | …was kept as | "other" | narration notes | — |
| B04 | Hertz quarters held as bonds | 4 of 4 | report.md §5 | asserted `quarters == of` |
| B04 | Hertz: counted, not measured | — | report.md §5 | asserted `hertz.measured is False` |
| B05 | Quarterly note delivered | `docs/notes/2026-Q3.md` | report.md §6 | 25 of 25 records valid |
| B05 | Daily job starts its own model | second port | report.md §3 | exit 0, 55 s |
| B05 | Practice cases for 75 more companies | 300 | README.md | — |
| B05 | Every miss sorted by cause | — | README.md | — |
| B05 | Next week: fix the top causes | — | report.md §7 | drawn as a PLAN, accent border |
| B05 | Extension runs to | 31 January 2027 | README.md | — |
| B06 | Gate state | CLEARED | `manifests/week11_gate.json` | asserted `== "CLEARED"` |
| B06 | Cleared by | Om Mali, 2026-12-25 | report.md §7 | — |
| B06 | Fixes chosen for week 12 | 3 | report.md §7 | asserted `n == len(fixes)` |
| B06 | Open questions | 4 | FRICTIONAL.md | asserted `len == 4` |
| B06 | Open defects | P74, P66, P67, P71 | report.md §9 | asserted P75 excluded |
| B06 | First grades of the daily records | Feb–Apr 2027 | report.md §9 | — |
| B07 | Week 9 test on these companies | −16.3 pts | report.md §4 | asserted within 1.0 of −16.6 |
| B08 | First sorting put N under "nothing read" | 579 | report.md §5, FRICTIONAL.md | asserted `!= 621` |
| B08 | Found by checking one company | Mastercard | FRICTIONAL.md | — |

---

## Numbers in `figdata.json` that are deliberately NOT drawn

Real, sourced, and left off every frame — with the reason.

| Value | Source | Why it is not drawn |
|---|---|---|
| Principal right: v2 90.5%, B0 90.0% | report.md §4 | A third comparison on B02 would crowd the two that carry the week. |
| New bonds caught: v2 88 of 158, B0 0 of 158 | report.md §4 | v2's one clear advantage. Drawing it beside a "behind" headline would read as a rebuttal of the headline; the week's finding is the gap. |
| Removed caught: 61 of 127 vs 1 of 127 | report.md §4 | Same reason. |
| Total debt within 2%: 87 of 267 vs 119 of 267 | report.md §4 | B0 wins this one. Left out for space, not for favour — noted here so the omission is on the record. |
| Quarterly note internals: 96 of 97, 6 of 17, 15 companies / 9 without a due year | report.md §6 | B05 gives the note one line; four more figures would bury the week's actual finding. |
| Hertz rows per quarter: 7 to 17 | report.md §5 | The 4-of-4 is the claim; the row count adds no weight. |
| Hertz quarters without the annual-report switch: 3 | report.md §5 | Detail below the resolution of a 15-second beat. |
| O'Reilly "Senior Notes due 2026" | report.md §5 | One quoted example is evidence; two is a list. |
| Tests: 4 new, 218 pass | report.md §8 | Process, not result. |
| Daily job failures: 19–20 December | report.md §3 | B05 reports the fix; the outage is in the written report. |
| Re-run companies: Core Scientific, Vistra, Marvell, Constellation | report.md §3 | Routine. |
| Hours: 21.0 (18.0 + 3.0) | report.md §10 | Effort is not evidence. |

---

## Claims the build refuses to let through

`build_beat_sheet.py` scans the finished sheet — narration, props and visual intents — and
fails on any of these. They are the ways this particular week could be overstated.

- **Fixes that did not happen:** `we fixed`, `now fixed`, `the fix worked`, `closed the gap`,
  `closes the gap by`, `improved to`, `after the fix`.
- **Promising a recovery:** `240 bonds recovered`, `will recover`, `recovers 240`,
  `confirmed misses`, `guaranteed`, `will close the gap`.
- **Practice presented as test:** `on the test set`, `held-out result`, `final test result`,
  `test result`.
- **A precision difference that was not shown:** `more precise`, `better precision`,
  `beats the baseline on precision`, `as precise as`, `matches the baseline`.
- **Hertz measured:** `hertz fix improves`, `hertz costs`, `measured the hertz`.

And four strings that **must** appear: the candidate caveat, `practice` with `not the test`,
`counted, not measured`, and `unchanged`.

---

## Figures

The four `adt-w11-*.png` / `.svg` pairs in this folder are the author's. They are **reference**:
every body beat is rebuilt as a native animated Remotion scene (REBUILD LAW), never slotted as
media. Each scene was checked against its source figure for value, order and emphasis:

| Figure | Scene | Agreement |
|---|---|---|
| `adt-w11-practice.svg` | B01 `W11Gap` | 95 / 0 / 300, third row highlighted |
| `adt-w11-result.svg` | B02 `W11Result` | 93.8 above 77.2, second row highlighted |
| `adt-w11-misses.svg` | B03 `W11Misses` | 257 / 214 / 86 / 42 / 22, rows 1 and 3 highlighted |
| `adt-w11-week.svg` | B05 `W11Week` | five plates in order, fifth highlighted |

B04 `W11Kinds` has **no source figure**. It draws the 240/108/79/53 split and the Devon row
from `report.md` §5, which the author's figures reference in prose but do not plot.

One deliberate difference from `adt-w11-result.svg`: the figure prints the gap as
"16.6 points (95% interval 12.2 to 21.7)" — unsigned, low bound first. The reel draws
**−16.6 points, −21.7 to −12.2**, signed and in ascending order, matching report.md §4 and the
sign convention used on every other interval in this series.
