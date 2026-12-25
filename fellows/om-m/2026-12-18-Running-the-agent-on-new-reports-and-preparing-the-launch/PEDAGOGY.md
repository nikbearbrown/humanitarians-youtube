# PEDAGOGY — running-the-agent-on-new-reports-and-preparing-the-launch

AI Debt Tracker, week 10 — the last week of the plan. GATE P. This document exists so that a
person decides whether the reel teaches the right thing **before** the cut is locked, because
after the audio lock the timing is fixed and changing an argument means rebuilding the reel.

---

## What this gate covers

Fifteen items are listed below. Each is a claim the reel makes on screen or in narration, and
each is checked against its source before it is allowed: the numbers against `figdata.json`, the
figures against the author's own SVGs, the relationships against assertions in
`build_beat_sheet.py` that fail the build if they stop holding.

**Nothing below was waived.** If any item had failed, the build would have stopped here and asked.

---

## The one thing this week has to hold in two hands

Week 9 ended at a gain that was shown and a floor it still sat under. **Week 10 inverts the
shape and keeps the discipline.**

On reports nobody had seen, the tracker is **behind overall**: 81.4% of bonds against copying
last quarter forward's 95.7%. Paired on the same 72 quarters that are graded bond by bond, that
is **−13.1 points (−21.8 to −5.6)** — an interval entirely below zero.

And on the 25 AI companies it is **ahead**: 99.0% against 89.7%, paired **+9.3 points (+0.0 to
+20.3)** on **nine** quarters. The lower bound is **exactly zero**.

The author's own note is the governing sentence: *"'Ahead' is fair but the interval touches
zero."* So the reel says **ahead**, and never *clear of zero*, *shown*, or *significant*. The
build asserts `R_ALL["vs_b0"]["hi"] < 0` and `R_AI["vs_b0"]["lo"] == 0.0` — if the AI interval
ever moved off zero in either direction, the build would stop, because a different word would
then be the right one.

The number that generalises is the one that leads. **B02 carries the overall result; B03 splits
it.** A reel that opened on the AI-25 would be reporting a week this one did not have.

---

## What the reel claims, and why each claim is allowed

### 1. The tracker now runs by itself, every morning at 9:00

`scripts/live.py daily`, scheduled with Windows Task Scheduler via `scripts/live_daily.ps1`. It
brings in new notes data, runs only companies whose filings changed, and grades any record whose
report has arrived. Tested by hand and once through the scheduler. **Allowed:** README.md,
report.md §6, RUN_LOG 2026-12-18.

### 2. The code is frozen, exactly as tested last week

`live.py` refuses to run if any of the **53 files** in `manifests/v2_freeze.json` or the model
digest has changed. This is load-bearing: it is the whole reason the replay numbers mean
anything. B01 draws it as a condition of the loop, not as a footnote. **Allowed.**

### 3. Only the last step of the daily loop waits on someone else

Grading is the one step that needs the company's own official report, and it is the only step
B01 gives the accent. The build asserts exactly one `hot` step and that it is the fourth.
**Allowed.**

### 4. The September run is a REPLAY, and is called one everywhere

This is the condition the author cleared the week's gate on, and it is the single most important
honesty in the reel. The Q3 2026 reports already existed when the tracker read them; each run was
cut off at the moment its report was filed. **Unseen, but not run before the report existed.**
The build asserts that exact caveat string reaches the beat sheet, and refuses the sheet if any
of `ran live on` or `the first live run` appears anywhere in it. **Allowed only as a replay.**

### 5. 99 of 99 ran, 0 crashes, 73.3 minutes; 91 graded, 8 awaiting

The 8 reports filed in December wait for the December notes data and are graded automatically
when it arrives. The gap between **99 run** and **91 graded** is on the frame, because a reader
who sees only 91 would think 8 runs failed. **Allowed:** report.md §3, `docs/live.md`.

### 6. Overall: 81.4% against 95.7% and 98.9% — behind both

v2 81.4%, B0 carry-forward 95.7%, B1 text patterns 98.9%. The build asserts `v2 < b0 < b1`.
B02 draws all three on one scale and states the verdict as *behind them both*. **Allowed, and
this is the number that leads.**

### 7. The paired difference is on a SMALLER n than the recall row

91 companies are graded; **72** quarters are graded bond by bond, which is what a paired
difference can be computed on. Both n's are drawn, beside each other, on B02 and B03. A paired
interval printed under a recall row without its own denominator invites the reader to attach it
to the larger number. **Allowed only with both n's on the frame.**

### 8. Overall paired: −13.1 (−21.8 to −5.6), entirely below zero

The build asserts `hi < 0`, and that the interval fits inside the drawn scale (−28 to +24) with
room to spare, so no end cap lands on the frame edge and reads as clipped. **Allowed.**

### 9. On the AI-25: ahead — +9.3 (+0.0 to +20.3), on nine quarters

The point estimate is above the baseline and the lower bound is **exactly zero**. B03 draws that
band running precisely to the dashed zero rule and gives it an **OUTLINE** verdict chip; the band
clear of zero gets a **FILLED** one, so the two readings are distinguishable without reading a
word. The **9** is drawn beside the figure, not in a footnote. The build asserts `lo == 0.0` and
`paired_n == 9`, and refuses the sheet if any of `significantly ahead`, `significantly better`,
`beats copying forward`, `beats the baseline`, `better than copying`, `outperforms` or `proves it
works` reaches it. **Allowed with the word "ahead" and no stronger one.**

### 10. The pattern reader is LEVEL with it on the AI-25, never beaten

v2 − B1 on the AI-25 is **−1.0 (−4.9 to +0.0)** — the upper bound is exactly zero. On a week
where the tracker's best showing is against one baseline, the other baseline's reading has to
travel with it. The build asserts `vs_b1["hi"] == 0.0`. **Allowed.**

### 11. On the other 72 companies: −16.0 (−25.1 to −8.0)

Clear of zero on the high side. The build asserts the AI and other-company point estimates fall
on **opposite sides** of the baseline, which is exactly why neither group may borrow the other's
verdict. **Allowed.**

### 12. AMD: 8 of 8 against copy-forward's 4 of 8 — and 12.7% too high

The demo is the week's one worked example and it carries its own cost on the same frame. The four
new bonds all came from **one term sheet, 13 August 2026** — the build asserts
`v2.matched − b0.matched == new_bonds`, so the arithmetic of the claim cannot drift. Total debt
is $7.976 bn in the ledger against $7.079 bn in the report: **+12.7%, not within 2%**, and the
build recomputes that percentage from the two raw figures rather than trusting the typed one.
**Allowed, and required with the overshoot on the same frame.**

### 13. Launch: contract 1.0, five documents, a re-runnable demo — and the gap

Contract 1.0 is the week 7 draft's rules with only the version changed; `demo.py --fresh` ran
from an empty data folder in **121 s** with an identical transcript. The **fifth** row of B05 is
the gap — *still behind on companies outside AI* — and it is the row that carries the accent, so
the delivery list cannot read as an unqualified win. **Allowed only with the gap accented.**

### 14. The gate is cleared, and by whom, and on what

Cleared by Om Mali on 2026-12-18 after reviewing `docs/live.md`, `docs/findings.md` and
`docs/demo.md` (`manifests/week10_gate.json`). The state is **one token** in the display slot; who
cleared it and where it is recorded sit in the note beneath. **Allowed.**

### 15. Four things the author still does not know

Whether today's records are right (first grades February to April 2027); why the companies
outside AI lag; how wide the AI result really is on nine quarters; and whether the pattern reader
is a fair comparison at all, since it reads the filings the tracker chose to keep. B06 draws
these as the reel's closing frame, at full size, with open defects P75, P74, P66, P67 and P71
beneath. **Allowed, and required — this is the beat the week ends on.**

---

## What is deliberately NOT on any frame

- **Any claim that the tracker ran live and was graded ahead of a report.** It did not. The
  first such grades arrive with the Q4 2026 reports, February to April 2027, and that sentence is
  on B01's foot.
- **Precision.** v2 91.6% against B0's 95.5% and B1's 95.6%. It points the same way as the recall
  story and would be a fourth number on an already dense B02; it is in `figdata.json` and in the
  description, not on a frame.
- **Total debt within 2% across the replay** (24 of 83 against 34 and 38). A third denominator on
  top of 91 and 72. The AMD overshoot carries that idea on B04 with one company's figures.
- **The daily runs' own result.** 25 of 25, 0 crashes, 19.0 minutes is drawn; the grades those
  records predict are not, because they do not exist yet.
- **Any cost figure.** The work is local and free; no frame uses one.

---

## A note on the figures and the logos

The four source PNGs and their SVGs in this folder are **reference**, never slotted as media:
every body beat is rebuilt as a native animated Remotion scene (REBUILD LAW). AMD appears on B04
as the subject of a ledger comparison — a row of measured figures, not a visual reference to the
company — so LOGO LAW does not apply.

## Script and runtime

479 narration words across 10 beats; body beats 42–58 words. Measured runtime **2:20.3** —
narration 140.31s + 0.00s lead, filled from `lock_durations.py` after the audio lock, never
estimated. The author's script targets 2:00–2:15 at 291 spoken words; this reel runs 5.3s over
that ceiling. Trimming to the letter of the target would cost either the replay caveat (item 4)
or one of the paired n's (item 7), and both are load-bearing. See BUILD-LOG.md.

---

VERDICT: PASS

Signed: **Om Mali** — 2026-12-18
