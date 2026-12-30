# FACTCHECK — label-errors

| # | Claim (beat) | Verdict | Note |
|---|---|---|---|
| 1 | Models are trained and graded against human labels (B00, B01) | OK | Standard supervised-learning setup. |
| 2 | Fatigue, rushing, ambiguity cause label errors (B00, B03) | OK | Widely documented annotation-quality causes. |
| 3 | Errors found in widely used test sets; can change which model looks best (B01) | OK | Northcutt, Athalye & Mueller (2021), "Pervasive Label Errors in Test Sets Destabilize ML Benchmarks": ~3.3% average error across 10 test sets; corrected labels changed some model rankings. |
| 4 | Answer-key analogy (B02) | OK | Illustrative. |
| 5 | Confident-model / label disagreement surfaces many label errors (B03) | OK | Core idea of confident learning (Northcutt et al., 2021). Reproduced in `evidence/`: 72 flagged, 92% true errors. |
| 6 | A human reviews flagged examples (B03, BVDT) | OK | Recommended practice; flagged items include genuinely ambiguous ones. |
| 7 | "A few percent of test labels may be wrong" while tuning for +1% (B04) | OK, soft | Consistent with #3's ~3.3% average; varies by dataset. |
| 8 | Measure inter-labeller agreement (BVDT) | OK | Standard (e.g. Cohen's kappa). |

## B03 evidence (constructed, not empirical)

`evidence/label_errors.py` (numpy 2.4.6, `default_rng(0)`; stdout in `evidence/label_errors.out.txt`):
2,000 synthetic 2-D items, 5% of labels flipped (97 planted). A two-class Gaussian classifier trained on the
noisy labels flags items with confidence > 0.95 that disagree with their label: 72 flagged, 0.92 (66) were
planted errors. The code on screen is the code that ran. scikit-learn was unavailable (broken numpy ABI in the
Anaconda env), so the model is numpy-only; the method matches the original pseudocode's
`p.max() > 0.95 and p.argmax() != label` rule.

## Copy changes from the supplied sheet

1. **BOUT**: `ClaudeTitleOutro` → `HaiTitleOutro` (props `title`, `slug`), to keep `@HumanitariansAI`.
2. **B03**: pseudocode (`model`, `data`, `suspects` undefined) → the same method actually executed, with measured
   output (EXECUTABLE-EVIDENCE.md); `largeText: true` (GATE T §8.1). Narration unchanged.
3. **BVDT**: `artifactLines` lengthened to full sentences (same four claims; lines 2 and 4 extended with the BVDT
   narration's own points — small gaps between models, clear labelling rules) after the 4K render measured
   just under the 55% floor. Narration unchanged.
