# VISUAL-QC — Ep. 19, *galactic-archaeology*

A gate passing is not the frame being right. This build is the sharpest case
of that so far: **GATE V came back 0 BLOCKER / 0 MAJOR on both cuts**, and
reading the frames still found six defects, one of them a wrong sentence.

**Final state: 0 BLOCKER, 0 MAJOR, both cuts. Nothing was passed with
`--lenient` — there was nothing to pass.**

---

## 1. Defects the gates caught (1)

### GATE B, landscape — a value label sitting on the track

B07 places four value labels beside four bar tracks. They were anchored to
the end of *their own bar*, which is fine for a bar at 99% and wrong for one
at 90%: `90% pure` landed at x 4.13..5.17 while its track ran to 4.60.

GATE B called it `label on a curve/line`. Fixed by anchoring every value to a
**constant** x past the end of the track — the row alignment already ties a
number to its bar, so the x does not have to.

The portrait pass was clean on the first run, which is unusual: Ep. 18 failed
5 of 10 portrait scenes. The difference is that this reel was authored with
the portrait restack in mind from the start (side-by-side pairs, no stacked
value-over-caption-over-bar).

---

## 2. Defects no gate could see, found by reading frames (6)

### 2a. A wrong sentence — B08, portrait only

The portrait variant of the name line read **"Gaia-Enceladus, ~10 Gyr ago"**
while the subline directly beneath it still read **"about 10 billion years
ago"**. The same fact, twice, one line apart.

This is a content duplication, not a geometry error. GATE A, W, B and V all
passed it in both aspects, because every element was correctly placed, legible
and well contrasted. It was obvious in the first portrait frame opened.

Fixed by dropping the portrait-only variant — landscape had it right all
along.

### 2b. `linkage.png` wasted 40% of its own canvas

A dendrogram's height is whatever its merge sequence happens to reach — here
about 0.55 of the nominal range — so the drawing occupied the lower 60% of the
plate and the top was empty. Inside a Manim figure band that is not neutral:
the plate is scaled to fit its frame, so the dead space shrinks the actual
content and leaves a gap under the title. FILL-THE-CANVAS LAW calls that a
defect, and **no gate can see inside a plate**.

Fixed in the generator: the merge sequence is now computed first, then drawn
with the tallest merge normalised to 92% of the range, and the result is
cropped to its ink. 1560×820 → **1556×581**. `scenes.py` hard-codes plate
ratios, so that constant was updated too, and B08's plate widened from 6.20 to
7.00 units to keep the figure band filled.

### 2c. B08 — "67" touching its caption

The numeral's box closed to **0.09 units** on the caption below it. Rendered
EB Garamond runs about **0.0093 Manim units of height per font_size point**,
so "67" at 66 pt is 0.62 units tall — not the ~0.4 a quick estimate assumes.
Measured from a rendered frame, then the positions were set from the
measurement.

### 2d. B03 — three rows reading as one crowded block

The left column's rows align to the plate's bars, so their pitch is fixed at
0.736 units. A 34 pt numeral plus a 19 pt caption at ±0.22 leaves **0.05**
between one row's caption and the next row's numeral. Fixed by sizing the type
to the pitch instead: 28/17 at ±0.18 clears 0.15 both within a row and
between rows.

### 2e. B05 — two labels running together

The labels under the plate's two halves were fitted to 3.20 units at x = ∓1.70
and closed to **0.16**, reading as one run-on line. Narrowed to 2.90, which
leaves 0.50.

### 2f. A modelling error, caught before any frame rendered

The toy satellite was first built with one shared orbital plane and a tight
inclination spread. That is a coherent **stream**, and it traced a band across
the sky — **29%** of sky cells — which would have made B04 ("you cannot tell
them apart") show a visible pattern and teach the opposite of itself.

The real Gaia-Enceladus is the other kind of object: its signature is that the
orbits are nearly **radial**, so angular momentum is low, `Lz` sits near zero,
and stars pass through the inner Galaxy from every direction. Rebuilt that
way, the toy reaches **86%** sky coverage *and* a tighter integrals-of-motion
clump. The physics fixed the plate; the plate did not fix the physics.

A second one in the same family: the sky projection computed longitude as
`arctan2(dy, dx)`, which puts the Galactic centre at l = ±180 — on the seam —
so the densest part of the Galaxy was sliced in half and piled against both
edges of the projection. That looks like structure and is purely a choice of
origin.

---

## 3. A methodological trap worth recording

The B07 experiment was nearly scored with the wrong dendrogram cut.
`criterion="maxclust"` asks single linkage for *k* groups, and single linkage
answers by chaining everything into one giant cluster plus singletons:

```
maxclust=12   position:  completeness 1.000  purity 0.149
              IoM:       completeness 1.000  purity 0.149
```

Identical in both spaces — a result that would have shown **no difference at
all** between them, which is the one thing the episode exists to demonstrate.
A distance cut asks what the method is actually for (what is connected at this
density), and the same cut in both spaces gives:

```
t=0.15        position:  completeness 0.33   purity 0.28
              IoM:       completeness 0.99   purity 0.90
```

The cut is a single constant used for both spaces, and both are standardised
to zero mean and unit variance per axis first, so neither gets an advantage
from its units.

---

## 4. Verified NOT defects

Each checked by opening a rendered frame at native resolution.

- **Composer footer chip** — `@HumanitariansAI` on B00 and B12, both aspects.
  The schema default is `@NikBearBrown` and Ep. 17 shipped it by accident.
- **B11 portrait title** — `Change What You Plot`, not truncated; the
  `- one page` tag is stripped for 9:16 only.
- **B06's ring** — lands on the knot in both aspects. Its position is derived
  from the generator's own axis mapping, not eyeballed.
- **B10's strike-throughs** — centred on the x-height, not the bbox centre.
  Both struck lines contain descenders and ascenders, so a bbox-centred rule
  would have been wrong on one and right on the other.
- **Pacing parity** — every Manim clip has an **identical frame count** in
  both cuts (B01 226, B02 295, B03 271, B04 251, B05 305, B06 288, B07 328,
  B08 249, B09 244, B10 228). No `RT_PORTRAIT` anywhere.
- **Masters carry no slates.** 14/14 filled in both cuts.
- **`sky.png` and `iom.png` come from the same run**, same seeds, same
  populations — the episode's central claim, so they are generated together
  and must never be regenerated independently.

---

## 5. What was looked at

- 16:9 Manim: B03 (×2), B04, B05, B06, B07, B08 (×2), B09, B10
- 9:16 master: B03, B06, B07, B08 (×2), B11
- All five plates, before any scene was written; `linkage.png` again after
  the normalisation fix
- GATE B's annotated PNGs for all 20 scene/aspect pairs

GATE V's own verdict on both compiled cuts: **clean**. Six defects say that a
clean gate sheet is where frame-reading starts, not where it stops.
