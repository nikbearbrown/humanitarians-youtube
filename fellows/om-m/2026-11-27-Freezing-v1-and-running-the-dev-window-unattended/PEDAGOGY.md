# PEDAGOGY — freezing-v1-and-running-the-dev-window-unattended

AI Debt Tracker, week 7. GATE P. This document exists so that a person decides whether the
reel teaches the right thing **before** any audio is generated, because after audio the
timing is locked and changing an argument means rebuilding the cut.

---

## What this gate covers

Thirteen items are listed below. Each one is a claim the reel makes on screen or in
narration, and each is checked against its source before it is allowed: the numbers against
`figdata.json`, the geometry against the author's own SVGs, the relationships against
assertions that fail the build if they stop holding.

**Nothing below was waived.** If any item had failed, the build would have stopped here and
asked.

---

## What the reel claims, and why each claim is allowed

### 1. The opening reader's fixes are the week's one clean gain

Bonds found 89.7% → 96.8% on the same 94 reports, opening total debt within 2% 37 → 52 of
76, all three fixes code. **The caveat rides on the same frame**: they were made on the data
they are measured on. FACTCHECK rows 2, 4, 5.

### 2. A clean run is not a correct run

95 of 95 quarters, 0 crashes, 70 minutes. The reel gives that one beat (B03) and then
spends the next one (B04) on the single record the contract refused, because the refusal is
the finding and the clean run is the setup. FACTCHECK rows 15, 16, 19.

### 3. The contract half of the check is NOT MET

This is the author's own verdict in `FRICTIONAL.md` — "I count the contract half of the
check as not met" — and the reel adopts it rather than softening it into "94 of 95 passed".
FACTCHECK row 19.

### 4. v1 is not shown to be better, and not shown to be worse

Recall 85.8% against 90.1%, paired −4.3 points, interval −20.6 to +10.0. **It crosses
zero.** B06 draws that. The reel never says "worse"; `narration_script.md` says plainly:
*Say "no difference shown", not "worse".* FACTCHECK rows 10, 11, 12.

### 5. Total debt improved and is still behind the baseline

32 of 79 against week 6's 26, and against B0's 40. Both halves, always on the same frame.
FACTCHECK row 13.

### 6. The gate is cleared, the tag is not made

Gate CLEARED by Om Mali after manual review, with P68 open (recorded 2026-12-05). The v1 tag is not made. FACTCHECK rows 8, 31.

---

## The thirteen sign-off items

| # | Item | State |
|---|---|---|
| 1 | Every on-screen number is a prop from `figdata.json`; none is typed into a scene | ✓ asserted |
| 2 | All 16 bars in the author's four SVGs re-derive to their printed fractions | ✓ checked |
| 3 | The framing assertion has two halves: v1's recall is lower **and** the interval crosses zero | ✓ asserted |
| 4 | All three intervals straddle zero; the build fails if any stops doing so | ✓ asserted |
| 5 | The reel never uses the word "worse" about v1 | ✓ checked |
| 6 | The refusal exists: company records < 95 of 95, and the refused figure is negative | ✓ asserted |
| 7 | TeraWulf's arithmetic reproduces to within rounding, and is drawn as a stack not an equation | ✓ asserted |
| 8 | Total debt is shown rising on week 6 **and** short of B0 | ✓ asserted |
| 9 | The two "total debt within 2%" measures are relabelled and their denominators differ | ✓ asserted |
| 10 | Question arithmetic closes: 43 + 31 = 74, and 5 + 13 = 18 | ✓ asserted |
| 11 | Week 6's oracle start appears on no frame, per `narration_script.md` | ✓ asserted |
| 12 | The gate is drawn CLEARED by Om Mali after manual review (recorded 2026-12-05), and the v1 tag is shown unmade | ✓ checked |
| 13 | Four unmeasured claims are named constants and every frame using one says so | ✓ checked |

## What is deliberately NOT on any frame

- **Week 6's oracle start.** The author's script says "oracle start is on no figure."
- **Debt against capex and the unannounced share** (not computed in v1, 95 of 95). These
  are absences rather than results, and B03 is already dense. FACTCHECK row 34.
- **A breakdown of the 47 wrong episodes.** Only 15 of 47 flagged is shown; the parent
  population of the 47 is not stated in any source file, so the reel does not imply one.

## Length law

```
12 beats · 8 body beats at 63–72 words (band 45–72) · 767 words total
body 8 beats = 163.8s   ·   bookends 4 beats = 65.5s
measured master runtime: 3:49.3 (229.34s)  (3840x2160 and 2160x3840, 24fps, identical length)
```

This is the longest script in the series — week 6 was 692 words. The week genuinely carries
more: a freeze, an unattended run, a refused record and an epistemic beat that earlier weeks
did not need. Every body beat is still inside the band weeks 2–6 settled on.

---

VERDICT: PASS

Signed: **Om Mali** — 2026-11-27
