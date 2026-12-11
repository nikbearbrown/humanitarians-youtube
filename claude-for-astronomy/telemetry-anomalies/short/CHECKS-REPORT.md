# CHECKS-REPORT — Ep. 21, *telemetry-anomalies*

Written **before the first slate compiles**, per the PROOF GATE.

## Beat classification

```
14 SHOW / 0 justified-HOLD / 0 PUNT-flagged
```

| beat | class | the artifact it names |
|---|---|---|
| B00 | SHOW | composer types the ask; three output lines land in order |
| B01 | SHOW | name card; a card splits down a centre rule, halves fill |
| B02 | SHOW | the overview types itself and corrects its own framing |
| B03 | SHOW | `wall.png`; counts land; a ring finds the failing cell |
| B04 | SHOW | `drift.png`; the onset named, the two sigma bands labelled |
| B05 | SHOW | `flood.png`; three readouts land down the right column |
| B06 | SHOW | a real fraction bar; words, then digits, then the result |
| B07 | SHOW | `persist.png`; five bars collapsing, two readouts |
| B08 | SHOW | a card splits; two rules, four numbers, one closing figure |
| B09 | SHOW | `latency.png`; two panels in which the marker order flips |
| B10 | SHOW | two claims struck through, one question lands accented |
| B11 | SHOW | artifact page; five lines land in order |
| B12 | SHOW | the prompt types itself while the voice reads it aloud |
| B13 | SHOW | title restates poster-style, handle and subline land |

**The PPT test.** No beat is exportable as a static slide. The two closest —
B08 (a card) and B10 (type only) — are authored as motion that *enacts* the
sentence: two rules arriving at their numbers on the spoken figures, and two
claims struck through on the spoken "never".

## Teaching arc

```
FRAMEWORK ✓   WORKED EXAMPLE ✓   FALSIFIABILITY ✓
SCAFFOLDED TASK ✓   BOOKENDS ✓   NO-SOURCE-NO-VERDICT ✓
```

- **FRAMEWORK before examples** — B02 states the whole idea in one breath and
  corrects the misconception the body then dismantles.
- **WORKED EXAMPLE** — B03 → B08 is the episode worked end to end: the
  haystack, the needle, the flood, the precision, the fix, the score.
- **FALSIFIABILITY** — B09 attacks the result with the build's own code:
  the winning rule is 10 s late on a step fault and the order reverses.
- **SCAFFOLDED TASK** — B12 asks the viewer for their own false-alarm count
  *and* their own waiting budget, which is exactly B10's distinction.
- **BOOKENDS** — cold open → BLUF → body → verdict → handoff → title outro.
- **NO-SOURCE-NO-VERDICT** — every B11 line traces to FACTCHECK F1–F8.

## Laws checked at authoring time

| law | state |
|---|---|
| COLD OPEN | B00 is `ClaudeComposerAsk` with its result lines ✓ |
| EXECUTIVE-SUMMARY (Beat 2) | `BrutalistHesitantWriter`, not a card; the correction is the reel's actual misconception; `lead_silence_s: 0.8` set; audio window ≥ 9 s ✓ |
| ILLUSTRATE | the Claude UI appears only at B00, B11, B12, B13. Nine inner beats illustrate ✓ |
| SHOW-DON'T-TELL | every beat carries a `show` block authored before its narration ✓ |
| NARRATION BUDGET | body beats 24–33 words; bookends exempt ✓ |
| HANDOFF | typing in exactly three beats (B00, B02, B12); the prompt is read aloud and discussed ✓ |
| OUTRO | B13 restates the episode title ✓ |
| LOGO | `@HumanitariansAI` chip on B00/B12 (set explicitly), corner bug on every Manim beat ✓ |
| ACCENT | one terracotta moment per beat ✓ (table in SHOTLIST) |
| DOODLE-BANNED | none emitted ✓ |
| REBUILD / EXECUTABLE-EVIDENCE | no screenshots, no lifted figures, no pantry request; five plates computed from local code ✓ |
| MATH-TYPESETTING | MathTex unavailable (no LaTeX, no matplotlib); B06 uses a structured layout with a real fraction bar; algebra verified separately in F4; renderer choice recorded ✓ |
| DOUBLE-CHECK | 12 corrections logged in SOURCES ✓ |
| PROFESSOR BEAR LAW | no beat uses a person icon; not applicable ✓ |

## Boundaries

- **Ep. 03** separates an astrophysical signal from detector noise; here the
  instrument's own health *is* the subject and a detection is a maintenance
  decision, not a measurement.
- **Ep. 28 (Marsquakes)** — nearest neighbour, fenced in FACTCHECK.
- **Eps. 06, 10, 14, 15** — driving, transient triage, spectra, debris.
  Untouched.
- **Eps. 18–20** — calibration, representation, objective-and-constraints.
  This is the decision rule.

## Known gate gap

**GATE T is not shipped.** `scripts/type_check.py` does not exist in this
tree, so the type-lock pass named in SKILL.md cannot run. Recorded here
rather than reported as passed. GATE A, L, W, B and V all run.

## Runtime

```
416 words x 0.3779 s/word (Ep. 20 measured: 154.58 s / 409 w)  = 157.2 s (2:37)
worst observed model error across Ep. 06-20, +10.4%            = 173.5 s (2:54)
ceiling                                                          180.0 s (3:00)
```

## Spend

```
$0.00
```

Kokoro `af_bella` local · Manim CE · Remotion · PIL · numpy. No key is read
by any step. Fellow Tier throughout.

---

## STOP

**GATE P binds here.** `PEDAGOGY.md` is signed. Audio generation follows.
