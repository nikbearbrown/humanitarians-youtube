# SOURCES — Ep. 21, *telemetry-anomalies*

## Primary — the statistics this reel implements

**The two-sided normal tail**, `erfc(k/√2)`, from the C standard library via
Python's `math.erfc`. Exact; no table, no approximation. (F2)

**The multiple-comparisons / base-rate argument.** Standard statistics, not
a citation: S independent tests at per-test rate α give S·α expected false
positives, and an m-of-m consecutive rule gives S·α^m under independence.
The episode derives both on screen rather than quoting them.

**Spacecraft telemetry anomaly detection** — the practice this episode is
about: ML models watching thousands of housekeeping channels for hardware
that is starting to fail (NASA/JPL work on SMAP and MSL telemetry; ESA
mission-control anomaly detection on Mars Express and OPS-SAT). Read as
background to confirm that the alert-fatigue problem is the real operational
bottleneck and not a framing invented for this video. **No number is taken
from any of it** — every figure on screen is computed by `assets/`.

## Context — read, shaped the script, not on screen

- Persistence / "m-of-n" confirmation logic is standard practice in flight
  software fault detection, isolation and recovery (FDIR). The episode
  presents it as arithmetic rather than attributing it, because the claim
  being made is about the exponent, not about who invented the rule.

## Corrections and decisions logged (DOUBLE-CHECK LAW)

1. **`wall.png` drew the failing channel in terracotta.** The beat's claim is
   "you cannot find it by looking" — and the eye goes straight to the one
   coloured line. The plate contradicted its own sentence. Every trace is now
   ink, and the reveal is a ring drawn by `scenes.py` after the narration has
   asked, with the cell position derived from the generator's own grid.

2. **The first detection clock scored a false alarm as a detection.** At 3σ a
   pure-noise channel crosses every few minutes, so "time to detect" came
   back as 0.3 h for a fault that starts at 4 h. `first_detection_h` now
   takes `after_h` and the trap is written into its docstring.

3. **The planned claim "persistence is nearly free" was wrong and was
   dropped.** Measured against a *single-sample 3σ* baseline it costs ~4.5
   hours. The honest comparison is at equal-or-better false-alarm rate, where
   five-in-a-row beats 6σ on *both* axes — 13,757× quieter and 67 minutes
   sooner. The episode makes that comparison instead.

4. **The independence assumption is disclosed with its direction.** `α^m`
   assumes consecutive residuals are independent; real telemetry is
   autocorrelated, so the true collapse is smaller than 13,757×. An
   undisclosed assumption that flatters the conclusion is the one that
   matters. (FACTCHECK F6)

5. **"One real fault a day" is generous to the detector.** Real faults are far
   rarer, which makes precision worse. The episode takes the number most
   favourable to the thing it is criticising. (F4)

6. **`flood.png` ran off the bottom of its own axis.** At k = 7 the rate is
   5e-5/day, below an earlier [-2, 6] log axis, taking the 6σ drop line with
   it. Widened to ten decades, and the curve is **stopped** where it would
   leave rather than clamped — a clamped curve draws a flat run along the
   edge, which on a log plot reads as "it levels off".

7. **`latency.png` opened after the fault had already happened.** Windowed
   from the onset exactly, the step panel began with the trace already
   displaced and the jump — the entire reason that panel exists — fell off
   the left edge. Three tenths of each panel is now pre-fault.

8. **`drift.png` wasted its bottom fifth.** The fault drifts upward only, so
   at ±9σ the lower band held nothing and the scale-to-fit shrank the part
   that matters. Trimmed to ±8σ on a shorter canvas; the band stays symmetric
   because the test is two-sided.

9. **`persist.png` left a quarter of the plate empty** on the right. Even
   pitch across the full width.

10. **MathTex is unavailable on this host** (no LaTeX, no matplotlib).
    MATH-TYPESETTING.md forbids a silent fall back to a prose ratio, so B06
    builds the fraction structurally — real bar, grouped halves, italic
    variables. The choice is recorded, not implicit. (F11)

11. **The series voice was kept against current doctrine.** The channels
    table in `ai-explainer/SKILL.md` now gives `claude-hai` the Kokoro voice
    `am_onyx`; Eps. 06–20 of this playlist were narrated by `af_bella`.
    Changing narrator inside a running series is an editorial harm the
    doctrine change did not intend. `af_bella` is kept, the deviation is
    logged in `beat_sheet.json`, `PEDAGOGY.md` and here, and the note says
    that a future rebuild should move the whole playlist at once rather than
    from Ep. 21 onward. **Flagged to the user in the delivery report.**

12. **No model names, no version numbers, no counts that drift.** Nothing in
    this episode dates, by design — the arithmetic is the whole content.

## Spend

```
$0.00
```

Kokoro `af_bella` (local) · Manim CE · Remotion · PIL · numpy. No key is read
by any step of this build. Fellow Tier throughout.
