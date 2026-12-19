# VISUAL-QC — Ep. 22, *Fly Higher.*

VISUAL QC LAW: every build ends by **looking at frames**, not by reading an
mp4 probe. Frames live in `_qc/frames/` (16:9) and `short/_qc/frames/` (9:16).
GATE V's own sheet is `_qc/REPORT.md` in each.

## Automated

| | 16:9 | 9:16 |
|---|---|---|
| GATE V frames sampled | 28 | 28 |
| BLOCKER | **0** | **0** |
| MAJOR | **0** | **0** |

Run with an explicit `--mp4`: with two cuts in the tree the frame check will
otherwise grade whichever file it finds first.

## What I looked at, and what it showed

| Frame | Checking | Result |
|---|---|---|
| B02 end, both cuts | the correction must be ON SCREEN before the cut | "A better model **lets you fly higher.**" — landed in both |
| B03 | the ring must land on the stone | on it, in both aspects |
| B04 | three captions mapping to three bars | the colours carry it; no leader line crosses the plate |
| B05 | the three samplings | 16 px is a stone, 8 px is a blob, 4 px is five squares |
| B06 | the equation is ONE equation | label, bar and both rows on one line; baselines aligned |
| B07 | the ring must land on the kink | on it |
| B08 | three grades arriving | centred in the card, 45.1 / 11.3 / 5.6 |
| B13, both cuts | the outro | title, period, handle, subline, footer |

## Defects only a frame could show

1. **The outro's period hung a descender below the line.** `aligned_edge=DOWN`
   aligns bounding boxes, and the box bottom of "Fly Higher" is the tail of
   the *g* — so the terracotta Dot sat low-right of the word, reading as a
   stray mark resting on the hairline. Fixed by aligning to the median glyph
   bottom, i.e. the actual baseline. **Every gate passed it.**

2. **B06's products were set on two baselines.** `VGroup.arrange(RIGHT)`
   centres each member on its own bounding box, so "stone width" and
   "focal length" — different ascenders, different descenders — sat on
   different lines with the multiplication sign floating between them. A
   `_row()` helper now puts a horizontal run on one baseline. **Every gate
   passed it.**

3. **B06's words were welded to the operator.** Set as one string, EB Garamond
   kerned "width x focal" to read *widthx focal*. Rebuilt as a spaced run.
   **Every gate passed it.**

4. **Three beats were top-clustered.** B03, B07 and B09 left roughly a third
   of the frame empty between the plate's lower edge and the closing line —
   FILL-THE-CANVAS LAW calls that a defect. The plates' canvases were too
   wide for their height; `field`, `rate` and `payoff` were regenerated
   taller (950 / 980 / 980 px) and the plate anchor is now derived from the
   plate's own height in **both** aspects instead of a per-scene literal.
   **GATE V passed all three at 0/0 before the fix.**

5. **`field.png` quietly contradicted its own caption.** The grid used a
   round `rx*2/6.4` step, which made the drawn ellipse about **13 km²** while
   the number beside it said **20**. The step is now derived from the area —
   `1 km = sqrt(pi·rx·ry / AREA_KM2)` px — and the generator prints the
   implied area so the claim is checkable from the run log: *ellipse
   8.60 × 2.96 km, area 20.00 km².* **No gate can see this class of error at
   all**; it is only findable by counting the squares.

6. **B05's captions crossed the plate's bottom rule in portrait.** Caught by
   GATE B, not by eye. They had been hung from the *panels'* lower edge
   (0.315 of the plate height) rather than the *frame* (0.5).

Six defects. **Four of them no gate could see.**
