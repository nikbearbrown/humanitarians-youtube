# Fixing how the agent reads existing company debt — narration script

**AI Debt Tracker, week 12**

**Target:** 2:00–2:15 · about 300 spoken words
About 2:00 at 150 words per minute, 2:10 at 140, plus the pauses at each cut. Steady, unhurried. Let each number land.
Where the spoken form differs from what's on screen, it is written out below.

The story of this week: last week showed that most misses outside AI happen when the agent reads the debt a company
already owes. This week fixed that reading, measured the fixes fairly on practice data, and froze the new version for
one test next week.

---

### 0:00 — Opening · on camera

> Hi I'm Om Mali. This video is about fixing how my AI agent reads the debt a company already owes, and checking that
> the fixes really help. This is week 12 of the AI Debt Tracker.

*Shot: straight to camera.*

---

### 0:13 — Three fixes · cut to `adt-w12-fixes.png`

> Last week I found that the agent often reads the right row and then files it as the wrong kind. So I chose three
> fixes. First, rows that clearly name a bond, like Devon's "five and a quarter percent, due September 2024", are now
> kept as bonds. Second, Hertz's car-financing notes are no longer counted as bonds. Third, due dates in their own
> column are read, even when the heading doesn't line up. Before changing anything, I moved the daily job onto a locked
> copy of the old version, so it keeps running.

*Shot: the three red boxes, one by one, then the grey one.*

---

### 0:48 — The result · cut to `adt-w12-result.png`

> To measure only the code, I reused the model's saved answers and tested on practice data. On the seventy-five
> companies outside AI, the fixed agent finds eighty-seven percent of bonds, up from seventy-seven. That's a gain of
> almost ten points, and the range is well clear of zero. It's still behind simply copying last quarter forward, at
> ninety-four.

*Shot: the red bar, then the bottom grey bar, then the top grey bar.*

---

### 1:16 — Where it came from · cut to `adt-w12-misses.png`

> Missed bonds in the starting debt fell from six hundred and twenty-one to three hundred and forty-five. On the
> twenty-five AI companies, nothing changed. One fix first went too far: it turned Core Scientific's loans into bonds.
> I caught that on the practice data and narrowed it.

*Shot: the two bars, then the lines below.*

---

### 1:38 — The week · cut to `adt-w12-week.png`

> I reviewed the results and approved freezing this new version. Freezing locks the code, so I can't keep tuning it
> after seeing new results.

*Shot: the first four boxes.*

---

### 1:50 — What's next · on camera

> Next week, the frozen version runs once on the September 2026 reports, beside the old one. That's the fair test of
> whether these fixes hold up.

*Shot: end card.*

---

## Notes

**"Three fixes"**: chosen by me on 2026-12-25 (`manifests/week11_gate.json`); all in the opening-ledger reader
(`src/ai_debt_tracker/graph/nodes/opening.py`, marked v3). The answer key and grader are unchanged.

**"Devon"**: Devon Energy's opening row "5.25% due September 15, 2024", kept as "other" by version 2.

**"Hertz"**: securitisation series held as bonds in 4 practice episodes (51 rows) by version 2, 0 by version 3 (P75).

**"Due dates in their own column"**: a maturity header that does not line up with the data rows (HF Sinclair,
Optimum); not applied to rows named as loans, financing, facilities, leases or "other".

**"Locked copy of the old version"**: `scripts/v2_copy.py`; 53 of 53 v2 files match `manifests/v2_freeze.json`; the job
was run by hand from the copy on 2027-01-01 (exit 0).

**"Reused the model's saved answers"**: 471 opening reports re-read (112 dev, 359 practice set), model asked again 0.

**"Eighty-seven, seventy-seven, ninety-four"**: 249 practice episodes graded bond by bond. v3 L1 recall 87.2%
(83.6–90.4), v2 77.2%, B0 93.8%.

**"Almost ten points, well clear of zero"**: paired v3 − v2 +9.9 points (95% interval +6.7 to +13.5). Precision +0.3
(−0.0 to +0.7). v3 − B0 −6.7 (−10.3 to −3.5).

**"Six hundred and twenty-one to three hundred and forty-five"**: opening misses, `docs/v3_dev.md`.

**"Nothing changed on the AI companies"**: AI-25 dev, recall 96.2% for both; precision 93.5% against 93.7% (one extra
bond for Core Scientific).

**"Went too far"**: the second try; fix 3 turned Core Scientific's "Bremer loan" and "ACM financing" into bonds (−10 on
dev). Narrowed to skip rows named as loans; the third try is final. All three tries are kept in the run log.

**"Approved freezing"**: `manifests/v3_freeze.json` (56 files and the model), approved by me on 2027-01-01; the week 12
gate cleared the same day (`manifests/week12_gate.json`).

**Not said aloud.** Small side effects on the practice set: bonds kept that the report no longer holds 62 → 69; principal
right 90.5% → 88.4%. The scheduled daily run on 1 January was interrupted before it started and was run again by hand.

**If you run long,** drop "and the range is well clear of zero" at 0:48.

## Where every number comes from

| Line | Number | Source |
|---|---|---|
| 0:13 | three fixes; Devon; Hertz | `manifests/week11_gate.json`; `docs/v3_dev.md` |
| 0:48 | 87.2%, 77.2%, 93.8%; +9.9 | `docs/v3_dev.md` |
| 1:16 | 621 → 345; AI-25 96.2%; Core Scientific | `docs/v3_dev.md`; RUN_LOG 2027-01-01 |
| 1:38 | freeze approved | `manifests/v3_freeze.json`, `manifests/week12_gate.json` |

## Figures (in this folder)

- `adt-w12-fixes.png`: the three fixes; the answer key and grading unchanged.
- `adt-w12-result.png`: share of bonds found on the practice set: copy-forward, v3 (red), v2.
- `adt-w12-misses.png`: starting-record misses before and after the fixes.
- `adt-w12-week.png`: what the week delivered; next week's test in red.

Each has an `.svg` beside it. Every number is read from the project's generated reports.
