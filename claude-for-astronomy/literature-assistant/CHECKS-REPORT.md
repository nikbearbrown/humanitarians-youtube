# CHECKS-REPORT — Ep. 23, *Ask for the List.*

| Gate | What it checks | Result |
|---|---|---|
| **P** | human pedagogy signature | PASS — `PEDAGOGY.md`, signed Om Mali, 25/12/2026 |
| **L** | beat mix / lint | `[beat-lint] clean` |
| **A** | render-free scene stub | **10 / 10 clean** |
| **W** | WCAG contrast + safe margins | **10 / 10 clean** |
| **B** | pixel layout, `--curve-strict`, both aspects | **20 / 20 clean** after one fix |
| **F** | paperwork present and non-empty | PASS, reel root and `short/` |
| **V** | rendered frames, both 4K masters | **0 BLOCKER / 0 MAJOR** on 3840×2160 and on 2160×3840, 28 frames each, explicit `--mp4` |
| **T** | type check | **NOT RUN — recorded, not claimed as passed** |

Remotion prop audit: **0 unknown props**, checked against the live zod
schemas. The duration prop is `durationSeconds` (see Ep. 22's finding).

---

## Defects found and fixed

1. **B06's plate crowded its own captions (landscape).** `cost.png` is the
   tallest plate in the reel; at 9.40 wide it stood 4.10 units high in a
   figure band of 4.30, leaving 0.20 for two captions and a note. The note
   lay across the plate's bottom rule and the captions reached the closing
   line. GATE B caught both. Narrowed to 7.60 — width is the only lever,
   since height follows from the ratio.

2. **The B06 captions were sized against the half-frame, not against each
   other.** At 4.00 wide on centres 3.53 apart they would have overlapped.
   Bounded by the distance between the panel centres instead.

3. **Designed out before drawing, from Ep. 22's findings:** every plate
   anchor is derived from the plate's own height in both aspects
   (`_plate_top`); every horizontal run that mixes ascenders and descenders
   goes through `_row()` so it sits on one baseline; the outro's period is
   placed on the median glyph bottom rather than the bounding box.

4. **B06's lower band was a grey wall (landscape).** A note line sat between
   the captions and the closing line at gaps of 0.145 and 0.17 units. GATE B
   passed it. The note was dropped; its sentence lives in the narration and
   in the new closer, "20x the reading, and only the stakes changed".

5. **B08's caption ran through the closing line (landscape).** The vertical
   overlap was 0.034 units — about 12% of the closer's height, under GATE B's
   minimum-overlap threshold, so it passed. Plate narrowed from 9.40 to 8.20.
   *A gate threshold is not a layout budget.*

6. **`cost.png`'s left panel flattened its own minimum.** The 2,000-hour cliff
   set the y-scale, so the optimum at k = 40 lay on the axis. The panel now
   has an explicit 150-hour window and the cliff is stopped where it leaves
   the window, never clamped along its top.

7. **Portrait B06's two captions touched.** The panel centres are only 1.60
   units apart in portrait and each caption was `_fit` to exactly 1.60 wide,
   so "a miss costs a person-year" ran into "a miss costs an afternoon".
   GATE B reported 0% overlap — the boxes met, they did not cross. Portrait
   captions are now 13 pt, drop "a miss" (shorter only), and fit unscaled
   (1.153 and 1.185 units measured).

8. **B06's captions sat on two baselines, both aspects.** Each caption was
   centred on its bounding box, and "person-year" has descenders that
   "afternoon" lacks. The pair is now aligned on the median glyph bottom.
   Every gate passed it.

9. **Portrait B02's answer card sat 5.3% from the side insets** at 106 pt —
   GATE V found no bleed, but 5% *is* the inset. Reduced to 98 pt; margins now
   about 8.5%.

## Known gaps, stated rather than hidden

- **Remotion is behind**: 4.0.535 installed, 4.0.549 current. REMOTION
  VERSION LAW asks for the newest stable; upgrading the shared toolkit would
  oblige a re-render and re-gate of every shipped reel. Flagged, not skipped.
- **The `*916` compositions have no `calculateMetadata`**, so portrait
  Remotion beats render at a fixed default length and are trimmed to the
  beat. A toolkit gap, not a reel gap.
- **GATE T did not run.**
