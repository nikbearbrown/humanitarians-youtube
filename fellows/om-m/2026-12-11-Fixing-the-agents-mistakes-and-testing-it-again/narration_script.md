# Fixing the agent's mistakes and testing it again — narration script

**AI Debt Tracker, week 9**

**Target:** 2:10–2:20 · 318 spoken words
About 2:07 at 150 words per minute, 2:16 at 140. Steady, unhurried. Let each number land. Where the spoken form differs
from what's on screen, it is written out below.

The story of this week: last week the tracker lost to the simplest baseline on unseen data. This week I fixed what went
wrong, on practice data only, and tested it once more. It got better, and it is still not the best.

---

### 0:00 — Opening · on camera

> Hi I'm Om Mali. This video is about fixing the mistakes my AI debt tracker made last week, on practice data only, and
> then testing it once more on data it has never seen. This is week 9 of the AI Debt Tracker.

*Shot: straight to camera.*

---

### 0:15 — The fixes · cut to `adt-w9-fixes.png`

> Last week the tracker found seventy-four percent of the bonds, and copying last quarter forward found ninety-two. So this
> week I sorted every remaining mistake by where it came from, and fixed five causes. The one that mattered most: some
> companies, like Oracle and Intel, list their bonds one by one only in their annual report. The tracker now looks back to
> it.

*Shot: the five boxes, then the red one.*

---

### 0:42 — Practice data · cut to `adt-w9-dev.png`

> On practice data the fixed version found ninety-six percent of the bonds, against eighty-six for last week's version and
> ninety-one for copying forward. But that is where I made the fixes, so it proves little. The real test is data the
> tracker has never seen.

*Shot: the red bar, then the last line.*

---

### 1:04 — Unseen data · cut to `adt-w9-test.png`

> Before that test I froze the code and approved one run. No fix was made on this data, and it ran only once. On the four hundred held-back quarters, it found seventy-nine
> percent, up from seventy-four, and the gain is clear of zero. On the twenty-five AI companies it is now level with
> copying forward. On seventy-five other companies, it is still sixteen points behind.

*Shot: the three groups, then the bottom line.*

---

### 1:34 — Where it came from · cut to `adt-w9-gains.png`

> Seven companies improved, and none got worse: Gilead, Carnival, Oracle and Intel most of all. The cost was Hertz. From its
> annual report the tracker also took the notes that finance its rental cars. They are real debt, but the answer key leaves
> them out. I decided they are out of scope, and logged it to fix in the next version.

*Shot: the black bars, then the red bar.*

---

### 2:02 — What's next · on camera

> I reviewed every result and cleared the week's check. Every result, and every decision I made this week, is in the
> project's run log. The biggest gap left is still reading the starting record on
> companies outside AI. That is next.

*Shot: end card.*

---

## Notes

**"Seventy-four, ninety-two"**: last week's test result, `docs/test_results.md`: v1 L1 recall 73.8%, B0 (carry forward)
91.6%.

**"Five causes"**: P68 (repayments capped at the loans held), P69's column half (a due year in its own column), P70 (a
total under half the bonds read is replaced), P72 (header dates written as numbers) and P73 (look back to the annual
report). All made and measured on the 95 development quarters only. The failure classes are computed by code
(`docs/v2_dev.md`, §9.6).

**"Ninety-six, eighty-six, ninety-one"**: dev L1 recall v2 96.2%, v1 85.8%, B0 90.9%; v2 − B0 +5.3 points (+3.0 to +7.9).
Bonds missed 83 before P73, 22 after.

**"Froze the code and approved one run"**: `manifests/v2_freeze.json`, 53 files, the same model as v1 (`qwen3:4b`, same
digest). I approved the run on 2026-12-10; it took 30.6 minutes because last week's filing readings were reused.

**"Seventy-nine, up from seventy-four, clear of zero"**: test L1 recall v2 79.1%, v1 73.8%; paired v2 − v1 +5.3 points
(95% interval +2.3 to +9.0). Precision 89.1% (v1 91.0%).

**"Level with copying forward"**: AI-25, v2 92.7% vs B0 89.2%, +3.6 (−0.6 to +8.3): no difference shown. Others: 75.9% vs
92.2%, −16.3 (−21.4 to −11.9).

**"Seven companies, none worse"**: bonds matched, v1 → v2: Gilead +74, Carnival +43, Oracle +36, Intel +33, Corteva +6,
Hertz +2, Sunrun +1.

**"The cost was Hertz"**: +59 bonds the key does not hold, from Hertz's 10-K (HVF III vehicle-financing series and other
asset-backed notes). The answer key leaves securitisation series out by design (week 1). My decision, 2026-12-11: out of
scope; logged as P75 for the next version. v2's result stands as run.

**"Cleared the week's check"**: `manifests/week9_gate.json`, cleared by me on 2026-12-11.

**"Biggest gap left"**: 626 bonds in the starting report but missing from the opening record (v1: 749), the largest
failure class on test.

**Not said aloud.** The P69 label half (a lone year in a bond's name) was left unread by my decision, because it can be a
series year (Mastercard). Meta's result was checked by me against its 2023 10-K. The read-only `debt_signals` server was
built and answers its four tools with at most 2.8 KB. The signal contract held for 400 of 400 records (v1 398).

**If you run long,** drop "But that is where I made the fixes, so it proves little." at 0:42.

## Where every number comes from

| Line | Number | Source |
|---|---|---|
| 0:15 | 73.8%, 91.6% | AI Debt Tracker `docs/test_results.md` |
| 0:42 | 96.2%, 85.8%, 90.9% | `docs/v2_dev.md` |
| 1:04 | 400; 79.1%, 73.8%; +5.3 (+2.3 to +9.0); 92.7 vs 89.2; −16.3 | `docs/v2_test.md` |
| 1:34 | +74, +43, +36, +33; Hertz +59 | `docs/v2_test.md`, "Where the change came from" |
| 2:02 | gate cleared; 626 | `manifests/week9_gate.json`; `docs/v2_test.md` |

## Figures (in this folder)

- `adt-w9-fixes.png`: the five fixes; the annual-report look-back in red.
- `adt-w9-dev.png`: practice data, bonds found: v2 96.2%, B0 90.9%, v1 85.8%.
- `adt-w9-test.png`: unseen data, bonds found, all 400 quarters, the AI-25 and the other 75 companies.
- `adt-w9-gains.png`: bonds matched by company, change from v1; Hertz's 59 extra bonds.

Each has an `.svg` beside it. Every number is read from the project's generated reports.
