# PEDAGOGY — testing-an-ai-agent-on-data-it-has-never-seen

AI Debt Tracker, week 8. GATE P. This document exists so that a person decides whether the
reel teaches the right thing **before** any audio is generated, because after audio the
timing is locked and changing an argument means rebuilding the cut.

---

## What this gate covers

Fifteen items are listed below. Each one is a claim the reel makes on screen or in
narration, and each is checked against its source before it is allowed: the numbers
against `figdata.json`, the geometry against the author's own SVGs, the relationships
against assertions that fail the build if they stop holding.

**Nothing below was waived.** If any item had failed, the build would have stopped here and
asked.

---

## The one thing this week inverts

Every episode from week 2 to week 7 ended in the same place: the paired interval crossed
zero, and the honest sentence was *"no difference shown"*. **Week 8 does not.** v1 − B0 on
recall is −17.8 points with a range of −22.8 to −13.2, clear of zero on the low side, so
the reel **is** entitled to say the tracker lost — and B03 says it plainly.

The entitlement is not universal, and that is the second half of the frame. On the 25 AI
companies the paired difference is −6.3 (−18.5 to +5.2), which **does** contain zero. There
the sentence goes back to "no difference shown", and B06 says it in those words and draws
the two verdicts differently. A reel that said "it fails everywhere" would be overclaiming
by exactly one subgroup, and the build asserts both halves.

---

## What the reel claims, and why each claim is allowed

### 1. The test split is 400 company-quarters, held back since week 1

v1 ran on it **exactly as frozen in week 7** — 48 files hashed, 0 changed, the week 7
grader amendment logged, the model digest unchanged, verified before every run. The split
is 25 AI companies (100 quarters) and 75 companies the tracker had never read (300). The
build asserts 100 + 300 = 400. **Allowed:** `docs/test_results.md`, FRICTIONAL.md.

### 2. 400 of 400 finished, 0 crashes, 276 minutes, three sessions

The system stopped the run twice for low memory, after 34 and after 81 quarters. Each
resume skipped finished quarters and continued the rest from checkpoints, **so every
quarter ran once** — which is the only thing that makes a one-pass test legitimate. The
reel states the stops rather than reporting one clean run.

**The three session lengths are never drawn as an addition.** 47 + 43 + 185 is 275, and the
reported total is 276, because each length is rounded to the minute. B01 draws the three as
proportional widths and states the total separately. The build asserts the discrepancy is
within rounding and refuses to let the frame resolve it as a sum. **Allowed with that
constraint.**

### 3. 398 of 400 company records valid; 12 of 12 sector records

The two refused are Goodyear and Occidental: opening totals summed from the wrong
balance-sheet lines (P70), then repayments subtracted past them (P68). The build asserts
company records are strictly short of 400, because the refusal is the contract working.
**Allowed.**

### 4. The complete results table — the week's stated check

| | recall | precision | total debt within 2% |
|---|---|---|---|
| B1 regex, applied naively | 95.7% | 92.7% | 174 of 358 |
| A4 v1, oracle start | 95.7% | 91.4% | 169 of 358 |
| B0 carry forward | 91.6% | 92.6% | 163 of 358 |
| v1, the full agent | 73.8% | 91.0% | 133 of 358 |

Recall and precision are on the **329** quarters graded bond by bond; total debt is on the
**358** gradable on total debt; the run itself is **400**. Three populations, and each
column head carries its own denominator on the frame. The build asserts all three differ.
**Allowed.**

### 5. v1 is last on every column it is graded on

True of all three columns above. Stated as a verdict, not as a ranking of systems, because
A4 is not a system. **Allowed.**

### 6. v1 is below the floor, and the interval proves it

−17.8 points (−22.8 to −13.2), paired on the same quarters. The build asserts `hi < 0`. If
that interval ever reached zero, B03 would be overclaiming and the build must fail.
**Allowed, and this is the week's headline.**

### 7. The oracle start recovers it: +21.9 points (+17.4 to +26.8)

Given B0's starting ledger — **borrowed from the answer key** — the same readings of the
same filings find 95.7%. So the loss is located in one step, not in the model's reading of
new filings.

**A4 is not a system anyone could run**, and every frame that shows it says so in its own
note. The build asserts that note contains the words "answer key". An oracle start
presented as a result would be the most misleading thing this reel could put on a frame.
**Allowed with that constraint.**

### 8. 801 bonds lost, by cause; 483 of them read without a due year

483 + 159 + 78 + 43 + 38 = 801, asserted. The build also asserts the yearless class is
larger than the other four together (483 > 318), or "most of that is one thing" would be
false. Mastercard: **24 of 24** bonds found, with coupons and amounts, not one year — the
build asserts got == of, because a partial find would make it an ordinary miss instead of
the clearest illustration in the week. Across all 400 opening ledgers, 1,529 of 4,700 bonds
had no year. **Allowed.**

### 9. A yearless bond is a miss, and never an extra

The grader pairs a bond to the answer key on its **issuer and its due year**. A bond with
no year can never be paired, so recall falls and precision is untouched. The build asserts
the shape this explains actually holds: recall falls by more than 15 points while precision
stays within 3. This is the sharpest thing the week teaches and it is unreadable from the
table. **Allowed.**

### 10. On the 25 AI companies: 82.9% against 89.2%, no difference shown

−6.3 (−18.5 to +5.2) **contains zero**, asserted. The frame says "crosses zero — no
difference shown" in those words, and does not say the tracker holds up there as a measured
result. **Allowed with that wording.**

### 11. On the 75 other companies: 71.6% against 92.2%, 20.6 points behind

−20.6 (−26.2 to −15.5), clear of zero, asserted. **Allowed.**

### 12. That the reader fits the AI-25's tables is the author's reading

Every fix to the opening reader was made on AI-25 development reports. That this is *why*
the other 75 are worse is stated on the frame as a reading, not a measurement. **Allowed as
labelled.**

### 13. The investigators add +0.1 points; the exhibits add +0.4

Neither is visible at this scale, and B07 proves it by drawing both **on the deficit's own
scale** — the 17.8-point gap runs the full width, the two gains are slivers. The build
asserts each is an order of magnitude below the deficit. Four companies at a time is 1.11×
faster, which the build re-derives from 9.1 and 8.2 minutes rather than accepting a typed
ratio. A5 was not run. P71 cost one ablation 40 quarters to a seven-second empty reply from
SEC; all finished on resume and v1's own run was untouched. **Allowed.**

### 14. One test pass, and two runs were reduced

Nothing here can be tuned on, and the split is opened once more at most. B2 and A2 ran on
the 25 AI companies only; B2's 93.3% is a foot line on B02, labelled as such, and is not a
table row. The 483 is an upper bound on what one fix could recover, not a forecast. Why 159
bonds are missed even when their years were read is not known. **Allowed, and all of it is
on B08.**

### 15. The gate is cleared, the tag is not made

I reviewed the week's outputs manually and cleared the gate (recorded 2026-12-05, `logs/RUN_LOG.md`).
The v1 git tag is still the author's to make. B08 draws the gate record as the largest object on the frame. **Allowed.**

---

## What is deliberately NOT on any frame

- **The B1 paired difference** (−21.9, −26.8 to −17.4). It is numerically the mirror of the
  A4 gap to one decimal, because B1 and A4 land on the same 95.7% recall. Putting both on a
  frame would let one comparison read as two pieces of evidence. The A4 gap is the one the
  diagnosis needs, so it is the one that is drawn; B1 stays a row in the table.
- **Week 7's development figures.** FRICTIONAL.md gives v1's dev recall as 90.9% against the
  baseline; week 7's own build recorded 90.1%. Unresolved, so on no frame. B03 refers to
  last week only as "every interval crossed zero", which both versions support.
- **The 81-episode subset** that holds the 483. It is in B04's subtitle as context, never as
  a bar, because it is a count of episodes among a frame of bond counts.
- **Any cost figure.** The cost table exists in the project; no frame uses it.

---

## Script and runtime

767 → 655 narration words across 12 beats; body beats 52–60 words, at the **bottom** of the
45–72 band the series settled on. The author's script sets a 312-word target for six
sections, which twelve beats cannot carry; the reel keeps the series structure and spends
as few words per beat as the evidence allows. See BUILD-LOG.md.

Measured runtime: **3:08.4** — narration 188.42s + 0.00s lead. Filled from lock_durations.py after the audio lock; never estimated.

---

VERDICT: PASS

Signed: **Om Mali** — 2026-12-04
