# Week 11 update: §3.2 ablations

## Done

- Added three new model versions to the code:
  - a 1D ResNet that uses average pooling to shrink the signal, in place of strided convolutions and max pooling;
  - a plain CNN whose existing convolutions are made stride-3, with the average-pooling layers removed;
  - a plain CNN where each average-pooling layer is replaced by a learned stride-3 convolution.
- Added tests for output shapes, parameter counts and receptive fields (`tests/test_ablation_models.py`).
- Trained each version with 3 seeds, using the same training setup and data split as the paper.
- Re-ran both original baselines. They gave the same predictions as before on all 3,000 test spectra, so the comparison is fair.

## Results

Test accuracy, mean ± s.d. over 3 seeds:

| model | accuracy | change vs original (95% CI) |
|---|---|---|
| ResNet with average pooling | 79.50 ± 0.49% | −0.06 [−5.4, +5.3] |
| Plain CNN, stride-3 convolutions | 83.79 ± 0.57% | −0.10 [−2.3, +2.1] |
| Plain CNN, learned stride-3 convolutions | 84.21 ± 1.33% | +0.32 [−3.4, +4.1] |

- **Conclusion:** neither average pooling nor the larger receptive field explains why the plain CNN beats the ResNet. Paired McNemar tests found no significant difference on any seed.
- **Noise test:** the plain CNN with stride-3 convolutions (no average pooling) held up best at the highest noise level, 67.5% vs 61.5% for the original. So the paper's claim that average pooling filters out noise (IV-D) doesn't hold.

## Where it is

- Full write-up: [ABLATION_3_2_REPORT.md](ABLATION_3_2_REPORT.md). It includes the figures and a list of every sentence in the abstract, IV-A, IV-C, IV-D, V-B and the Conclusion that has to change.
- Scripts, logs, results and figures: [ablation_3_2/](ablation_3_2/)
