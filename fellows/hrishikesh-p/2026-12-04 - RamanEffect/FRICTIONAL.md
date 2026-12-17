# Week 14 Summary: Paper Revision, 7-Model Ablation & 3-Seed Figures

## Videos and Commit

- 16:9 video: https://drive.google.com/file/d/1Nd-8rb7IhmYJkrtEr3wJuSNv7L2zt_Et/view?usp=sharing
- 9:16 video: https://drive.google.com/file/d/1NBOawB-CbG3yA2a0DSL_91HxqpPHsq5J/view?usp=sharing
- Commit: `70ce024069e2a6f9d067325b82f4b5214b7aca27`

In this technical teardown, we summarize commit `70ce024` (`data/week14/15_PAPER_REVISION_SUMMARY.md`) — our major IEEE manuscript revision integrating the **7-model (21-run) architectural ablation**, upgrading the MRSA ROC and noise-robustness figures to **3-seed evaluations**, and addressing every item in `paper/feedback/01.md` (`13 files changed, +638 / -315 lines`).

---

## Key Manuscript, Figure & Experimental Updates

- **Literature Positioning & Framing (§3.1)**:
  - Reframed the primary contribution away from *"compact plain CNNs beat large ResNets"* (since RamanNet at `84.7%–85.5%`, 1D U-Net at `86.3%`, and CNN–Transformer hybrids at `~85%` already surpassed ResNet-25's `82.2%`) toward the controlled structural question: *do residual shortcut connections or downsampling operators help or hurt 1D spectral classification when depth, width, and training protocol are held fixed?*
  - Added 4 new BibTeX entries (`zhou2022ramannet`, `ibtehaz2022ramannet`, `aydin2022highly`, `patel2026rapid`).

- **7-Model (21-Run) Single-Factor Architectural Ablation (§3.2)**:
  - `legacy_cnn_allconv` (11L, `60,294` params): **`84.21 ± 1.33%`** ($\Delta = +0.32$, $p = 0.34$)
  - `legacy_cnn` (6L, `40,446` params): **`83.89 ± 0.33%`** (baseline)
  - `legacy_cnn_strided` (6L, `40,446` params): **`83.79 ± 0.57%`** ($\Delta = -0.10$, $p = 0.79$)
  - `legacy_cnn_shortcuts` (6L, `51,830` params): **`82.60 ± 0.44%`** ($\Delta = -1.29 \pm 0.20$ pp, $\chi^2 = 16.25$, $p = 5.6 \times 10^{-5}$)
  - `resnet` (17L, `262,510` params): **`79.56 ± 1.78%`** (baseline)
  - `resnet_avgpool` (17L, `262,510` params): **`79.50 ± 0.49%`** ($\Delta = -0.06$, $p = 0.91$)
  - `resnet_no_shortcuts` (17L, `251,310` params): **`77.93 ± 0.82%`** ($\Delta = -1.62 \pm 2.39$ pp, $\chi^2 = 16.85$, $p = 4.1 \times 10^{-5}$)
  - **Backbone dominance**: Every 6–11-layer plain variant (`82.60%–84.21%`) outperforms every 17-layer ResNet variant (`77.93%–79.56%`): **`+5.96 ± 1.13` pp** without shortcuts ($p = 4.3 \times 10^{-47}$) and **`+3.04 ± 1.52` pp** with shortcuts ($p = 1.5 \times 10^{-13}$).

- **Underfitting vs. Noise Memorization (§3.3)**:
  - Deterministic inference on un-augmented training spectra (removing the dropout difference of `p=0.4` vs. `p=0.3`):
    - **Plain 1D CNN**: training loss **`0.144 ± 0.016`**, clean training accuracy **`95.1 ± 0.7%`**
    - **1D ResNet**: training loss **`0.273 ± 0.044`** (nearly 2× higher), clean training accuracy **`90.5 ± 1.7%`**
  - Confirms **optimization underfitting** under the shared 100-epoch schedule, driven by full-resolution `1,000`-point first-layer extraction vs. 4-fold immediate stem decimation (`1,000 → 250`) and faster convergence of the shallower 6-layer post-ReLU BN stack.

- **Multi-Seed Figure Refactor (`paper/scripts/generate_missing_figures.py`)**:
  - Retired single-checkpoint `.pth` loading in favor of canonical 3-seed `test_logits.npy` / `test_y_true.npy` aggregation with embedded TrueType vector fonts (`pdf.fonttype: 42`).
  - **Conditional MRSA ROC (`fig_roc_mrsa.pdf`)**: **`0.969 ± 0.005`** AUC & `89.6 ± 1.1%` acc (Plain CNN) vs. **`0.933 ± 0.024`** AUC & `84.1 ± 4.2%` acc (1D ResNet); unconditional 30-way read-out `84.2 ± 1.6%` vs. `79.3 ± 3.7%`.
  - **3-Seed Noise Robustness (`fig_acc_vs_snr.pdf`, SNR `4.1 → 1.1`, $\sigma = 0.0 \dots 0.10$)**: `legacy_cnn_strided` reaches **`67.47 ± 1.55%`** at $\sigma = 0.10$ — ahead of `legacy_cnn` (`61.47 ± 2.02%`), `resnet_avgpool` (`55.79 ± 2.34%`), and `resnet` (`54.41 ± 2.11%`), directly refuting the earlier claim that fixed average pooling explains noise resilience.

- **Reviewer Rigor & Back Matter (§3.5–§3.7)**:
  - Removed unused `Clinical 2018`/`2019` rows from Table I; reconciled Ho *et al.*'s 10-spectrum majority vote (`99.0%` bootstrapped isolate test vs. `99.7%` 25-patient clinical cohort).
  - Scoped pre-processing ablation strictly to **second-pass** chemometrics on already baseline-corrected spectra.
  - Added pooled 3-seed McNemar ($\chi^2 = 115.61, b=842, c=452, p = 5.8 \times 10^{-27}$), qualified `~162 KB` FP32 MCU deployment as a projection, expanded Limitations, added Generative AI declaration, and updated `README.md` to the 7-model table.
