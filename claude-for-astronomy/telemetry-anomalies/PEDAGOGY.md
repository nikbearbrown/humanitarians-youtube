# PEDAGOGY — Ep. 21, *telemetry-anomalies*

**GATE P.** Reviewed against the animated `show` events, beat by beat, not
against a page of text.

*Ask It Five Times.* · claude-hai · Plain · **audience: STUDENTS** ·
playlist *AI in Astronomy & Space Science*

---

## The spine question: when to use AI, and when not to

A spacecraft watching itself is a genuinely good use of a model. Thousands of
channels, subtle couplings, drifts no human would catch by eye — rank them,
by all means.

And then the arithmetic. Twenty-one point six million readings a day means
twenty-one point six million chances to be wrong. A three-sigma alarm fires
**58,316 times a day on noise alone**, which makes one alarm in 58,317 worth
reading. The instinct — make the detector better, make it more sensitive — is
exactly backwards, and the episode shows why with a number rather than an
argument.

The fix is not a model at all. Keep the same threshold and ask it five
samples in a row. The per-sample rate enters as an **exponent**, so the false
alarms fall from 58,316 a day to one every 884 years — and because a real
drift keeps drifting, it is caught *sooner* too: 13,757× quieter and 67
minutes earlier than a six-sigma threshold.

Then the honest limit. That rule is **ten seconds late** on a fault that
arrives all at once, and on that fault the ordering reverses. Which rule is
right depends on how fast the particular failure destroys the hardware — and
that number is not in the telemetry. It is in the engineering.

That is the transferable lesson: **the detector is rarely the lever. The
decision rule is, and the budget for it comes from outside the data.**

---

## Why this is the right level for the audience

- **The only mathematics is multiplication and an exponent.** 21.6 million
  times a small number; then that small number raised to the fifth.
- **The misconception is named and corrected on screen** in B02, by a writer
  who gets it wrong first — which is how most viewers will be holding it.
- **The counter-intuitive result is shown twice**: as a bar collapse (B07)
  and as two rules side by side (B08), because "quieter *and* faster" is the
  claim a viewer will most want to disbelieve.
- **The one real equation gets a real fraction bar.** No `TP/(TP+FP)` string.

## Honest limits, stated on screen

- B05's citation names the fleet size and that α(k) is exact, so a viewer
  knows which parts are stipulated and which are arithmetic.
- B03's citation says 96 of 2,500 — the plate shows a sample, not the fleet.
- B04's citation gives the drift rate, so the 67 minutes is traceable to an
  assumption rather than presented as a universal.
- B09 exists to limit the episode's own headline.
- B10 says plainly that the deciding number is not in the data.

## What I checked, beat by beat

| beat | the question I asked | verdict |
|---|---|---|
| B00 | Does the cold open state the real problem? | yes — the three lines are the episode |
| B01 | Does it say what the episode is for? | yes |
| B02 | Is the correction the reel's actual misconception? | yes — "more sensitive" is what B05–B07 dismantle |
| B03 | Can a viewer really not spot the fault? | yes — every trace is ink, which is the point |
| B04 | Is the drift obvious once zoomed? | yes |
| B05 | Does the flood land as a number, not a vibe? | yes — 58,316, with decade rails behind it |
| B06 | Is the ratio typeset, not written as prose? | yes — real bar, grouped halves |
| B07 | Is "exponent, not division" visible? | yes — five bars down a log scale |
| B08 | Is the comparison fair? | yes — same channel, same data, two rules |
| B09 | Does the falsification genuinely bite? | yes, and it is recomputed, not cited |
| B10 | Does it generalise, or excuse? | generalises, and names where the answer lives |
| B11 | Does every verdict line trace to a source? | yes, F1–F8 |
| B12 | Is the prompt worth a viewer's time? | yes — it asks for both halves of B10 |
| B13 | Does it restate the title? | yes |

## Where I pushed back during authoring

1. **`wall.png` was drawn with the failing channel in colour**, which made
   the beat's own claim false on its own plate. Redrawn all-ink.
2. **The planned headline was wrong.** "Persistence is nearly free" does not
   survive contact with a 3σ single-sample baseline. The comparison was
   rebuilt at equal false-alarm rate, where the result is stronger.
3. **The detection clock was scoring a false alarm as a detection**, because
   at 3σ a noise channel crosses long before the fault begins.
4. **The independence assumption flatters the conclusion**, so its direction
   is disclosed rather than buried.
5. **"One real fault a day" is generous to the detector** and is labelled as
   such — the detector still loses.

## One deviation from current doctrine, recorded

The channels table in `ai-explainer/SKILL.md` now assigns `claude-hai` the
Kokoro voice **`am_onyx`**. Episodes 06–20 of this playlist were narrated by
**`af_bella`**. Changing the narrator in the middle of a running series is an
editorial harm the doctrine change did not intend, so this episode keeps
`af_bella` and the deviation is logged in `beat_sheet.json`, `SOURCES.md`
and here. If the playlist is ever rebuilt, it should move to `am_onyx` as a
whole rather than from Ep. 21 onward.

**GATE T could not be run**: `scripts/type_check.py` is not present in this
tree. Recorded, not reported as passed.

---

## VERDICT: PASS

Clear to generate audio. Fellow Tier, $0.00, nothing published.

**Om Mali**
11 / 12 / 2026
