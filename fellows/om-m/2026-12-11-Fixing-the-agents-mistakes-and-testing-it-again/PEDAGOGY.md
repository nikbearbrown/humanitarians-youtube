# PEDAGOGY — fixing-the-agents-mistakes-and-testing-it-again

AI Debt Tracker, week 9. GATE P. This document exists so that a person decides whether the
reel teaches the right thing **before** any audio is generated, because after audio the
timing is locked and changing an argument means rebuilding the cut.

---

## What this gate covers

Sixteen items are listed below. Each one is a claim the reel makes on screen or in
narration, and each is checked against its source before it is allowed: the numbers
against `figdata.json`, the figures against the author's own SVGs, the relationships
against assertions that fail the build if they stop holding.

**Nothing below was waived.** If any item had failed, the build would have stopped here and
asked.

---

## The one thing this week has to hold in two hands

Weeks 2 to 7 all ended at *"no difference shown"*, because every interval crossed zero.
Week 8 ended at a loss that was shown. **Week 9 ends at two things that are both shown,
and they point in opposite directions.**

The fixes worked: paired on the same 400 unseen quarters, v2 − v1 on recall is **+5.3
points (+2.3 to +9.0)**, clear of zero on the low side. The reel is entitled to say so.

And the tracker still loses: v2 − B0 is **−12.5 points (−16.7 to −8.5)**, clear of zero on
the high side. Copying last quarter's report forward is still better than the agent.

A reel that reported only the first half would be reporting a success this week did not
have. The author's own one-line summary is *"It got better, and it is still not the
best"*, and **both halves are drawn on B04, on one signed scale, either side of the same
zero rule.** The build asserts `GAIN.lo > 0` and `FLOOR.hi < 0`, and that the two point
estimates have opposite signs.

---

## What the reel claims, and why each claim is allowed

### 1. Five causes were fixed, using the 95 practice quarters only

P69 (a due year in its own column), P72 (numeric header dates), P70 (a total under half
the bonds read), P68 (a repayment capped at the loans held) and P73 (look back to the
annual report). The build asserts there are exactly five and that exactly one carries the
accent. **Allowed:** DESIGN.md P68–P73, `docs/v2_dev.md` §9.6.

### 2. The fix that mattered was not the one the plan contained

With P68, P69, P70 and P72 in, dev recall was **unchanged at 85.8%** — those fixes changed
records the grader does not reach. Sorting every failure by cause found P73, where **70 of
the 83 missed bonds** sat, at three companies whose quarterly reports do not list bonds one
by one. The build asserts 70 is a majority of 83 and that P73 is the single accented row.
This is the week's method and B01 draws the planned-against-found pair so it reads as a
method and not an anecdote. **Allowed.**

### 3. On practice data: 96.2% against 85.8% and 90.9%

v2 96.2% (94.1–98.0), v1 85.8%, B0 90.9%; v2 − B0 **+5.3 (+3.0 to +7.9)**. Bonds missed 83
before P73, 22 after. The build asserts the ordering and that 96.2% sits inside its own
interval. **Allowed, and qualified — see item 4.**

### 4. And that number proves the least of anything in the reel

The fixes were made on this data. B02 draws the caveat as a **full-width band directly
beneath the result**, not as grey small type, because this is the one figure in the week
that looks best and means least. **Allowed only with that treatment.**

### 5. The code was frozen before the test data was touched

53 files hashed, the same model as version 1 and the same digest, one run approved on
2026-12-10. B03 draws the freeze first and larger than the run, because the run's numbers
mean nothing if the freeze came after them. **Allowed:** `manifests/v2_freeze.json`.

### 6. 400 of 400 quarters, 0 crashes, 30.6 minutes, run once

The build asserts the test split is the **same 400 quarters version 1 ran** — a different
denominator would make v2 − v1 an unpaired comparison and the whole headline invalid.
30.6 minutes is stated with its reason: last week's filing readings were reused.
**Allowed:** `docs/v2_test.md`.

### 7. The output check refused 0 of 400, against version 1's 2

True, and deliberately **not** given the accent on B03. It is the week's only unambiguously
better number and it is not what the week is about. **Allowed, unaccented.**

### 8. The gain is shown: 79.1% against 73.8%, +5.3 (+2.3 to +9.0)

The build asserts `lo > 0`, and that the paired figure agrees with the two printed recalls
to within rounding. If that interval ever reached zero, B04 would be overclaiming and the
build must fail. **Allowed, and this is half the headline.**

### 9. And it is still below the floor: v2 − B0 −12.5 (−16.7 to −8.5)

The build asserts `hi < 0`, and that both intervals fit inside the drawn scale with room
to spare so that no end cap lands on the frame edge and reads as clipped. B0 carry forward
finds 91.6%; B1 regex finds 95.7%. **Allowed, and this is the other half.**

### 10. On the 25 AI companies it is LEVEL with copying forward — never ahead

92.7% against 89.2%, paired **+3.6 (−0.6 to +8.3)**, which **contains zero**. The point
estimate is above the baseline and the interval crosses it, which makes *"better"* the
single most tempting wrong word in the reel. B05 carries its own verdict chip reading
**CROSSES ZERO · no difference shown**, visually distinct from the other group's. The build
asserts `lo < 0 < hi`, and refuses the sheet outright if any of the strings "better than
copying", "beats the baseline", "ahead of copying" or "outperforms" reaches it.
**Allowed with that wording and no other.**

### 11. On the 75 other companies: 75.9% against 92.2%, 16.3 points behind

−16.3 (−21.4 to −11.9), clear of zero. The build asserts the two groups' point estimates
fall on **opposite sides** of the baseline, which is precisely why neither group may
borrow the other's verdict. **Allowed.**

### 12. Precision fell, and the drop is reported as shown

91.0% → 89.1%, paired **−2.0 (−4.3 to −0.3)**, also clear of zero. B07 draws it with the
**same interval grammar as the gain on B04**. Reporting the recall gain as shown while
calling an equally clear precision drop noise would be choosing which interval to believe
by whether it flattered the week. The build asserts `hi < 0`. **Allowed, and required.**

### 13. Seven companies gained matched bonds; none lost any

Gilead +74, Carnival +43, Oracle +36, Intel +33, Corteva +6, Hertz +2, Sunrun +1. The build
asserts every row is positive, because "none got worse" is said aloud, and that the rows
are ranked. **Allowed.**

### 14. The look-back is NOT most of the test gain

Oracle + Intel is **69 of the 195** bonds gained; the reading fixes (Gilead + Carnival) are
**117**. An earlier cut of B06's narration said the look-back was "most of the week's
gain", which is false by a factor of two — it is the fix that mattered on **practice**
data, which is a different claim. The build now asserts `look-back < reading` and
`look-back × 2 < total`. **Allowed only as drawn: the four named companies are 186 of 195,
with each pair bracketed to the fix that produced it.**

### 15. Hertz's 59 extra bonds are out of scope by the author's decision

The look-back took Hertz's car-fleet financing notes from its annual report: **+2 matched
against +59 the answer key does not hold.** The build asserts the extras exceed the match
by more than tenfold, because that gap is the entire reason a person had to decide. The
answer key leaves securitisation series out by design, from week 1. The decision is drawn
as a **dated, first-person record** and labelled *"my decision, not a measurement"*; it is
logged as P75 and version 2's result stands as it ran. Nothing was re-scored.
**Allowed as labelled, and never as a result.**

### 16. The gate is cleared, and what is left is named

I reviewed the code changes and both reports, made the week's decisions, approved the
freeze and the single test run, and cleared the gate (2026-12-11,
`manifests/week9_gate.json`). The largest failure class is unchanged in kind: **626 bonds**
in the starting report but missing from the opening record, against 749 last week. Open
defects P74, P75, P66, P67, P71. The version 2 git tag is made when the week's work is
committed. B08 draws the gate record as the largest object on the frame. **Allowed.**

---

## What is deliberately NOT on any frame

- **The AI-25 paired v2 − v1 figure**, +9.8 (+0.0 to +22.5). Its lower bound is exactly
  zero, so it neither clears zero nor plainly crosses it, and a frame would have to pick a
  reading the number does not support. The AI-25 comparison that **is** drawn is against
  the baseline, where the interval unambiguously crosses zero.
- **Total debt within 2%** beyond a single foot line. 135 of 358 against v1's 133 is a
  third population on top of 400 and 329, and B04 states its denominator rather than
  drawing it.
- **The `debt_signals` server.** It was built this week and answers four tools with at most
  2.8 KB, and it is in the report — but it is not part of the week's measured argument and
  no frame spends time on it.
- **Any cost figure.** The work is local and free; no frame uses one.

---

## A note on the figures and the logos

The four source PNGs and their SVGs in this folder are **reference**, never slotted as
media: every body beat is rebuilt as a native animated Remotion scene. Companies appear on
B06 and B07 as **data row labels in a ledger**, not as visual references to the companies
themselves, so LOGO LAW does not apply and seven logos would turn a ranked chart into a
logo wall.

---

## Script and runtime

681 narration words across 12 beats; body beats 51–71 words, inside the 45–72 band the
series settled on. The author's script sets a 318-word target for six sections, which
twelve beats cannot carry; the reel keeps the series structure and spends as few words per
beat as the evidence allows. See BUILD-LOG.md.

Measured runtime: **3:18.6** — narration 198.57s + 0.00s lead. Filled from
`lock_durations.py` after the audio lock; never estimated.

---

VERDICT: PASS

Signed: **Om Mali** — 2026-12-11
