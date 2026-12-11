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

---

# Post-GATE-P — what ran after the signature

| stage | result |
|---|---|
| Audio (Kokoro `af_bella`) | 14 beats, **138.55 s** measured · $0.00 |
| Runtime prediction | 416 w × 0.3779 = 157.2 s; actual 138.55 s (**−12%**) |
| B02 lead silence | `lead_silence_s` is read by NO script in `runtime/`; 0.8 s baked into the mp3 instead |
| Pacing solve | RT 1.550 (capped, B10 1.486) / HOLD 0.106–0.747; mean tail 0.45 s |
| `RT_PORTRAIT` | **none needed** — identical reveals in both aspects |
| GATE L | clean |
| GATE A | 10/10 clean |
| GATE W | 10/10 clean |
| GATE B (`--curve-strict`) | **20/20 clean**, both aspects — three fixes |
| Remotion prop audit | 4 beats × 2 aspects, 0 unknown props |
| compile 16:9 | 14/14 slots, no slates → 3840×2160 |
| compile 9:16 | 14/14 slots, no slates → 2160×3840 |
| GATE V | **0 BLOCKER, 0 MAJOR — clean on BOTH 4K masters** |
| GATE T | **not run — `scripts/type_check.py` absent from this tree** |

## Eleven defects, and where each was caught

**Five that no gate can see**, found by reading frames: a coloured needle in
a haystack the beat calls uniform; a detection clock that scored a false
alarm as a detection; B09's captions printed across its own plate; B06's
`precision =` floating a unit above the fraction bar it introduces; and a
hesitant writer that never reached its own correction before the cut.

**Six the gates did catch**: two captions on plate outlines, a portrait
heading measured from the wrong origin, a footer on the safe inset, an outro
whose shapes never changed, and an underfill chain on B02/B11/B13 that took
four attempts — bigger type bled the side margins, a banner bled the top
inset, and the answer was the component's own `contextTitle` + `brandLabel`
plus moving B13's footer into its first play.

## Two toolkit problems, not reel problems

- **`python -I` disables `PYTHONUTF8`**, so the cp1252 crash in
  `pronunciation.py` that this branch already fixed returned on the first
  audio run. Use `-X utf8` plus the env var for child processes.
- **GATE V could not print its own verdict**: `→` and `—` on stdout under
  cp1252, and `compile.py`'s `sh()` surfaces only stderr — so the build
  reported "command failed" with an empty reason. Both are ASCII now.

## One library gap, logged

`ClaudeTitleOutro` is locked to @NikBearBrown and no longer takes a handle.
No shipped outro takes one in both aspects, so B13 is authored in Manim and
the gap is written to `TEMPLATE-MISSES.md`. The skin-lint warning about it is
left standing because it is true.

**Nothing was passed with `--lenient`.**
