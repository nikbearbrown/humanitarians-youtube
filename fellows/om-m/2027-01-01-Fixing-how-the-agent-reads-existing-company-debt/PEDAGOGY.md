# PEDAGOGY — fixing-how-the-agent-reads-existing-company-debt

AI Debt Tracker, week 12 — the second week of the six-week extension. GATE P. This document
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

Week 11 reported a diagnosis and fixed nothing. **Week 12 fixed it, and that makes this the first
week of the extension with a genuine improvement to report — and therefore the first with a real
temptation to overclaim.**

The gain is large and it is honest: bonds found outside AI go from 77.2% to 87.2%, paired +9.9
points on an interval that never touches zero. A reel could stop there and be accurate in every
individual number while leaving a viewer with three false impressions. The reel is built to deny
all three:

**It has not been tested.** Version 3 has never seen a test quarter. Every figure here is
practice data, which is precisely why the version was frozen: next week's single run on the
September 2026 reports is the first honest measurement. The build forbids *on the test set*,
*held-out result*, *tested on new reports*, *confirmed on new*, *will hold*, *proves the fix* and
six more, and requires the literal string *not the test* to reach the sheet.

**Precision did not improve.** The paired precision interval is **−0.0 to +0.7**: it touches
zero, so no difference was shown in either direction. "Same precision" is the only honest
reading. *More precise*, *better precision*, *improved precision* and three variants are
forbidden.

**It is still behind.** +9.9 against the agent's own previous version is not the same as beating
the baseline. v3 − B0 is **−6.7 (−10.3 to −3.5)**, the whole interval below zero. *Beats copying
forward*, *closed the gap*, *caught up with copying* and four more are forbidden, and *still
behind* is required on the frame.

**These three live on one scene, B02, and they must not look alike.** Two are differences that
were shown; one is not. So the reel gives them **different chips**: filled for an interval clear
of zero, outline for one that touches it. A viewer reading only the bars would take all three as
findings of the same kind. The outline chip is the only thing on the frame that says otherwise.

## The second thing, which is about arithmetic

**The paired gain is not the difference of the two drawn bars.** 87.2 − 77.2 is 10.0; the paired
estimate is **+9.9**, computed episode by episode in `docs/v3_dev.md` rather than by subtracting
two rounded percentages. The same holds for −6.7 against a raw −6.6, and +0.3 against a raw +0.4.

Week 11 recomputed its gap from its two recalls and asserted equality, which was right for that
week's figures. Doing it here would draw a number the author's report does not contain. So the
paired values are **read** from `figdata.json`, and the build asserts only that each sits within
0.2 of its raw difference — tight enough to catch a typo, loose enough to keep the author's
arithmetic instead of mine.

---

## What the reel claims, and why each claim is allowed

### 1. Three fixes, chosen on 2026-12-25 from last week's sorted misses

Not chosen this week and not chosen by Claude. The author picked them from week 11's output, and
the reel says so in B01's subtitle. **Allowed:** README.md, `manifests/week11_gate.json`.

### 2. The daily job was moved to a locked copy of version 2 **before** any code changed

The ordering is the claim. Changing the reading code would otherwise have changed what the live
daily job does and broken version 2's fingerprint check. 53 of 53 files match the freeze; the job
was run by hand from the copy, exit 0. B01 carries it as the scene's foot because it is what
makes the week safe rather than merely successful. **Allowed:** report.md §2–3, FRICTIONAL.md.

### 3. The scheduled run on 1 January was interrupted and re-run by hand

Recorded, not hidden, and on B01's note. A week that reports only its clean runs is teaching the
wrong thing. **Allowed:** report.md §3, FRICTIONAL.md.

### 4. Only the reading code changed — the answer key and the grader are untouched

This is the condition that makes the entire comparison mean anything: a change to the answer key
or the grader would move the score without the agent reading any better. It is drawn as the
**fourth, grey row** of B01's plate, in the ordinary border, and the build asserts the plate has
exactly three hot rows so it can never be read as a fourth fix. **Allowed:** report.md §2.

### 5. 471 starting reports re-read reusing the model's saved answers, asked again 0 times

The methodological core of the week. The model does not answer identically between runs, so
re-asking it would mix model noise into a measurement of code. 112 dev + 359 practice = 471, and
the build asserts the split sums. **Allowed:** report.md §3, FRICTIONAL.md.

### 6. 300 of 300 and 95 of 95 ran, 0 crashes

`run_week12.py run`. Asserted complete in the build, because a partial run would make every
following figure describe a different set of episodes. **Allowed:** report.md §3.

### 7. 87.2% of bonds found, against 77.2% before and 93.8% for copying forward

On **249** practice episodes graded bond by bond, from 75 companies — both numbers on the frame
in B02's subtitle. The bars are drawn in the author's own figure order, baseline first, so the
remaining shortfall is read rather than asserted. **Allowed:** report.md §4, adt-w12-result.svg.

### 8. The gain is +9.9 points, 95% interval +6.7 to +13.5

Paired on the same episodes, entirely above zero, so a difference **is** shown and the chip is
FILLED. Read from the author's report, not recomputed — see the arithmetic note above.
**Allowed.**

### 9. Precision is the SAME, and "same" never becomes "better"

92.3% against 92.7%, paired **+0.3 (−0.0 to +0.7)**. That interval touches zero. The chip is
OUTLINE, the foot says *no difference in precision is shown*, and six phrasings that would turn
it into a win are in the forbidden list. **Allowed:** report.md §4.

### 10. It is still 6.7 points behind copying last quarter forward

Said in narration on B02, drawn as a FILLED chip on the same frame, and repeated on B07. A gain
over your own previous version is not a win over the baseline, and the reel never lets the two
be confused. **Allowed:** report.md §1, §4.

### 11. Opening misses fell from 621 to 345 — almost half

The week 11 figure and the week 12 figure on one scale. The build asserts the ratio is under 0.60
so "almost half" stays fair. Rows naming a bond but not kept as one: 240 → 77. Hertz cases: 4 →
0. **Allowed:** report.md §4, adt-w12-misses.svg.

### 12. It cost something, and the cost is drawn at the same size as the gain

Repaid bonds still kept 62 → 69; principal right 90.5% → 88.4%. These are on B03 in **ink, at
the same size as the gain lines**, not demoted to a footnote. The build asserts the string *it
cost something* reaches the sheet. A reel that shows a win at full size and its price in grey is
doing the thing this register exists to refuse. **Allowed:** report.md §4, FRICTIONAL.md.

### 13. On the 25 AI companies, nothing changed

96.2% before and after — the build asserts the two are **identical**, not merely close, because
that identity is what makes it a control. One extra wrong bond for Core Scientific is named
rather than smoothed over. **Allowed:** report.md §5.

### 14. Three tries, and two of them scored the same +9.9

**This is the most important teaching beat in the reel and it gets its own scene.** Try 2 and try
3 both scored +9.9. Try 2 was still wrong: it turned Core Scientific's loans into bonds, about 10
worse on the dev split. The build asserts tries 2 and 3 carry the *same* gain, because that
identity is the entire lesson — a week reporting only its final number would have shown +9.9
either way. The practice data is what caught it. **Allowed:** report.md §6, FRICTIONAL.md.

### 15. Version 3 is frozen, and freezing is explained rather than named

56 files and the model fingerprinted. The reel says what a freeze is *for*: it locks the code so
it cannot be tuned after next week's numbers are seen. A viewer who does not already know why
that matters is the viewer this beat is for. **Allowed:** `manifests/v3_freeze.json`,
report.md §7.

### 16. The gate is cleared, by whom, and what is still unknown

`manifests/week12_gate.json`, cleared by Om Mali on 2027-01-01 after reviewing `docs/v3_dev.md`
and approving the freeze. B06 puts the freeze and the open questions **side by side at the same
size**. Open defects P74, P66, P67, P71 are drawn; **P75 is excluded because it closed this
week** — the Hertz fix took it from 4 cases to 0 — and the build asserts that exclusion.

**The gate state is drawn exactly once.** Weeks 10 and 11 both shipped "CLEARED" twice on this
plate, once as the display token and once at the head of the note, because the note was composed
as `f"{state} — {by}"`. No gate counts a word that appears correctly in two places; it was found
by reading the delivered frame. This week's note carries who and when only, and the build asserts
the state string is absent from it. **Allowed.**

---

## What is deliberately NOT on any frame

- **Any prediction of next week's test result.** The author does not have one. The whole
  architecture of the week — freeze, then one run — exists to stop anyone, including the author,
  from forming one.
- **The 9.9 described as the difference between 87.2 and 77.2.** It is not. See the arithmetic
  note above.
- **The five biggest-gaining companies' individual counts** (Optimum +46, Devon +45, O'Reilly
  +35, Danaher +32, Graphic Packaging +27). They are in `figdata.json` and B03 names the
  companies, but putting five more figures on that frame would bury the 621 → 345 the scene
  exists to show.
- **The AI-25 precision figures as a headline.** 93.5% against 93.7% with a paired interval that
  touches zero shows nothing, and giving it a frame would invite it to be read as a cost.
- **The 226 passing tests.** A test count is not evidence that the thing tested is right.
- **The 21 hours.** Effort is not evidence.

## A note on the figures and the logos

The four source PNGs and their SVGs in this folder are **reference**, never slotted as media:
every body beat is rebuilt as a native animated Remotion scene (REBUILD LAW). Devon, Hertz,
Core Scientific, Optimum and the rest appear as the subjects of ledger rows — measured figures
and quoted text, not visual references to the companies — so LOGO LAW does not apply.

## Script and runtime

439 narration words across 10 beats; body beats 45–54 words. The author's script targets
2:00–2:15 at about 300 spoken words. Measured runtime **2:14.7** — narration 134.55s + 0.00s
lead, filled from `lock_durations.py` after the audio lock, never estimated; the assembled
master measures 134.71s. Inside the author's window.

Two trims were taken, in this order:

1. The script's sanctioned trim — *"If you run long, drop 'and the range is well clear of zero'
   at 0:48"* — was taken in advance rather than after a long lock, because B02 draws
   **CLEAR OF ZERO** as a chip. The claim leaves the narration and stays on the frame.
2. That was not enough: the first lock came in at **2:17.2**, over the author's ceiling. B05's
   sentence *"Outside A I, seventy-seven percent up to eighty-seven."* was cut — 8 words that
   repeat B02's headline verbatim, and whose figures W12Week's third row still draws. B05 alone
   was re-synthesised (16.30s → 13.65s), bringing the reel to 2:14.7. No figure left the reel.

See BUILD-LOG.md.

---

VERDICT: PASS

Signed: **Om Mali** — 2027-01-01
