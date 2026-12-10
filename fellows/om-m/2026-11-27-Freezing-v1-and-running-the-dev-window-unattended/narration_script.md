# Freezing v1 and running the dev window unattended — narration script

**AI Debt Tracker, week 7**

**Target:** 2:00–2:15 · 301 spoken words
About 2:00 at 150 words per minute, 2:09 at 140. Steady, unhurried. Let each number land. Where the spoken form differs from what's on screen, it is written out below.

The story of this week: the tracker is frozen as version one and left alone to run every development quarter by
itself. It didn't crash. The new safety check caught one impossible number, and that matters more than it sounds.

---

### 0:00 — Opening · on camera

> Hi I'm Om Mali. This video is about freezing my AI debt tracker as version one and letting it run every development
> quarter on its own, overnight, with nobody watching. This is week 7 of the AI Debt Tracker.

*Shot: straight to camera.*

---

### 0:15 — The opening reader's misses · cut to `adt-w7-opening.png`

> First, last week's weak spot. The reader that builds the starting ledger was missing bonds in three ways: tables
> that continue on the next page, convertible notes in an odd table, and total debt read from the wrong row. Fixing
> those took it from ninety to ninety-seven percent of bonds found. Total debt within two percent went from thirty-seven
> reports to fifty-two, out of seventy-six.

*Shot: the two pairs of bars, then the three fixes.*

---

### 0:45 — Left alone · cut to `adt-w7-unattended.png`

> Then I froze the code and the model, and ran all ninety-five quarters unattended, four companies at a time. Ninety-five
> of ninety-five finished, with zero crashes, in seventy minutes. Each quarter now also produces signals, like total
> debt and the maturity wall, checked against a contract. Ninety-four of ninety-five passed. The one that failed says
> TeraWulf owed minus a hundred and eleven million dollars. Three loan repayments were subtracted past what was owed.
> The contract caught a real bug, so I count that half of the check as not met.

*Shot: the three bars, then the red line.*

---

### 1:25 — Is v1 better? · cut to `adt-w7-accuracy.png`

> Is version one better than last week? Recall is eighty-six percent against ninety, but the interval runs from minus
> twenty-one to plus ten points, so no difference is shown. Precision is ninety-four percent against ninety-six. Total
> debt is closer: thirty-two quarters within two percent, up from twenty-six, but still behind the simple baseline.

*Shot: the red recall bar, then the total-debt bars.*

---

### 1:50 — The questions · cut to `adt-w7-questions.png`

> The investigators now search twelve years of older filings. They found five repaid bonds the opening ledger never
> held, and settled forty-three of seventy-four questions. And the engine no longer mistakes a two-thousand-dollar
> minimum denomination for a bond.

*Shot: the red bar, then "135 older filings".*

---

### 2:05 — What's next · on camera

> Next week: the test split, which nobody has touched yet, with version one against every baseline.

*Shot: end card.*

---

## Notes

**"Ninety to ninety-seven percent"**: 89.7% → 96.8% L1 recall on the same 94 opening reports, with Week 6's model answers
reused wherever the candidate tables are unchanged (13 asked again), so the difference is the code (P62–P64).
Precision 98.8% → 99.1%. These fixes were found and made on development data, so they are not an independent estimate.

**"Thirty-seven to fifty-two, out of seventy-six"**: total debt within 2% of the report, 76 gradable reports.

**"Froze the code and the model"**: `manifests/v1_freeze.json` hashes 48 files and records the model digest and the
settings. The git tag is mine to make; it is not made yet. One frozen file, the grader, was narrowed ten minutes after
the run started. The run never imports it. It is recorded as an amendment. Not said aloud.

**"Ninety-five of ninety-five, zero crashes, seventy minutes"**: one session, at most 4 companies running together, one
model slot. Nothing was reused from earlier weeks. "Overnight" is the design's word; it ran between about 2 and 3:20 am.

**"Minus a hundred and eleven million"**: TeraWulf, quarter ending September 2024. Opening total $72.3 m; three 8-K
repayments totalling $183.5 m. P68, open, because v1 is frozen. The sector records passed, 12 of 12, but this one
negative record is inside the September 2024 sector total.

**"Eighty-six against ninety"**: 85.8% vs 90.1%, paired −4.3 points (−20.6 to +10.0). Precision 93.8% vs 95.5%, paired
−1.6 (−5.5 to +0.9). Say "no difference shown", not "worse". v1 also picks its own opening report, which Week 6 did not.
Against B0: recall −5.1 (−19.1 to +5.9).

**"Thirty-two, up from twenty-six"**: of 79. B0 40, oracle start 44: still behind both. Said as "still behind the simple baseline"; oracle start is on no figure.

**"Five repaid bonds"**: 5 of the 18 exits of unknown bonds; 135 older filings opened. Dell's 5.85% 2025 notes count
twice (two quarters). Separately, the engine no longer asks about denominations (7) and deal totals (9) (P65).

**"Forty-three of seventy-four"**: 32 of them are bonds named with no amount. 31 questions stay open.

**Reviewed and cleared.** I reviewed the week's outputs manually and cleared the gate, with P68 open (recorded 2026-12-05). The
fresh hand-check (5 of 5) is on the last figure and in the description.

**If you run long,** drop "like total debt and the maturity wall" at 0:45 and the denomination sentence at 1:50.

## Where every number comes from

| Line | Number | Source |
|---|---|---|
| 0:15 | recall 89.7% → 96.8%; total debt 37 → 52 of 76 | AI Debt Tracker `docs/v1_run.md` |
| 0:45 | 95 of 95, 0 crashes, 70 min; contract 94 of 95; TeraWulf −$111.16 m | `docs/v1_run.md` |
| 1:25 | recall 85.8% vs 90.1%, −4.3 (−20.6 to +10.0); total debt 32 vs 26 of 79 | `docs/v1_run.md` |
| 1:50 | 5 found; 135 older filings; 43 of 74 settled | `docs/v1_run.md` |

## Figures (in this folder)

- `adt-w7-opening.png`: the opening reader, Week 6 vs Week 7. Recall 89.7% → 96.8%, total debt within 2% 37 → 52 of 76, and the three fixes.
- `adt-w7-unattended.png`: the week 7 check. 95 of 95 episodes, company records 94 of 95, sector records 12 of 12, 0 crashes, 70 minutes, and the refused TeraWulf record.
- `adt-w7-accuracy.png`: v1, Week 6 agent start and B0 on recall and on total debt within 2%.
- `adt-w7-questions.png`: questions settled 43 of 74, repaid bonds found 5 of 18, wrong episodes flagged 15 of 47, and P65.

Each has an `.svg` beside it. Every number is read from the project's generated reports, and the figure build fails
if any differs from the recorded value.
