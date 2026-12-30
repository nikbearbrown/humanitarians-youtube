# VISUAL-QC — Ep. 23, *Ask for the List.*

VISUAL QC LAW: every build ends by **looking at frames**, not by reading an
mp4 probe. Frames live in `_qc/frames/` (16:9) and `short/_qc/frames/` (9:16).
GATE V's own sheet is `_qc/REPORT.md` in each.

## Automated

| | 16:9 | 9:16 |
|---|---|---|
| GATE V frames sampled | 28 | 28 |
| BLOCKER | **0** | **0** |
| MAJOR | **0** | **0** |

Run with an explicit `--mp4` on the final, renamed master in each folder.

## What I looked at, and what it showed

| Frame | Checking | Result |
|---|---|---|
| B02 end, both cuts | the correction must be ON SCREEN before the cut | "to summarise them" struck and replaced with "for the ranked list" — landed in both; portrait margins ~8.5% after the resize |
| B03 | the literature doubles; the "read" line sits on the axis | linear axis, so 3,000 papers is a sliver against 1.29 million — the point |
| B04 | recall rising with k | the curve climbs and saturates; 96% by 20 results at g = 0.15 |
| B05 | the cost equation | exponent set as a real superscript — (1 − g)ᵏ, not "(1-g)k" |
| B06, both cuts | two minima, two captions | k = 40 and k = 2 marked; captions separated and on one baseline |
| B07 | the two questions arriving | rows land inside the card, both aspects |
| B08, both cuts | 1,700 h against 23 h | caption clear of the closer after the plate narrowed |
| B09 | the weak retriever, and the unindexed paper | k = 217 marked (133 h, 5.8×); the g = 0 curve only rises, so its best k is zero |
| B13, both cuts | the outro | title, terracotta period on the baseline, handle, subline, footer |

## Defects only a frame could show

1. **B06's captions sat on two baselines** — centred on bounding boxes, with
   descenders in one string and none in the other. Every gate passed it.
2. **Portrait B06's captions touched edge to edge** — GATE B's overlap was
   exactly 0%, so it passed.
3. **B08's caption ran through the closing line** — 12% overlap, under GATE
   B's minimum, so it passed.
4. **B06's lower band read as one grey wall** of three centred lines.
5. **`cost.png` hid its own minimum** on the axis under the 2,000-hour cliff.

## Accepted, not fixed

- Portrait B06 keeps a void of roughly a fifth of the frame between the
  captions and the closing line. A 2.29:1 plate is 1.50 units tall in a
  4.64-unit portrait band; the plate was lowered to balance the space above
  and below rather than enlarged past the side insets.
