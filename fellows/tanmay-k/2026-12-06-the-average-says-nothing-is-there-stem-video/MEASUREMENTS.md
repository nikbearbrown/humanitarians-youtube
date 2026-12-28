# MEASUREMENTS: Week 34 topic video (run of record, 2026-12-06)

Own C program (`experiment/ising.c`): 2D Ising model, Metropolis updates, periodic square grid, J = 1, kB = 1, no field, every run started all spins up, first 10% of sweeps discarded, 400,000 sweeps measured, **5 seeds per cell**, 120 runs. m is the fraction of spins up minus the fraction down. "Flips" counts changes of the sign of m between successive sweeps (a crossing from one valley to the other, plus a few near-zero wobbles above Tc). Exact reference: Onsager Tc = 2/ln(1+sqrt 2) = 2.2692; Yang's spontaneous magnetization m = (1 - sinh^-4(2/T))^(1/8) below Tc.

## Below Tc, T = 2.0 (exact |m| = 0.911)
| grid | mean |m| (5 seeds) | range of the long-run mean of m across seeds | sign flips per 400,000 sweeps (mean, min to max) |
|---|---|---|---|
| 4x4 | 0.919 | -0.03 to 0.04 | 2126 (2059 to 2167) |
| 6x6 | 0.913 | -0.05 to 0.09 | 628 (547 to 690) |
| 8x8 | 0.911 | -0.20 to 0.04 | 230 (197 to 259) |
| 10x10 | 0.911 | -0.06 to 0.24 | 85 (39 to 106) |
| 12x12 | 0.911 | -0.24 to 0.79 | 34 (7 to 58) |
| 16x16 | 0.911 | -0.50 to 0.91 | 3 (0 to 7) |

**Reading:** at every size the grid is about 91% aligned at every moment, equal to the exact value from 8x8 up. The long-run mean of m is near zero on the small grids and drifts away from zero as the grid grows (the run cannot cross often enough to average), and by 16x16 (3 flips on average, 0 in some seeds) a run mostly sits on one side. Mean flips fall by a factor of 3.4, 2.7, 2.7 and 2.5 for each step of two rows from 4x4 to 12x12, and by 11 from 12x12 to 16x16 (four rows, about 3.4 per two rows): **roughly threefold per two rows added**. Spread across seeds is wide at 10x10 and above (the counts are small), so the film states the trend, not a rate.

## Deeper below, T = 1.5 (exact 0.9865)
4x4: 60 flips (47 to 79); 6x6: 3 (0 to 6); 8x8 and above: 0 in all five seeds; mean |m| 0.986 to 0.987 everywhere.

## Above Tc, T = 2.6 (exact 0)
Mean of m -0.01 to 0.01 at every size, and **mean |m| is not the order**: it shrinks as the grid grows (0.73, 0.62, 0.53, 0.46, 0.40, 0.30 for 4 to 16), because a disordered grid has a random leftover of order 1/L. Flip counts are noise (16,514 to 21,263 across the five-seed means), not crossings between valleys.

## Near Tc, T = 2.269
mean |m| falls slowly with size (0.84 to 0.71 from 4 to 16); no clean separation of valleys at these sizes. The film does not draw conclusions at Tc.

## What this supports and does not
- Supports: below Tc the grid is ordered at every moment while the long-run average of m can be near zero on a small grid; the flip count falls with size; |m| matches Yang's exact value below Tc; above Tc |m| shrinks with size and the average is honest.
- Does not support: any exact scaling law for the flip rate (four to six sizes, counts small at the top), anything at Tc, anything about water or a real magnet.
- Limits: one update rule (Metropolis), one grid shape, one run length; a different update rule changes the flip counts but not |m|.

## Verification of these numbers (2026-12-06)
- **The program against exact enumeration.** For the 4x4 grid all 65,536 states were enumerated (independent Python, `experiment/exact_4x4.py`) and the Boltzmann averages compared with the run means over 2,000,000 measured sweeps (5 seeds): mean |m| T 1.5: 0.9862 exact, 0.9861 run; T 2.0: 0.9189, 0.9193; T 2.269: 0.8439, 0.8442; T 2.6: 0.7294, 0.7296. Mean m-squared agrees to 0.0005 in each case. The sampler is correct on this grid to within the sampling error.
- **Formulas recomputed:** Tc = 2/ln(1+sqrt 2) = 2.26919; Yang |m| = 0.9865 at T 1.5 and 0.9113 at T 2.0.
- **Every table figure recomputed from `experiment/results.txt`** (all cells have 400,000 measured sweeps, 5 seeds). Two statements in the first draft were corrected: the flip ratio was written "about threefold per two rows" without the per-step values, and the range of above-Tc flip counts was rounded to 16,500 to 21,000 (the means span 16,514 to 21,263).
- **Not independently checked:** the larger grids (6x6 and up) have no exact enumeration; their |m| agree with Yang's formula, which is an infinite-system result, so agreement from 8x8 up is a measurement, not a proof.
