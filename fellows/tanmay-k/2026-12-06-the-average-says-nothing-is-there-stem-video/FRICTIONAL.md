# Frictional Log: the-average-says-nothing-is-there (Week 34 topic video, long and Short)

**Record provenance:** drafted 2026-12-07 with Claude from this folder's records and the session's own measurements, after the work was done rather than while it happened. **Reviewed by Tanmay.** Every entry points at the record it comes from.

## 2026-12-06: a topic that was not in the repository
- **Work and expectation:** pick a topic at random from the library.
- **Where it resisted:** my first pick was a topic I invented (it was not a folder in `humanitarians-youtube`), and the second draw was already a finished library film. Tanmay corrected the first and clarified the second (a built library film is a starting point; "unique" means no fellow, including us, has covered it).
- **What was done:** redrew from the real library folders only and swept every branch with read-only requests (`TOPIC-DECISION.md`): no fellow had covered phase transitions or free energy.

## 2026-12-06: a measurement bug and an overstated ratio
- **Where it resisted:** the first version of the Ising program updated the running score twice on an accepted flip. Separately, my first summary said hops fall "threefold per two rows" without showing the steps, and rounded the range above the critical temperature.
- **What was done:** the score update was fixed and the program was checked against an exact count of all 65,536 states of the 4×4 grid (`experiment/exact_4x4.py`; `MEASUREMENTS.md`); the ratio is now stated with its steps (3.4, 2.7, 2.7, 2.5, then 11 over four rows) and as a trend, not a law.

## 2026-12-06: histograms that lied about a 4×4 grid
- **Where it resisted:** a 4×4 grid has only 17 possible scores, so a 41-bin histogram showed gaps and spikes that are not in the physics.
- **What was done:** the 4×4 pictures are drawn on the 17 real values, and the free energy is computed from those (`PROOF-REVIEW.md`).

## 2026-12-06: label collisions found by measuring, not by eye
- **Where it resisted:** labels sat on the trace line, on the average line and on bars; Tanmay found more in the rule card and the "hump" labels.
- **What was done:** a geometry audit of every still for text overlaps and card-edge margins found the rest; all fixed, with the Short's ink kept inside the safe area (`PROOF-REVIEW.md`).

## 2026-12-06 to 12-07: motion that did not move
- **Where it resisted:** the Short had five to six seconds where nothing changed (a 4×4 grid at T = 2.0 rarely flips, and one grid was fixed); the ball on the free-energy curve hopped left while the grid beside it still showed +1.00; the long film had six silences of about 1.1 s and a hard cut.
- **What was done:** the grids play real sweeps faster in the Short, the grid now matches the ball's side, the silent tails were trimmed and the joins faded (`PROOF-REVIEW.md`).

## 2026-12-07: a vowel burst and a loudness ceiling
- **Where it resisted:** Tanmay heard a "whaa" at 3:38 to 3:40 of the long film, a loud burst the synthesiser added after the last word of B08 (the speech check had "heard" it as extra words). Separately, both masters stopped at −14.8 and −14.7 LUFS because the true-peak ceiling blocked the gain.
- **What was done:** the burst was silenced and the gap shortened (all other beats were scanned for the same); a gentle compressor now precedes the two-pass normalisation, giving −14.1 and −14.0 LUFS (`PROOF-REVIEW.md`).

## 2026-12-07: text merging into graphs in the Short
- **Where it resisted:** "hump" labels were clipped by the +1 bar, "expected: one hump" sat on bars, "valley" sat on the curve, "all down" and "all up" were cut by the barrier line, and the amber average line ran into the "0" tick label.
- **What was done:** each was moved clear and the two shared panels were re-rendered in the long film too (`PROOF-REVIEW.md`).
