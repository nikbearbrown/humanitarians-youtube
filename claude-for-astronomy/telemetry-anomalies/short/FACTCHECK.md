# FACTCHECK — Ep. 21, *telemetry-anomalies*

*Ask It Five Times.* · claude-hai · Plain · STUDENTS

Every number spoken or shown is listed here with where it comes from. Nine
claims (C1–C9) are asserted in `assets/gen_telemetry.py`; if any one fails,
no plate is written.

**What is exact and what is a model** is stated for each claim. The
arithmetic in this episode is exact; the spacecraft it is applied to is a
toy, and the episode says so on screen.

---

## F1 — 2,500 channels at 1 sample / 10 s = 21.6 million a day · **C1** — B00, B05

```
2,500 channels x (86,400 s / 10 s) = 2,500 x 8,640 = 21,600,000 readings/day
```

**This is a stipulated spacecraft, not a measured one.** Large science
probes carry thousands of housekeeping channels at rates from 1 Hz to one a
minute; 2,500 at 0.1 Hz sits inside that range and is round enough to follow.
Every later number scales linearly with it, so the *shape* of the result —
not its exact digits — is what the episode claims. Stated in B05's on-screen
citation. **Status: stipulated, arithmetic exact, asserted.**

---

## F2 — α(k) = erfc(k/√2) · **C2**

The two-sided standard-normal tail, computed exactly, not from a table and
not as `1 − Φ(k)` by subtraction — at k = 6 that subtraction loses every
significant digit it has, and k = 6 is on screen.

```
k = 1  ->  0.3173105      k = 3  ->  0.0026998
k = 2  ->  0.0455003      k = 5  ->  5.733e-7
```

All four match the standard normal to better than 0.1%. **Status: verified,
asserted.**

---

## F3 — A 3σ alarm fires 58,316 times a day on noise · **C3** — B00, B05, B06, B07

```
21,600,000 x 0.0026998 = 58,315.6 -> 58,316
```

**Status: computed, asserted.**

---

## F4 — Precision 1 in 58,317 · **C4** — B06

With one real fault a day:

```
            true alarms              1
precision = ------------------- = --------- = 1.715e-5
            true + false alarms    1 + 58,316
```

**The algebra is verified separately from the typography**, as
MATH-TYPESETTING.md requires: `telemetry.precision(3)` returns 1.7149e-5 and
`1/1.7149e-5 = 58,317`, matching the ratio drawn on B06 to the digit.

**"One real fault a day" is a stipulation and a generous one.** Real
spacecraft faults are far rarer than daily, which makes precision *worse*,
not better. The episode takes the number most favourable to the detector and
the detector still loses. **Status: computed, asserted, stated as favourable.**

---

## F5 — Raising the threshold is a real but insufficient fix · **C5** — B05

```
5 sigma  ->  12.4 false alarms a day
6 sigma  ->  0.0426 a day = one every 23 days
```

**Status: computed, asserted.**

---

## F6 — Five-in-a-row: one false alarm every 884 years · **C6** — B00, B07, B08

For an m-of-m consecutive rule, the per-sample rate enters as an **exponent**:

```
false alarms/day = 21,600,000 x alpha(3)^5
                 = 21,600,000 x (2.6998e-3)^5
                 = 3.098e-6 /day   =  one every 884 years
```

Against 6σ's one every 23 days, that is **13,757× fewer**.

**THE INDEPENDENCE ASSUMPTION IS THE OPTIMISTIC END, AND IT IS DISCLOSED.**
`alpha**m` assumes consecutive residuals are independent. Real telemetry is
autocorrelated, so consecutive exceedances are *more* likely than that and
the true collapse is **smaller** than 13,757×. The direction of the error is
stated in `telemetry.false_alarms_per_day`'s docstring and here, because an
undisclosed assumption that flatters the episode's own conclusion is the one
that matters. The qualitative claim — that m is an exponent and k is a
division — does not depend on it. **Status: computed, asserted, assumption
disclosed with its direction.**

---

## F7 — And it finds the drift 67 minutes earlier · **C7** — B08

On the same simulated channel (0.55 σ/hour drift from hour 4), measured from
the fault's onset:

```
6 sigma, once          +5.78 h   (5 h 47)
3 sigma, five times    +4.66 h   (4 h 40)
                       ------- 67 minutes earlier
```

**Measuring from onset is not bookkeeping.** At 3σ a pure-noise channel
crosses every few minutes, so a detection clock started at t = 0 returns
0.3 h — a false alarm scored as a detection — for a fault that has not begun.
`first_detection_h(..., after_h=)` exists for exactly that, and the trap is
recorded in its docstring.

The 67 minutes is **one realisation of one seeded toy channel**, not a
distribution. What is robust is the *sign*: the five-in-a-row rule fires when
the drift itself reaches ~3σ, which is necessarily earlier than when it
reaches 6σ. The minutes would move with the drift rate; the ordering would
not. **Status: computed, asserted, single realisation disclosed.**

---

## F8 — But it is 10 seconds late on a step fault · **C8** — B09

A fault that arrives all at once (+6σ step):

```
6 sigma, once          +30 s after onset
3 sigma, five times    +40 s after onset
                       ------ 10 s later
```

For a drift, waiting costs little because the drift keeps growing while you
wait. For a step there is nothing to wait for, and the whole cost of the
rule is paid as pure delay — at most (m−1) × 10 s = 40 s by construction.

This is the episode's falsification and it is **computed by the same code
that produced the headline, not cited from elsewhere**. **Status: computed,
asserted.**

---

## F9 — The toy run confirms the arithmetic · **C9**

4,000,000 independent standard-normal samples cross 3σ at a rate of
**2.703e-3** against the predicted **2.6998e-3** — within 0.1%. The
simulation is a check on the formula, not a substitute for it: every number
the episode speaks comes from the closed form. **Status: verified, asserted.**

---

## F10 — What the episode does NOT claim

- **Not** that anomaly detection on spacecraft is a bad idea. B11 says the
  model can rank the channels; what it cannot supply is the waiting budget.
- **Not** that 2,500 channels or one fault a day describe a specific mission.
  Both are stipulated and both are named as such on screen.
- **Not** that five is a magic number. B07's plate shows m = 1…5 and the
  claim is about the exponent, not the value.
- **Not** that persistence is free. B09 is the whole counter-case.
- **Not** that real residuals are Gaussian and independent. F6 discloses the
  direction of that error.

---

## F11 — Math typesetting · docs/MATH-TYPESETTING.md

Neither LaTeX nor matplotlib is installed on this host, so Manim's `MathTex`
is unavailable. That document **forbids a silent fall back to ordinary
text** and permits "an equivalent structured layout".

B06 therefore builds the precision ratio structurally in `scenes.py`
(`_frac`): numerator and denominator are separate grouped mobjects, the bar
is a real rule sized to the wider of the two, variables are italic and
operators upright. No raw TeX, no `a / b + c` string. The renderer choice is
recorded here rather than left implicit, and the algebra is checked against
`telemetry.precision()` in F4.

Equation frames are inspected at their revealed states and at 15/50/85% of
B06 in both aspects; results in `VISUAL-QC.md`.

---

## Boundary check against `ideas.md` Notes

`ideas.md` fences Eps. 16–28 off from 01–15. This episode is about
**spacecraft health**: housekeeping telemetry, hardware beginning to fail,
and the rule that decides when a human is woken. It does not:

- separate an astrophysical signal from detector noise (**Ep. 03**),
- triage which transient science events to chase (**Ep. 10**),
- classify a science spectrum (**Ep. 14**),
- choose a driving path (**Ep. 06**) or avoid debris (**Ep. 15**).

**Ep. 28 (Marsquakes)** is the nearest neighbour and is fenced: it pulls a
*science* signal out of wind-dominated seismometer data — the quake is the
result. Here the instrument's own health *is* the subject, and a detection
is a maintenance decision, not a measurement. No plate, number or source is
shared with any earlier episode.
