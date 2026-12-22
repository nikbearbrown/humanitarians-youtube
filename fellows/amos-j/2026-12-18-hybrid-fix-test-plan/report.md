# Hybrid model (FusionNet): unresearched features in detail, Report 2 of 2

**Compiled:** 2026-12-20 · **Branch:** `amosj` (uncommitted) · **Owner:** Amos Jaimes
**Continues:** [HYBRID_FEATURES_REPORT_1.md](HYBRID_FEATURES_REPORT_1.md). Read its §1, §5 and §6 first. This report uses the same feature numbers, F1–F14.
**Artefacts:** [`Amos/hybrid_features/`](hybrid_features/)

| file | contents |
|---|---|
| `pilot_finetune.py` | fine-tune-only pilot, reusing the canonical checkpoints |
| `pilot_results.json` | every pilot arm, with per-spectrum predictions |
| `probs/` | test-set probabilities of the `fusion_fix` arms |
| `ensemble_check.py` | plain CNN + hybrid ensemble, paired by seed |
| `logs/fusion_fix_s{1,2,3}.log` | the end-to-end `fusion_fix` runs |

Report 1 found that the hybrid's deficit is mostly **under-adaptation in phase 2**: one LR change gave +11.4 pp. Report 1 also listed thirteen further features never tried on it.

This report takes each feature in turn:

- why it should work, as a mechanism tied to a measured symptom;
- exactly what to change in the code;
- how to test it so the result stands up.

It ends with the results of the combined `fusion_fix` arm, the ensemble check and a run plan.

---

## 1. Where Report 1 left off

| quantity | plain CNN | hybrid (canonical) | hybrid, F1 (fine-tune LR 1e-3) |
|---|---|---|---|
| test accuracy (%) | 83.78 ± 0.42 | 66.42 ± 2.07 | **77.82 ± 0.55** |
| macro-F1 (%) | 83.28 | 65.06 | 77.19 |
| test loss | 0.555 | 1.023 | 0.754 |
| clean fine-tune-set accuracy (%) | 96.3 | 74.3 | 92.8 |

All values are pilot numbers (same checkpoints, phase 2 re-run). F1 closes 66 % of the gap to the plain CNN (11.4 of 17.4 pp). The remaining **6.0 pp** is what F2–F14 have to win.

---

## 2. New results in this report

### 2.1 `fusion_fix`: F2 + F3 + F4 trained end-to-end

`--model-type fusion_fix` is FusionNet with three changes:

- token init std 0.02 (F2);
- pre-LayerNorm layers (F3);
- mean-pool read-out (F4).

The parameter count is the same (75,694). It was trained on the canonical protocol with 3 seeds: 100 + 20 epochs, canonical fine-tune LR 1e-4. Phase 2 was then re-run with the pilot arms from each new checkpoint.

FUSION_FIX_TABLE

FUSION_FIX_READING

### 2.2 Ensemble with the plain CNN (F11)

Equal-weight probability mean of the canonical plain CNN and the best hybrid arm, paired by seed. No weights were tuned.

ENSEMBLE_TABLE

ENSEMBLE_READING

---

## 3. Feature-by-feature detail

Each entry covers: **symptom** (from Report 1 §5) → **mechanism** → **change** → **test** → **what would falsify it**. "Single-factor" means the arm differs from its parent in this feature only.

### F1. A fine-tune LR of its own (measured: +11.4 pp)

- **Symptom.**
  - At the end of phase 2 the hybrid fits only 74 % of its own fine-tune set (clean, eval mode).
  - Its fine-tune epoch-1 accuracy is 43–45 %, against 66–70 % for the plain CNN.
- **Mechanism.**
  - Phase 2 uses `lr × 0.1 = 1e-4`, a value inherited from the plain CNN. That CNN needs only a small nudge: its reference features transfer well, and at 1e-4 it already fits 96 % of the fine-tune set.
  - The hybrid starts further from the 2 s domain. Most of its weights sit in attention and FFN matrices behind LayerNorm, where an Adam step of 1e-4 moves the function little.
  - With only 20 epochs × 47 batches = 940 steps, it runs out of budget before it adapts.
  - The pilot shows the expected dose-response:

    | fine-tune LR | clean fine-tune fit | test accuracy |
    |---|---|---|
    | 1e-4 | 74 % | 66 % |
    | 3e-4 | 84 % | 74 % |
    | 1e-3 | 93 % | 78 % |

- **Change.** None: `--finetune-lr-mult 1.0` already exists. For the paper, state that phase-2 LR is chosen **per architecture on the fine-tune validation split**, not fixed.
- **Test.**
  - Five seeds.
  - Choose the LR from {1e-4, 3e-4, 1e-3, 3e-3} on `--finetune-val-split 0.1`, scoring validation loss (30 spectra per class).
  - Report test once for the chosen LR.
  - Run the plain CNN through the same selection. Fairness requires it, and the pilot predicts it will keep 1e-4.
- **Falsified if** the validation-selected LR is 1e-4, or the paired 5-seed Δ CI includes 0.
- **Caveat.** At 1e-3 the plain CNN memorises (clean fit 100 %) and loses 2.7 pp. The pilot gives no sign that the hybrid does the same at 1e-3. Its clean fit at 60 epochs is 94 % and test accuracy flat (76.9 vs 77.8), but 3e-3 is untested.

### F2. Small token init (std 0.02)

- **Symptom.**
  - The CLS token and the positional embedding are `torch.randn`, std 1.0.
  - The CNN tokens they are added to measure mean 0.22, s.d. 0.30. At step 0 the position term is ~3× the content.
  - By the end of pre-training, coupled L2 (Adam `weight_decay=0.01`) has shrunk the positional embedding to std 0.074 and the CLS token to 0.17.
- **Mechanism.**
  - The first epochs are spent learning to ignore a large random offset.
  - The decay that removes it keeps acting after it has done that, so position information is under constant pressure. ViT/BERT practice, `trunc_normal(0.02)`, avoids both.
- **Change.** `FusionNet(token_init_std=0.02)`, already added (see §5).
- **Test.** A single-factor arm `fusion` + F2, 3 seeds, canonical protocol, then F1 on top.
- **Falsified if** pre-training validation loss and test accuracy are unchanged, as the `fusion_fix` seed-1 result partly suggests (§2.1).

### F3. Pre-LayerNorm encoder

- **Symptom.** Early stops at epochs 27 / 46 / 100. Best validation loss spans 0.40–0.53 across seeds (s.d. ≈ 0.07, twice the plain CNN's).
- **Mechanism.**
  - In a post-LN Transformer the residual stream is normalised *after* each sublayer, so gradient size at the early layers depends on depth and LR.
  - Without warm-up, Adam at 1e-3 makes large early updates that post-LN handles badly (Xiong et al. 2020, "On Layer Normalization in the Transformer Architecture").
  - Pre-LN keeps an identity path through the stack and is stable without warm-up.
- **Change.** `norm_first=True` (added). The existing head LayerNorm doubles as the final norm a pre-LN stack needs. `enable_nested_tensor` is turned off because PyTorch does not support it with `norm_first`.
- **Test.** A single-factor arm.
  - Primary outcome: **seed s.d.** of best pre-training validation loss and of test accuracy.
  - Secondary: the mean.
- **Falsified if** the early-stop epochs and the validation-loss spread do not change.

### F4. Mean-pool read-out

- **Symptom.** All five CNNs read out by global average pooling, and the best four models are CNNs. The hybrid reads a single CLS token that must gather 50 tokens through 2 attention layers.
- **Mechanism.**
  - Mean pooling gives every token a direct gradient path to the loss, and it is translation-invariant up to edge effects. That matters under the ±5-point shift augmentation and the axis drift between acquisitions.
  - In small ViTs, GAP often equals or beats CLS (Beyer et al. 2022, "Better plain ViT baselines").
- **Change.** `pool='mean'` (added): the CLS token is still computed but ignored.
- **Test.** A single-factor arm. Also a variant concatenating CLS and mean (64 → 128 head input, +1,920 parameters).
- **Falsified if** CLS ≥ mean on 5 seeds.

### F5. AdamW, decay on weights only, warm-up, gradient clipping

- **Symptom.** Same as F2 and F3. Also, `optim.Adam(weight_decay=0.01)` is coupled L2. It decays LayerNorm gains, biases, the CLS token and the positional embedding at the same rate as conv kernels.
- **Mechanism.**
  - Decoupled decay (Loshchilov & Hutter 2019) with no decay on norms, biases and token parameters is the standard Transformer recipe.
  - A 1–5-epoch linear warm-up removes the early-update spike that F3 addresses from the other side.
  - The foundation model used AdamW, warm-up and clip 1.0. Its from-scratch 5 M hybrid reached 80.9 % on T1.
- **Change** (main.py, both phases):

  ```python
  decay   = [p for n, p in model.named_parameters() if p.ndim >= 2 and 'embedding' not in n and 'token' not in n]
  nodecay = [p for n, p in model.named_parameters() if not (p.ndim >= 2 and 'embedding' not in n and 'token' not in n)]
  opt = optim.AdamW([{'params': decay, 'weight_decay': args.weight_decay},
                     {'params': nodecay, 'weight_decay': 0.0}], lr=args.lr)
  warm = optim.lr_scheduler.LinearLR(opt, start_factor=0.1, total_iters=args.warmup_epochs)
  sched = optim.lr_scheduler.SequentialLR(opt, [warm, CosineAnnealingLR(opt, args.epochs - args.warmup_epochs)],
                                          milestones=[args.warmup_epochs])
  # in train_epoch, before optimizer.step():  torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
  ```

  Put it behind `--optimizer {adam,adamw}` and `--warmup-epochs 0` defaults so every existing run reproduces.
  - Note: AdamW's decay is per step and not scaled by the LR schedule in the same way as L2. Sweep `weight_decay` ∈ {0.01, 0.05} on validation.
- **Test.** A single-factor arm on top of the best of F1–F4. Since the plain CNN uses the same optimiser, it should run through it too. The plain CNN result decides whether the paper's optimiser stays shared.
- **Falsified if** validation loss and test accuracy do not move.

### F6. Gentler tokeniser (100 tokens of 12 cm⁻¹)

- **Symptom.**
  - `MaxPool(5, 5)` right after the first conv keeps 1 value in 5. Each token then covers a 24 cm⁻¹ step.
  - Raman bands in bacterial spectra are ~10–20 cm⁻¹ wide (FWHM). Shoulder bands such as amide I / C=C near 1600–1660 cm⁻¹, and the 1003 cm⁻¹ phenylalanine band next to its neighbours, can fall into one token.
- **Mechanism.**
  - Finer tokens keep band positions to half the current step, and let attention compare individual bands.
  - The §3.2 ablation does **not** rule this out. That ablation swapped pooling for strided convolutions in the plain CNN, where every point still enters a k3 conv before any decimation. Here the decimation is a 5× max-pool with no learned filter in between.
- **Change.** Replace `MaxPool1d(5, 5)` with `Conv1d(16, 16, k5, s5)` (learned, still 50 tokens: isolates "learned vs max"). Or replace the final `MaxPool1d(2)` with identity (100 tokens: isolates resolution). With 100 tokens, `pos_embedding` must be `(1, 101, 64)`. Attention costs 4× per layer, still under 1 ms per batch at this size.
- **Test.** Two single-factor arms, 3 seeds each.
- **Falsified if** neither arm moves accuracy, which would match the §3.2 finding that downsampling choices are interchangeable on this data.

### F7. Plain-CNN trunk as the tokeniser

- **Symptom.** The best feature extractor in the repo is the plain CNN (83.9 %). The hybrid's front-end is 2 conv layers.
- **Mechanism.**
  - Use LegacyCNN `conv1`–`pool3` as the stem. Its output (B, 32, 37) becomes 37 tokens, each with a receptive field of ~80 points, through a `Linear(32 → 64)`.
  - Optionally initialise these blocks from the trained plain CNN `reference.pth` for the same seed, and freeze them for the first 10 epochs.
  - The Transformer then adds global, long-range comparisons (e.g. 1003 vs 1650 cm⁻¹, the cross-band idea V-B of the paper left untested) on features already known to generalise.
- **Change.**

  ```python
  class CNNTokenHybrid(nn.Module):
      def __init__(self, num_classes=30, d_model=64, plain_ckpt=None):
          super().__init__()
          p = LegacyCNN(num_classes)
          if plain_ckpt: p.load_state_dict(torch.load(plain_ckpt, weights_only=True))
          # LegacyCNN applies ReLU functionally, in Conv -> ReLU -> BN -> pool order (deliberate, Research Reference §6.2)
          self.stem = nn.Sequential(p.conv1, nn.ReLU(), p.bn1, p.pool1,
                                    p.conv2, nn.ReLU(), p.bn2, p.pool2,
                                    p.conv3, nn.ReLU(), p.bn3, p.pool3)  # (B, 32, 37)
          self.proj = nn.Linear(32, d_model)
          ...  # same encoder / mean-pool head as fusion_fix, 37 positions
  ```

  The attribute names (`conv1–3`, `bn1–3`, `pool1–3`) are from `legacy_baseline/model.py:35-45`. With `downsample='strided'` the pools are identities, so build the trunk from the default model.
- **Test.** Three arms:
  - (a) random-init trunk;
  - (b) plain-CNN-initialised trunk;
  - (c) (b) frozen.

  Arm (b) must be compared with the plain CNN on the *same seed*, because it inherits that seed's weights.
- **Falsified if** (b) ≤ the plain CNN. Attention would then add nothing to good local features, and F11/F12 become the only route.

### F8. Wavenumber-aware positions

- **Symptom.** Learned absolute positions are decayed to std 0.074 by the end of pre-training (F2). They also know nothing about cm⁻¹.
- **Mechanism.** Two options:
  - **Sinusoidal positions computed from each token's centre wavenumber** (descending 1792 → 382 cm⁻¹; Research Reference §3.4). They add no parameters, are immune to weight decay, and extend to another instrument's axis. The foundation model uses them.
  - **A relative bias** (ALiBi or RoPE), which makes attention depend on band *separation*. Separation is what is chemically meaningful, and it is invariant to a global axis shift, the main acquisition artefact.
- **Change.**
  - Sinusoidal: build a `(51, 64)` buffer from `wavenumbers.npy` token centres with a zero row for CLS, as a `register_buffer`.
  - RoPE: rotate q/k inside a custom attention. This needs a small encoder-layer subclass, ~40 lines.
- **Test.** A single-factor arm on top of the best stack. Also score it on a shifted test set (roll ±3 / ±5 points), which measures exactly what this feature should buy.
- **Falsified if** there is no gain on either the clean or the shifted test set.

### F9. Physics augmentation in phase 2

- **Symptom.** The 1 s → 2 s acquisition shift is the dominant error. The existing shift/noise/scale transforms did not help in phase 2 (pilot: −0.8 pp at LR 1e-3; plain CNN Phase 2 runs: within noise).
- **Mechanism.**
  - Integration time changes SNR, and with it the fluorescence background left after minmax.
  - The axis can also drift slightly between sessions.
  - `foundation/data/corrupt.py` already implements these, tested by 262 unit tests: smooth baseline addition, Gaussian band broadening, axis stretch, SNR-controlled noise and cosmic spikes. They were used only for MAE pre-training.
- **Change.** In `AugmentedDataset`, optionally call `corrupt(x, mask, cfg)` with a custom `CorruptionConfig`. Start with: baseline ≤ 0.1, stretch ±0.002, broaden σ ≤ 1 point, SNR 30–100, no spikes.
  - ⚠ **Units.** `corrupt.py` assumes the foundation grid: ascending, 1.5 cm⁻¹ step (`GRID_STEP`). Our axis is descending with a 1.2 cm⁻¹ step. Pass `shift_cm` in our units, and flip the sign or the array.
  - Mask: all ones.
- **Test.** Single factor on top of F1. One arm in pre-training only, one in phase 2 only.
- **Falsified if** both arms are within ±0.5 pp. That would mean the shift is not of the simulated kinds.

### F10. Head-first fine-tuning (LP → FT) and layer-wise LR decay

- **Symptom.** At the start of phase 2 the head is badly matched to 2 s features: epoch-1 accuracy is 43 %. With full fine-tuning at a high LR (F1), the early large gradients from a wrong head flow back into the pre-trained features.
- **Mechanism.**
  - Train only the head for a few epochs, then everything. Kumar et al. 2022 ("Fine-tuning can distort pretrained features") show LP → FT keeps more of the pre-trained features under shift.
  - Layer-wise LR decay (0.75 per depth level, stem smallest) gives the same protection more gently.
  - Both were part of B1 in the foundation work, which beat from-scratch by +2.2 pp.
- **Change.** In phase 2, epochs 1–3 use `requires_grad=False` for everything but `mlp_head`, at LR 1e-3; then unfreeze. For LLRD, use parameter groups by depth: stem, encoder layer 0, encoder layer 1, head.
- **Test.** On top of F1, single factor.
- **Falsified if** F1 + F10 ≤ F1 alone. That is plausible, because F1's clean fine-tune fit (93 %) shows the features already adapt well.

### F11. Plain CNN + hybrid ensemble

- **Symptom.** The two models disagree on 32–36 % of test spectra.
  - The hybrid alone is right on 5.4 % where the plain CNN is wrong.
  - The oracle is 89.2 %.
  - After F1 the hybrid is better than the plain CNN on class 6 (0.67 vs 0.43).
- **Mechanism.** Ensembling gains in proportion to diversity times member quality. Before F1 the hybrid was too weak (66 %) for equal weighting to help. After F1 it is 6 pp behind and still diverse.
- **Change.** None. `ensemble_check.py`, or `src/tools/ensemble.py` extended to mixed architectures.
- **Result.** §2.2.
- **Deployment cost.** Two models, 116 k parameters in total. That is still under a third of the ResNet's size.

### F12. Distil the plain CNN into the hybrid

- **Symptom.** As F11. Distillation keeps a single model at inference.
- **Mechanism.**
  - Train the hybrid in phase 2 on `(1 − α)·CE(y) + α·T²·KL(softmax(z_t/T) ‖ softmax(z_s/T))`, with the plain CNN's logits as the teacher.
  - The teacher's soft labels carry its domain-shift-robust class similarity. That is the "dark knowledge" that 100 spectra per class cannot provide.
- **Change.** `train_epoch` takes an optional `teacher`, plus `T=4`, `α=0.5`. Compute the teacher logits under `no_grad`.
- **Test.** On top of the best hybrid stack. α ∈ {0.3, 0.7}, chosen on fine-tune validation.
- **Falsified if** there is no gain over the same stack without distillation.
- **Note.** A distilled hybrid that **beats** its teacher would be the strongest single-model result available. Born-again networks show this happens when the student is diverse.

### F13. Auxiliary treatment-group head (multi-task)

- **Symptom.** Errors cluster within treatment groups (Research Reference §10; paper IV-B). Treatment accuracy is only *derived* from the 30-way argmax.
- **Mechanism.**
  - A second head predicts the 8 empiric-treatment groups. Its loss gets weight β; the map is `TREAT` in `Amos/ablation_3_2/analyse.py`, from Ho et al.'s `ATCC_GROUPINGS`.
  - This shapes the token features along the clinically relevant split.
  - It also opens the **2018 clinical set** (10,000 spectra, labelled by treatment group {0, 2, 3, 5, 6}) as extra phase-2 supervision for this head only. That is 3.3× the fine-tune set, never used by any 30-isolate model.
- **Change.** `self.treat_head = nn.Linear(64, 8)` and `forward` returns both outputs. Loss is `CE30 + β·CE8`, with β ∈ {0.3, 1.0}. Clinical batches contribute only to CE8.
- ⚠ **Keep 2019 clinical untouched:** it is the foundation T2 test set.
- **Test.** Two arms:
  - (a) the auxiliary head on reference + fine-tune only;
  - (b) (a) plus 2018 clinical.

  Report 30-way accuracy, treatment accuracy, and 2019 clinical 5-group accuracy as a held-out transfer test.
- **Falsified if** 30-way accuracy drops and treatment accuracy does not rise.

### F14. Label smoothing and weight averaging in phase 2

- **Symptom.** Phase 2 fits 100 spectra per class. At high LR the fit becomes sharp: the plain CNN reaches a 100 % clean fit and loses test accuracy. Seed s.d. is large (hybrid 1.9–2.1 pp canonical).
- **Mechanism.**
  - Label smoothing (ε = 0.1) caps logit growth and usually improves calibration under shift.
  - EMA of the weights, or SWA over the last 5 epochs, averages along the fine-tune trajectory into a flatter solution. It is cheap insurance for the high-LR regime F1 puts the hybrid in.
- **Change.**
  - `nn.CrossEntropyLoss(label_smoothing=args.label_smoothing)`.
  - `torch.optim.swa_utils.AveragedModel` updated each phase-2 epoch from epoch 10, then `update_bn` on the fine-tune loader.
  - ⚠ Do **not** apply `update_bn` to BN statistics alone without gradients: that is AdaBN, which collapses this model (Report 1 §6).
- **Test.** On top of F1, single factor each. Report ECE alongside accuracy.
- **Falsified if** accuracy and ECE are both unchanged.

---

## 4. Run plan (pre-registered)

The pilot was post-hoc. The plan below is what turns it into a claim.

**Protocol.**

- Canonical pre-training: minmax-only, 100 epochs, patience 10, val-split 0.33, augmentation.
- Phase 2: 20 epochs with `--finetune-val-split 0.1`. Select the LR and any feature hyperparameter on fine-tune **validation loss**, never on test.
- **5 seeds** (1–5).
- Test scored once per final arm.
- Paired t-interval on seed and per-seed McNemar, as in the §3.2 report.

| stage | arms | runs | GPU time* | decision rule |
|---|---|---|---|---|
| 0 | F1 confirmation: `fusion` and `legacy_cnn`, phase-2 LR ∈ {1e-4, 3e-4, 1e-3, 3e-3} by validation | 2 × 5 pre-train + 40 phase-2 | ~2 h | adopt the validated LR per architecture |
| 1 | F2, F3, F4 single-factor, each + F1 | 3 × 5 | ~2 h | keep each whose paired CI > 0 **or** that halves seed s.d. |
| 2 | F5 on top of stage-1 best (also plain CNN) | 2 × 5 | ~1.5 h | keep if CI > 0 |
| 3 | F6 (2 arms), F7 (3 arms), F8 | 6 × 5 | ~4 h | best tokeniser / position scheme |
| 4 | F9, F10, F14 on top | ~4 × 5 | ~2 h (phase-2 only for F10, F14) | keep if CI > 0 |
| 5 | F11, F12, F13 | ensemble: 0; distil: 5; multitask: 2 × 5 | ~2 h | report alongside, separate claim |

\* RTX 3060, 5–20 min per full run, ~1 min per phase-2-only run.

**Stop rules.**

- If stage 0 picks 1e-4 for the hybrid on validation, F1 is not robust, and the paper cannot use it. Stop and investigate the validation split, which has only 10 spectra per class.
- If stages 1–3 together add < 1 pp over F1, accept that the hybrid's ceiling here is ~78 %. Report it as an architecture comparison, and push only F11 and F12, which use it as a partner.

---

## 5. Code already changed (uncommitted)

| file | change | defaults |
|---|---|---|
| `src/model.py` | `FusionNet(token_init_std=None, norm_first=False, pool='cls')` | unchanged; old checkpoints load, checked |
| `main.py` | new `--model-type fusion_fix` = `FusionNet(token_init_std=0.02, norm_first=True, pool='mean')` | no existing choice changed |
| `Amos/hybrid_features/pilot_finetune.py` | fine-tune-only pilot | new file |
| `Amos/hybrid_features/ensemble_check.py` | plain + hybrid ensemble | new file |

Self-check: the default FusionNet loads a canonical `reference.pth`; `fusion_fix` gives (B, 30) in train and eval modes; both have 75,694 parameters.

## 6. What the outcomes would mean for the paper

The paper does not report the hybrid today (only the plain CNN and ResNet).

- **If F1 holds on 5 seeds**, the hybrid stops being a straw man. "Attention underperforms on this data" would then be a recipe artefact, which matters if the team ever cites the Sept. grid.
- **Methodology.** The phase-2 LR must be chosen per architecture. The ResNet is also fine-tuned at the plain CNN's 1e-4. A 4-run check of the ResNet at {3e-4, 1e-3} would close an obvious reviewer question about the plain-vs-ResNet comparison. It belongs with the §3.2 / §3.3 work, not here.
- **If F11 or F12 beats the plain CNN**, that is the first result in the repo above 83.9 % from architectures trained only on Bacteria-ID. The foundation B1 reached 83.1 % with external pre-training.

## 7. Caveats

- **Post-hoc pilot.** The Report 1 pilot and the §2 results here read test accuracy for every arm. Treat them as hypothesis-generating; §4 is the confirmatory design.
- **Three seeds.** Every interval here has df = 2.
- **Reload drift.** Pilot arms re-run phase 2 in a new process. cuDNN is not bit-deterministic, so ≤ 0.3 pp per seed differs from the canonical single pass.
- **Not tested here:** F5–F10 and F12–F14. Their gains in Report 1 §6 are judgements from the diagnosis, not measurements.
