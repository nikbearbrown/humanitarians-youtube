# Bio-art full-library duplicate audit

**Date:** 2026-12-04 · **Author:** Rithwik B.

A detector for near-identical figures, run on all 234 figures in `Medhavy/bio-art`.
It was checked against the September hand audit, and every cluster was checked by eye.

- **184 of 234 figures (79%) repeat a drawing**, in 33 clusters.
- Molecule figures: **44 of 49**, using only 16 distinct drawings. The hand audit found 31.
- Batches 001–003 have no repeats. Batches 004–009 have 184 of 219.
- Agreement with the hand labels: F1 0.47. On inspection, the hand labels were the
  inconsistent side.

| File | What it is |
|---|---|
| [REPORT.md](REPORT.md) | method, results by category and batch, calibration, limits |
| [dupdetect.py](dupdetect.py) | the detector (numpy + Pillow) |
| [out/summary.json](out/summary.json) | totals, calibration table, per-category rates |
| [out/clusters.csv](out/clusters.csv) | every figure, its cluster, cluster size, hand template |
| [out/disagreements.json](out/disagreements.json) | the 42 + 168 pairs where detector and hand labels differ |
| `out/*.png` | contact sheets used for the by-eye check |
| [FRICTIONAL.md](FRICTIONAL.md) | process log |

Rerun it from the repo root, with `Medhavy/bio-art` cloned beside this folder:

```bash
python dupdetect.py ../bio-art out
```
