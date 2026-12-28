# FRICTIONAL — Week11 · §3.2 ablations: it's not the pooling

Append-only. Add new dated entries at the bottom. Never rewrite an earlier one.

---

## Week ending 2026-11-27 · *written later, on 2026-12-08*

**Working on**
- The §3.2 ablations: testing whether average pooling or the larger receptive field explains why the plain CNN beats the 1D ResNet (`report.md` L1, L23).

**Tried / expected**
- Added three model versions (L5–8):
  - a ResNet that downsamples with average pooling, in place of strided convolutions and max pooling;
  - a plain CNN with stride-3 convolutions and no average pooling;
  - a plain CNN with each average-pooling layer replaced by a learned stride-3 convolution.
- Added tests for output shapes, parameter counts and receptive fields (`tests/test_ablation_models.py`) (L9).
- Trained each version with 3 seeds, using the paper's training setup and data split (L10).
- Re-ran both original baselines first, so the comparison would be fair. They gave the same predictions as before on all 3,000 test spectra (L11).

**Where it resisted → what I did next**
- **Neither explanation held.** None of the three changes moved accuracy clearly. Every 95% CI crosses 0 (L17–21):
  - ResNet with average pooling: 79.50 ± 0.49%, −0.06 [−5.4, +5.3];
  - plain CNN, stride-3: 83.79 ± 0.57%, −0.10 [−2.3, +2.1];
  - plain CNN, learned stride-3: 84.21 ± 1.33%, +0.32 [−3.4, +4.1].
- Paired McNemar tests found no significant difference on any seed (L23).
- **The paper's noise claim failed.** The plain CNN **without** average pooling held up best at the highest noise level, 67.5% vs 61.5% for the original. So the claim that average pooling filters out noise (IV-D) doesn't hold (L24).
- Listed every sentence in the abstract, IV-A, IV-C, IV-D, V-B and the Conclusion that has to change. The list is in the full write-up (L28).

**Claude / others**
- The report doesn't record who did which part this week. Nothing here is attributed beyond what the report states.

**Understand now / still don't**
- Now: average pooling and receptive field are ruled out as the reason the plain CNN wins (L23).
- Still don't: what does explain the gap. The ResNet-with-average-pooling CI is wide ([−5.4, +5.3]), so that result is weak evidence either way (L19).

**Evidence:** [`report.md`](report.md) · full write-up [`Amos/ABLATION_3_2_REPORT.md`](https://github.com/hspgit/RAMAN-Effect/blob/acd032e3d50b9cc088aa05d21c55b2d60100f260/Amos/ABLATION_3_2_REPORT.md) · scripts, logs, results and figures [`Amos/ablation_3_2/`](https://github.com/hspgit/RAMAN-Effect/tree/acd032e3d50b9cc088aa05d21c55b2d60100f260/Amos/ablation_3_2) · model code `src/model.py`, `legacy_baseline/model.py`, tests `tests/test_ablation_models.py` (branch `amosj`)

### Git Commits

- [`acd032e`](https://github.com/hspgit/RAMAN-Effect/commit/acd032e3d50b9cc088aa05d21c55b2d60100f260) 2026-11-27 · ablation 3.2: avg-pool ResNet and stride-3 plain CNN, 3.3/3.4 feedback drafts
