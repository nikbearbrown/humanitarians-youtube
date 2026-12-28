# FACTCHECK — Why Accuracy Isn't Enough

Reel: `accuracy-not-enough` · 9 beats · 112.9 s · narrator Liam (in for Kumar Karthik)

## Sources
1. **Fawcett, T. (2006).** An introduction to ROC analysis. *Pattern Recognition Letters* 27(8), 861–874. (Confusion matrix; true-positive rate = sensitivity, false-positive rate = 1 − specificity; ROC curve built by sweeping the threshold; AUC = probability a random positive scores above a random negative; the (0,0) point = never issuing a positive classification.)
2. **Saito, T. & Rehmsmeier, M. (2015).** The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLoS ONE* 10(3), e0118432. https://pmc.ncbi.nlm.nih.gov/articles/PMC4349800 (with rare positives, precision exposes false-alarm burden that ROC can understate).

## Claim-by-claim

| Beat | Claim | Status | Basis |
|---|---|---|---|
| B00 | 95% accuracy with 5% prevalence may mean nothing | ✓ | Shown exactly in B02. |
| B02 | Calling all 100 samples clean (5 contaminated) is 95% accurate and catches 0 of 5 | ✓ arithmetic | 95/100 correct; 0/5 positives detected. |
| B03 | Detector on 1,000 synthetic samples (50 contaminated): 41 caught, 9 missed, 154 false alarms, 796 cleared | ✓ shown by computation | Scores: clean ~ N(0,1) ×950, contaminated ~ N(2,1) ×50, numpy seed 11; threshold 1.0. |
| B03 | Sensitivity 82%, specificity 84% | ✓ | 41/50 = 0.82; 796/950 = 0.838. Definitions per Fawcett 2006. |
| B03 | Its accuracy is lower than doing nothing, yet it's far more useful | ✓ | Accuracy (41+796)/1000 = 83.7% vs 95% for always-clean (950/1000 on this set). It catches 41 of 50 vs 0. |
| B04 | Raise the threshold: accuracy 96%, sensitivity 30% | ✓ shown by computation | Threshold 2.5: TP 15, FP 5 → accuracy (15+945)/1000 = 96.0%, sensitivity 15/50 = 30%. |
| B04 | Lower it: more caught, more false alarms | ✓ shown by computation | Threshold 0.5: TP 45 (90%), FP 297, accuracy 69.8%. |
| B05 | ROC = share caught vs share of clean falsely flagged, across thresholds | ✓ | Fawcett 2006. Curve drawn from every distinct threshold on these scores. |
| B05 | Do-nothing detector sits at the corner, catching nothing | ✓ | Always-negative = (FPR 0, TPR 0) (Fawcett 2006). |
| B05 | AUC = 0.91 | ✓ shown by computation | Trapezoid AUC 0.907, identical to the pairwise-ranking estimate (computed in prototyping). |
| B05 | At 82% sensitivity, about one alarm in five is real | ✓ | Precision = 41/(41+154) = 21.0%. Saito & Rehmsmeier 2015 on precision under imbalance. |
| B06 | Check class balance; report sensitivity, specificity, confusion matrix, threshold, precision | ✓ (recommendation) | Fawcett 2006; Saito & Rehmsmeier 2015. |

## Visual honesty
- The detector and its scores are **synthetic** ("A working detector on synthetic data" on screen). The B04 densities are kernel smooths of the actual 950 and 50 scores, each scaled to its own peak (stated on screen).
- All counts, rates, ROC points and AUC are computed in `scenes.py`. None are hand-typed.

## Not claimed
- No claim that AUC 0.91 is good or bad in general, or that any one threshold is correct. The narration says the threshold is a choice.
