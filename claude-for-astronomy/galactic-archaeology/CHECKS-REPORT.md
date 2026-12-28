# CHECKS-REPORT — Ep. 19, *galactic-archaeology*

Written **before the first slate compiles**, per the PROOF GATE.

---

## Beat classification

```
14 SHOW / 0 justified-HOLD / 0 PUNT-flagged
```

Every beat names its on-screen artifact in `shot.show`. No beat is a bare
CARD; no beat makes a factual claim the viewer cannot see being made.

| beat | class | the artifact it names |
|---|---|---|
| B00 | SHOW | composer types the ask; three output lines land in order |
| B01 | SHOW | name card; a card splits down a centre rule, halves fill |
| B02 | SHOW | three lines type on, the third underlined in the accent |
| B03 | SHOW | `funnel.png`; three rows label against decade rails |
| B04 | SHOW | `sky.png`; legend teaches ink vs terracotta, note lands |
| B05 | SHOW | `orbit.png`; rosette left, the unmoving point right |
| B06 | SHOW | `iom.png`; axis labels, then a ring drawn round the knot |
| B07 | SHOW | `recover.png`; four bars fill to 99/90 then 33/28 |
| B08 | SHOW | `linkage.png`; the cut is labelled, then 67 lands |
| B09 | SHOW | a card; two rows, the second named in the accent |
| B10 | SHOW | one line types, two are struck through, one lands accented |
| B11 | SHOW | artifact page; five lines land in order |
| B12 | SHOW | the prompt types itself while the voice reads it aloud |
| B13 | SHOW | title restates poster-style, handle and subline land |

**The PPT test.** No beat is exportable as a static slide. The two that came
closest were B09 (a card) and B10 (type only); both were authored as motion
that *enacts* the sentence — a second explanation landing underneath the
first, and two claims being struck through on the spoken "cannot".

## Teaching arc

```
FRAMEWORK ✓   WORKED EXAMPLE ✓   FALSIFIABILITY ✓
SCAFFOLDED TASK ✓   BOOKENDS ✓   NO-SOURCE-NO-VERDICT ✓
```

- **FRAMEWORK before examples** — B02 states the whole idea in one breath
  (stars scatter / orbits do not / change the axes) before any specific lands.
- **WORKED EXAMPLE** — B04 → B06 → B07 is the episode worked end to end: the
  problem seen, the replot seen, then the same clustering run in both spaces
  and scored. 99% and 90% against 33% and 28%.
- **FALSIFIABILITY** — B09 ships the attack on the episode's own claim: a
  statistically significant clump in velocity space is *not* proof of a
  merger, and the Hercules stream is the standing counter-example. B10 then
  generalises it rather than explaining it away.
- **SCAFFOLDED TASK** — B12's prompt applies the lesson to the viewer's own
  work (name what your data conserves; find the axis you never plotted) and
  the narration reads it aloud, then says what to look for.
- **BOOKENDS** — cold open (B00) → BLUF (B02) → body → verdict (B11) →
  handoff (B12) → title outro (B13).
- **NO-SOURCE-NO-VERDICT** — every verdict line in B11 traces to FACTCHECK.

## Laws checked at authoring time

| law | state |
|---|---|
| COLD OPEN | B00 is `ClaudeComposerAsk` with its result lines ✓ |
| EXECUTIVE-SUMMARY (Beat 2 = BLUF) | B02, plain language, gist not teaser ✓ |
| ILLUSTRATE | the Claude UI appears only at B00, B11, B12, B13. Ten inner beats illustrate ✓ |
| SHOW-DON'T-TELL | every beat carries a `show` block authored before its narration ✓ |
| NARRATION BUDGET | body beats 27–33 words; bookends exempt ✓ |
| HANDOFF | B12's prompt is read aloud verbatim and discussed ✓ |
| OUTRO | B13 restates the episode title ✓ |
| LOGO | `@HumanitariansAI` chip on B00/B12 (set explicitly), corner bug on every Manim beat ✓ |
| ACCENT | one terracotta moment per beat ✓ |
| DOODLE-BANNED | none emitted ✓ |
| REBUILD | no screenshots, no lifted figures; six generated plates ✓ |
| DOUBLE-CHECK | 7 corrections logged in SOURCES ✓ |

## Boundaries

- **Ep. 14 (`stellar-spectra-labels`)** — nothing here reads a spectrum,
  measures a metallicity, or classifies by composition. `ideas.md` fences
  this explicitly. It also shaped B09: the falsification beat was chosen to be
  purely dynamical rather than chemical.
- **Ep. 18 (`counting-craters`)** — that episode was about *calibration*;
  this one is about *representation*. Stated in the metadata.
- **Ep. 04, Ep. 07** — galaxy images and cosmological simulation
  respectively. Neither is touched.

## Runtime

```
398 words
x 0.3831 s/word (Ep. 18 measured: 159.75 s / 417 w)   = 152.5 s  (2:32.5)
worst observed model error across Ep. 06-18, +10.4%   = 168.3 s  (2:48.3)
ceiling                                                 180.0 s  (3:00)
```

Under the ceiling in the worst observed case. Measured MP3 durations replace
this estimate entirely at the audio stage — the estimate is a planning tool,
never the clock.

## Spend

```
$0.00
```

Kokoro `af_bella` local · Manim CE · Remotion · PIL · scipy. No key is read by
any step in this build. Fellow Tier throughout.

---

## STOP

**GATE P binds here.** `PEDAGOGY.md` is signed (Om Mali, 11/27/2026, on the
human's explicit written instruction in the build request). Audio generation
follows.

---

# Post-GATE-P — what ran after the signature

| stage | result |
|---|---|
| Audio (Kokoro `af_bella`) | 14 beats, **148.42 s** measured · $0.00 |
| Runtime prediction | 398 w × 0.3831 = 152.5 s; actual 148.42 s (**−2.7%**) |
| Pacing solve | RT 1.550 (capped) / HOLD 0.125–0.653; mean tail 0.45 s |
| `RT_PORTRAIT` | **none needed** — identical reveals in both aspects |
| GATE A | 10/10 clean |
| GATE W | 10/10 clean |
| GATE B (`--curve-strict`) | **20/20 clean**, both aspects — one landscape fix |
| Remotion prop audit | 4 beats × 2 aspects, 0 unknown props |
| compile 16:9 | 14/14 slots, no slates → 3840×2160 |
| compile 9:16 | 14/14 slots, no slates → 2160×3840 |
| GATE V | **0 BLOCKER, 0 MAJOR — clean on BOTH cuts** |

## The gates were nearly clean, and the frames were not

This is the first episode in the run where **GATE V returned clean on both
cuts**. Reading the frames still found six defects.

**What the gates caught (1):** B07's value labels were anchored to the end of
their own bars, so `90% pure` landed on its track outline. Portrait passed
10/10 on the first attempt — unusual, and the result of authoring the restack
from the start rather than retrofitting it.

**What no gate could see (6):**

1. **A wrong sentence.** B08's portrait variant read "Gaia-Enceladus, ~10 Gyr
   ago" directly above a subline reading "about 10 billion years ago" — the
   same fact twice. Every element was correctly placed, legible and
   contrasted, so every gate passed it.
2. **`linkage.png` wasted 40% of its canvas** — a dendrogram reaches whatever
   height its merge sequence happens to reach. Fixed at the source by
   normalising the tallest merge to 92% and cropping to the ink.
3. **B08's "67" closed to 0.09 units on its caption.** Rendered EB Garamond is
   ~0.0093 units of height per font_size point; a 66 pt numeral is 0.62 units
   tall, not the ~0.4 a quick estimate assumes.
4. **B03's three rows read as one block** — the row pitch is fixed by the
   plate's bar geometry at 0.736 units, and the type was sized for a pitch it
   did not have.
5. **B05's two labels closed to 0.16** and read as one run-on line.
6. **A modelling error, before any frame rendered:** the toy satellite was
   first a coherent stream sharing one orbital plane, which traced a band over
   29% of the sky — and B04's whole claim is that there is no pattern in
   position. Rebuilt as a radial merger, it covers 86%.

**And one methodological trap:** B07 was nearly scored with `maxclust`, which
makes single linkage chain everything into one cluster and reports identical
numbers in both spaces — erasing the only difference the episode exists to
show. See `VISUAL-QC.md` §3.

**Nothing was passed with `--lenient`.** There was nothing to pass.
