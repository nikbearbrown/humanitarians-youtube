# PEDAGOGY — finding-why-the-agent-misses-debt-outside-ai-companies

AI Debt Tracker, week 11 — the first week of the six-week extension. GATE P. This document
exists so that a person decides whether the reel teaches the right thing **before** the cut is
locked, because after the audio lock the timing is fixed and changing an argument means
rebuilding the reel.

---

## What this gate covers

Sixteen items are listed below. Each is a claim the reel makes on screen or in narration, and
each is checked against its source before it is allowed: the numbers against `figdata.json`, the
figures against the author's own SVGs, the relationships against assertions in
`build_beat_sheet.py` that fail the build if they stop holding.

**Nothing below was waived.** If any item had failed, the build would have stopped here and asked.

---

## The one thing this week has to hold in two hands

Week 10 ran the frozen agent and reported a result. **Week 11 reports a diagnosis, and the
difference is the whole editorial problem.**

Nothing was fixed this week. The agent is version 2, exactly as frozen. What the week built was
the *practice data that was missing* — 300 cases for the 75 companies that had only ever
appeared in the final test — and what it produced was a **sorted list of causes**, not a gain.

The temptation is obvious and the reel refuses it throughout: "we found why it misses" must not
be allowed to read as "we fixed why it misses". Every beat that names a cause also names next
week as the fix. B05's fifth row — the only terracotta border in the reel's entire body — is
drawn as a **plan**, visually unlike the four results stacked above it. The build scans the
finished sheet for `"we fixed"`, `"now fixed"`, `"the fix worked"`, `"closed the gap"`,
`"after the fix"` and six more, and refuses to write a sheet that contains any of them.

**The second thing held in the other hand is subtler and sits on one frame.** The recall gap is
**−16.6 points (−21.7 to −12.2)** — entirely below zero, a difference that is shown. The
precision gap is **−0.1 points (−2.0 to +1.8)** — it *crosses* zero, so no difference is shown
in either direction. The author's line is "both list about 92% correct bonds", which is a
statement that nothing was demonstrated, **not** a statement that the two are equal.

So B02 draws both on the same scene and gives them **different chips**: filled for the interval
clear of zero, outline for the one that spans it. The build asserts `gap.hi < 0` and
`prec.lo < 0 < prec.hi`, and recomputes both point estimates from the underlying shares rather
than trusting the figure caption. If either interval ever moved, a different word would be the
right one and the build would stop.

---

## What the reel claims, and why each claim is allowed

### 1. The project is extended by six weeks, to 31 January 2027

The author's own decision, 2026-12-25, recorded in `DESIGN.md` §11.1 and the RUN_LOG. The reel
says "I extended it", in the first person, because it was not a result and not Claude's call.
**Allowed:** README.md, report.md header, FRICTIONAL.md.

### 2. There was no practice data for the 75 companies outside AI

The dev split (`manifests/dev.csv`) holds 95 episodes, all AI-25. The other 75 were in the test
split only, **by design since week 1**. This is the premise the whole week rests on, so B01
draws it as a bar of length nought on the same scale as the other two — an absence you can see,
rather than a zero in a table. **Allowed:** narration_script.md notes, report.md §2.

### 3. Fixing them against the test would have voided the test

Stated as the reason, not as a nicety. It is why the week cost a week. B01 carries it as the
scene's closing note. **Allowed:** FRICTIONAL.md, "Where it resisted".

### 4. 300 practice cases, 75 companies, September 2024 to June 2025, no test quarter

`manifests/gen_dev.csv`, built by `scripts/run_week11.py episodes`; L1 263, L3 33, L2 4, which
sum to 300 and are asserted to. The window and the no-test-quarter line are on the frame in a
bordered band, because they are the condition that makes every other number in the reel usable.
**Allowed:** report.md §3, narration notes.

### 5. 300 of 300 ran, 0 crashes, 227.3 minutes, version 2 unchanged

`docs/gen_dev.md`. "Unchanged" is load-bearing and is asserted to appear in the sheet: if the
agent had been touched, none of the following numbers would describe the thing week 12 starts
from. **Allowed.**

### 6. 77.2% of bonds found, against 93.8% for copying last quarter forward

On **249** episodes graded bond by bond — a smaller n than the 300 that ran, and the 249 is on
the frame in the subtitle. The bars are drawn on a 0–100 track in the figure's own order
(baseline first), so the shortfall is read rather than asserted. **Allowed:** report.md §4,
adt-w11-result.svg.

### 7. The recall gap is −16.6 points, 95% interval −21.7 to −12.2

Paired on the same episodes. The interval is entirely below zero, so **behind** is shown and the
chip is FILLED. The point estimate is recomputed in the build from 77.2 − 93.8; if the figure
caption and the shares ever disagreed, the build would stop. **Allowed.**

### 8. This matches week 9's test result on these same companies (−16.3)

Asserted to land within one point. It is the reason to believe the practice set is a fair stand-in
for the test, which is the methodological claim the whole extension depends on. Said once, on
B07, not oversold. **Allowed:** report.md §4.

### 9. Precision is LEVEL, and "level" never becomes "equal"

92.3% against 92.4%, paired −0.1 (−2.0 to +1.8). That interval spans zero. The reel says *about*,
*level*, and *the problem is bonds it misses, not bonds it invents*. It is forbidden from saying
*more precise*, *better precision*, *as precise as* or *matches the baseline* — all five phrases
are in the build's forbidden list. **Allowed:** report.md §4, narration notes.

### 10. 621 bonds already owed never reach the starting record

The five causes partition the 621 exactly (257 + 214 + 86 + 42 + 22), and the build asserts the
sum. The total is drawn as a figure of its own above the bars, because a bar chart with no total
invites the top bar to be read as the whole problem. **Allowed:** report.md §5,
adt-w11-misses.svg.

### 11. 343 of those were read, then filed as the wrong kind

This is the week's finding and the reason the fix is cheap. 343 is exactly the two highlighted
causes (257 + 86) and the build asserts that identity, so a viewer can add the accent bars up off
the frame rather than take the claim on trust. **Allowed.**

### 12. 240 rows naming a coupon or notes and a due year were kept as something else

offering 108, facility 79, other 53 — asserted to sum to 240, and asserted to be **smaller than
the 343**, because they are a subset of it and must never be drawn as a larger claim.
**Allowed:** report.md §5.

### 13. The 240 are CANDIDATES, found by a text pattern

The author says so twice and the reel says so three times: in B04's kicker, in B04's note, and in
B06's narration ("some may not be real misses"). The build asserts the caveat string reaches the
sheet. Forbidden: *240 bonds recovered*, *will recover*, *confirmed misses*, *will close the
gap*. **This is the single easiest claim in the reel to overstate**, which is why it is guarded
in three places rather than one. **Allowed:** report.md §5, narration_script.md notes.

### 14. Devon's "5.25% due September 15, 2024" was kept as "other"

Quoted verbatim from the opening ledger of the 2024-09-30 episode, with the kind it was actually
filed under. It is evidence, not an illustration, so it is set in mono as a real row. One real
case beats a description of the error class. **Allowed:** narration notes, the run's saved
ledgers.

### 15. Hertz: held as bonds in 4 of 4 quarters — COUNTED, NOT MEASURED

The securitisation notes are in all four practice quarters (7–17 rows each, 3 of them without the
annual-report switch where week 9 found it). But **those quarters have no bond-by-bond answer
key**, so the effect on the score is unknown. B04 gives it the same OUTLINE chip B02 gives an
interval that fails to clear zero: both mean "not shown here". The build asserts
`hertz.measured is False`. **Allowed:** report.md §5, FRICTIONAL.md.

### 16. The gate is cleared, by whom, and what is still unknown

`manifests/week11_gate.json`, cleared by Om Mali on 2026-12-25 after reviewing `docs/gen_dev.md`
and the quarterly note. B06 puts the three chosen fixes and the four open questions **side by
side at the same size**, because a plan shown without what it rests on is the failure this reel's
register exists to avoid. Open defects P74, P66, P67, P71 are drawn; P75 is excluded because it
is scheduled, and the build asserts that exclusion. **Allowed.**

---

## What is deliberately NOT on any frame

- **Any predicted score for version 3.** The author does not have one and says so: "If v3 does
  not beat v2 on the practice set by an interval clear of zero, that is recorded as the result."
- **A count of bonds the fixes will recover.** See item 13.
- **The quarterly note's internal numbers** (96 of 97, 6 of 17, 15 companies with nothing due).
  They are real and they are in `figdata.json`, but B05 has one line for the note and loading it
  with four figures would bury the week's actual finding. The note is reported as *delivered and
  checked*, which is what it is.
- **The 21 hours.** Effort is not evidence.
- **The AI-25 companies' own result.** This week measured the *other* 75. Putting week 10's AI-25
  numbers on a frame would invite the two to be compared as if they came from one run.

## A note on the figures and the logos

The four source PNGs and their SVGs in this folder are **reference**, never slotted as media:
every body beat is rebuilt as a native animated Remotion scene (REBUILD LAW). Devon, Hertz and
O'Reilly appear as the subjects of ledger rows — measured figures and quoted text, not visual
references to the companies — so LOGO LAW does not apply.

## Script and runtime

448 narration words across 10 beats; body beats 41–60 words. The author's script targets
2:00–2:15 at about 300 spoken words. Measured runtime **2:15.9** — narration 135.89s + 0.00s
lead, filled from `lock_durations.py` after the audio lock, never estimated.

The first lock came in at 2:18.1, three seconds over the ceiling. The script carries its own
instruction for that case — *"If you run long, drop 'That is a coding fix, not a model
problem.' at 1:06"* — and that is the cut that was taken. B03 draws *"a coding fix"* in its
foot, so the claim left the narration and stayed on the frame. See BUILD-LOG.md.

---

VERDICT: PASS

Signed: **Om Mali** — 2026-12-25
