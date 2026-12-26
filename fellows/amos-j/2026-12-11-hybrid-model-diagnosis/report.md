# Hybrid model (FusionNet): unresearched features that should improve it, Report 1 of 2

**Compiled:** 2026-12-20 · **Branch:** `amosj` (uncommitted) · **Owner:** Amos Jaimes
**Continued in:** [HYBRID_FEATURES_REPORT_2.md](HYBRID_FEATURES_REPORT_2.md). That report has the mechanism, the implementation, the protocol and the full pilot data for each feature.
**Artefacts:** [`Amos/hybrid_features/`](hybrid_features/) holds the pilot script, `pilot_results.json`, test probabilities and logs.

This report answers three questions:

1. Where does the hybrid stand?
2. What has already been tried on it?
3. Which features have **not** been researched yet and are likely to improve it?

A cheap pilot backs the top recommendation.

---

## 1. Summary

1. **The hybrid is the weakest model in the canonical grid, and not because of the architecture class.**
   - Under the paper's protocol (minmax-only, 100 + 20 epochs, 3 seeds), FusionNet scores **66.5 ± 1.9 %**.
   - For comparison: the plain CNN scores 83.9 %, the ResNet 79.6 %, the pure Transformer 72.8 %.
   - It even loses to the pure Transformer that has no CNN front-end.
   - The foundation project's from-scratch arm (S) uses a larger CNN-stem + Transformer of the same family with a modern recipe, and reached 80.9 % on T1. Hybrids can work on this data; this one is set up badly.
2. **The main fault is in fine-tuning, not pre-training.**
   - In-domain validation accuracy is 83–88 %, but the hybrid ends fine-tuning fitting only **74 %** of the 3,000 fine-tune spectra in eval mode. The plain CNN fits 96 %.
   - It is under-adapted: phase 2 runs at LR 1e-4, which is 10× too small for a Transformer to cross the 1 s → 2 s acquisition shift in 20 epochs.
3. **Pilot: one change, +11.4 points.**
   - Re-running only phase 2 from the existing checkpoints at LR 1e-3 raises test accuracy from **66.4 ± 2.1 % to 77.8 ± 0.6 %**.
   - Paired Δ is **+11.4 pp**, 95 % CI [+6.8, +16.0], and the gain shows on every seed: +10.3, +13.5, +10.4.
   - The same change **hurts** the plain CNN (83.8 → 81.0 %), so this is a property of the hybrid, not a better recipe in general.
4. **The hybrid carries information the plain CNN lacks.**
   - It is right on 5.4 % of test spectra the plain CNN gets wrong.
   - Taking whichever of the two models is right (the oracle) would reach 89.2 % vs 83.9 %. This makes the hybrid worth fixing even if it never beats the plain CNN alone, as an ensemble member or distillation partner (F11, F12).
5. **Fourteen features below have never been tried on the hybrid.** They are ranked in §6. The four cheapest, which need no new data, no pre-training corpus and under 20 lines each, are:
   - F1: a fine-tune LR of its own;
   - F2–F4: the three Transformer-hygiene fixes (small token init, pre-LayerNorm, mean-pool read-out);
   - F5: AdamW with decay on weights only, plus warm-up.

   Report 2 gives the single-factor plan to test them and the result of a first combined arm (`fusion_fix`).

---

## 2. The hybrid model

`FusionNet` in [src/model.py](../src/model.py): a small CNN front-end turns the 1,000-point spectrum into 50 tokens, and a 2-layer Transformer reasons over them.

| step | op | output |
|---|---|---|
| CNN stem | Conv1d(1→16, k7, s2) → BN → ReLU | (B, 16, 500) |
| | MaxPool(k5, **s5**) | (B, 16, 100) |
| | Conv1d(16→64, k3) → BN → ReLU → MaxPool(2) | (B, 64, 50) |
| tokens | permute, prepend CLS, add learned positional embedding (both `torch.randn`, std **1.0**) | (B, 51, 64) |
| Transformer | 2 × post-LN encoder layer, 4 heads, FFN 128, dropout 0.2 | (B, 51, 64) |
| head | LayerNorm → Dropout 0.2 → Linear(64→30) on the CLS token | (B, 30) |

- **Size:** 75,694 parameters, 88 % of them (66,944) in the Transformer.
- **Tokens:** each token sees 45 input points (≈ 54 cm⁻¹) with a stride of 20 points (24 cm⁻¹).
- **Training:** main.py treats it like every other model. Pre-training uses Adam 1e-3 with *coupled* L2 0.01, cosine, patience 10. Fine-tuning uses Adam **1e-4**, 20 epochs, no augmentation.

## 3. Where it stands (canonical protocol, 3 seeds)

| model | params | test acc (%) | macro-F1 (%) | test loss | best pre-train val acc (%) |
|---|---|---|---|---|---|
| Plain CNN | 40,446 | **83.89 ± 0.33** | 83.37 | 0.553 | 91.8–94.0 |
| 1D ResNet | 262,510 | 79.56 ± 1.78 | 79.24 | 0.705 | 88.3–92.6 |
| Multiscale CNN | 193,358 | 74.60 ± 0.93 | 74.45 | 0.879 | n/a |
| Transformer1D | 109,726 | 72.76 ± 5.65 | 72.16 | 0.878 | 84.3–89.6 |
| **FusionNet (hybrid)** | **75,694** | **66.47 ± 1.85** | **65.09** | **1.025** | **82.7–88.0** |

Source: `runs/*_abl-minmax_only_*` (Sept 17 grid), recomputed from each run's `metrics.json`.

## 4. What has already been researched

| on FusionNet | result | source |
|---|---|---|
| default config, old code | 60.87 % (1 run) | `results/fusion_exp1.log` |
| + mixup α = 0.2 | 55.80 %, −5.1 pp | `results/fusion_mixup.log` |
| shift/noise/scale augmentation in pre-training | part of every run | canonical grid |
| minmax-only preprocessing, 3 seeds | 66.47 ± 1.86 % | `results/ablation/fusion_minmax_only_*` |

Nothing else. The Phase 2 flags were tested only on the plain CNN: fine-tune validation, fine-tune augmentation, fine-tune weight decay, LR multiplier, fine-tune patience. The §3.2 downsampling ablations covered only the plain CNN and the ResNet.

The **foundation model** (`foundation/`) is a different, 5 M-parameter CNN-stem + Transformer. Its design or adaptation already researched these ideas:

- MAE pre-training on 242 k external spectra;
- a multi-scale stem with GroupNorm;
- sinusoidal wavenumber positions;
- AdamW with warm-up and clipping;
- layer-wise LR decay;
- head-first fine-tuning (LP → FT);
- LoRA.

None of these has been ported to FusionNet. Where a feature below borrows from the foundation work, the table says so; that is evidence it suits this data, not proof it helps a 75 k model.

The foundation spec lists **AdaBN / test-time adaptation**, **invariance losses** and **multiple seeds of pre-training** as out of scope (§12). The pilot tests AdaBN here.

## 5. Diagnosis: five signs of what is wrong

| # | observation | number | reading |
|---|---|---|---|
| 1 | under-fit after fine-tuning | clean fine-tune-set accuracy **74.3 %** (plain CNN 96.3 %); train-mode accuracy in the last fine-tune epoch 66 % | phase 2 ends far from convergence: under-adaptation, not overfitting |
| 2 | large shift at the start of fine-tuning | fine-tune epoch-1 accuracy **43–45 %** (plain CNN 66–70 %) | the hybrid's reference features transfer worse to 2 s spectra, so it needs *more* adaptation, yet gets the same LR budget |
| 3 | largest in-domain → test drop | val 82.7–88.0 % → test 64–68 %, a drop of **≈ 19 pp** (plain CNN ≈ 10 pp) | the same shift problem seen from the other side |
| 4 | badly scaled tokens | positional embedding and CLS start at std **1.0**, while the CNN tokens (after BN → ReLU → MaxPool) measure mean 0.22, s.d. 0.30. After training, coupled L2 has shrunk the positional embedding to std **0.074** | early epochs are spent undoing the init, and weight decay keeps eroding position information |
| 5 | unstable pre-training | early stops at epochs **27, 46, 100**; best val loss 0.40–0.53 (plain CNN 0.23–0.29) | a post-LN Transformer under Adam with no warm-up, as the §3.3 report found for the ResNet |

Signs 1–3 point to fine-tuning, signs 4–5 to Transformer hygiene. Both are cheap to fix.

## 6. Features not yet researched on the hybrid, ranked

"Expected gain" is a judgement from the diagnosis and the pilot. Only F1 has been measured so far, and F2–F4 jointly in Report 2. Cost is engineering time plus GPU time on the RTX 3060, where one canonical run takes 5–20 minutes.

| rank | feature | what it targets | prior evidence in this repo | expected gain | cost |
|---|---|---|---|---|---|
| **F1** | **Fine-tune LR of its own** (hybrid at 1e-3, plain CNN stays at 1e-4) | sign 1–3 | **pilot: +11.4 pp** [+6.8, +16.0] | **measured** | a flag that already exists (`--finetune-lr-mult 1.0`) |
| **F2** | Small token init (CLS / positions std 0.02) | sign 4 | Transformer1D has the same std-1.0 init (Research Reference §6.5) | +1–3 pp, steadier seeds | 2 lines |
| **F3** | Pre-LayerNorm encoder (`norm_first=True`) | sign 5 | none | stabler pre-training, fewer early stops | 1 line |
| **F4** | Mean-pool read-out instead of CLS | sign 2, 4 | every CNN here reads out with global average pooling | +1–2 pp | 1 line |
| **F5** | AdamW with decay on weights only, plus warm-up and gradient clipping | sign 4, 5 | foundation recipe; positional std collapse to 0.074 | +1–3 pp | ~20 lines in main.py |
| **F6** | Gentler tokeniser: replace MaxPool(5, 5) with a learned stride-2 conv to give 100 tokens of 12 cm⁻¹ | resolution: 24 cm⁻¹ tokens vs ~10–20 cm⁻¹ Raman bands | §3.2 found learned and fixed downsampling interchangeable *in the plain CNN*, but there the CNN still sees every point | +1–3 pp | 5 lines, 2× attention cost |
| **F7** | Plain-CNN trunk as the tokeniser (first 3 blocks of LegacyCNN → 37 tokens), optionally initialised from the trained plain CNN | reuses the best front-end in the repo | plain CNN 83.9 %; the hybrid's own stem is 2 layers | +2–6 pp; could be the first hybrid to rival the plain CNN | new class, ~40 lines |
| **F8** | Wavenumber-aware positions: sinusoidal in cm⁻¹, or a relative bias (ALiBi / RoPE) | position info lost to decay (sign 4); shift robustness | sinusoidal cm⁻¹ positions used by the foundation model | +0.5–2 pp, better under shift | 10–20 lines |
| **F9** | Physics augmentation in phase 2: baseline drift, band broadening, axis stretch (from `foundation/data/corrupt.py`) | the 1 s → 2 s shift | corruptions exist and are tested, but were used only for MAE pre-training. The pilot shows plain shift/noise/scale does **not** help in phase 2 (−0.8 pp) | 0 to +2 pp | ~15 lines (reuse) |
| **F10** | Head-first fine-tuning (LP → FT) and layer-wise LR decay in phase 2 | sign 2 | helped B1 in the foundation work | +0.5–2 pp on top of F1 | ~25 lines |
| **F11** | Plain CNN + hybrid ensemble | complementary errors (oracle 89.2 %) | `src/tools/ensemble.py` exists but only for same-architecture seeds | +1–2 pp over the plain CNN, once F1 is in | no training |
| **F12** | Distil the plain CNN (teacher) into the hybrid | sign 1–3 | none | +1–3 pp for the hybrid | ~30 lines |
| **F13** | Auxiliary treatment-group head (8 empiric-treatment classes) as multi-task | clusters of confusions (§10 of the Research Reference) | treatment accuracy is only *read out* today | +0.5–1 pp, better treatment accuracy | ~25 lines, needs the 30→8 map from the paper |
| **F14** | Label smoothing (0.1) and weight averaging (EMA / SWA) in phase 2 | sharp, unstable fits on 100 spectra/class | none for any model | +0.5–1 pp, lower ECE | ~10 lines each |

**Tested and dropped:**

- **AdaBN.** Re-estimating BN statistics on the fine-tune set alone collapses accuracy to **41.3 %** (−25 pp). The Transformer was trained on reference-domain BN statistics and breaks when they move. Do not pursue it for this architecture.
- **Plain augmentation in phase 2** with the existing three transforms is neutral at matched LR. This agrees with the plain-CNN Phase 2 runs.

## 7. Pilot evidence (fine-tune only, from the 3 canonical checkpoints)

All arms load the same `reference.pth` per seed and only re-run phase 2. Epoch counts are fixed, so nothing is selected on test. The pilot reproduces the canonical number (66.42 vs 66.47 %).

| arm | test acc (%) | macro-F1 (%) | clean fine-tune acc (%) | paired Δ vs base |
|---|---|---|---|---|
| base (LR 1e-4, 20 ep) | 66.42 ± 2.07 | 65.06 | 74.26 | n/a |
| AdaBN only (no gradients) | 41.27 ± 3.52 | 34.69 | 41.68 | −25.2 |
| LR 3e-4, 20 ep | 73.96 ± 1.31 | 73.14 | 83.82 | +7.5 [+4.1, +11.0] |
| **LR 1e-3, 20 ep** | **77.82 ± 0.55** | **77.19** | 92.82 | **+11.4 [+6.8, +16.0]** |
| LR 1e-3, 20 ep, + aug | 76.99 ± 0.31 | 76.42 | 90.50 | +10.6 |
| LR 1e-3, 60 ep, + aug | 76.90 ± 1.47 | 75.84 | 94.46 | +10.5 |
| *plain CNN, base* | *83.78 ± 0.42* | *83.28* | *96.34* | |
| *plain CNN, LR 1e-3* | *81.04 ± 0.69* | *79.77* | *100.0* | *−2.7* |

Three readings:

- **Dose-response.** Test accuracy rises monotonically with fine-tune LR (66 → 74 → 78), and the clean fine-tune fit rises with it (74 → 84 → 93).
- **Under-adaptation was the main deficit.** The fixed hybrid (77.8 %) now beats the pure Transformer (72.8 %) and the multiscale CNN (74.6 %). It is 1.7 pp behind the ResNet.
- **Biggest per-class recoveries:**
  - class 24: 0.22 → 0.70;
  - class 1: 0.40 → 0.77;
  - class 8: 0.10 → 0.54;
  - class 2: 0.28 → 0.63;
  - class 21: 0.51 → 0.87.

  Class 6 is now **0.67 against the plain CNN's 0.43**, a clue to the complementarity behind F11 and F12.

## 8. What Report 2 covers

[Report 2](HYBRID_FEATURES_REPORT_2.md) continues from here:

- the mechanism and the code change for every feature F1–F14;
- the result of `fusion_fix` (F2 + F3 + F4 together, trained end-to-end on the canonical protocol), and whether F1 stacks on it;
- the plain CNN + hybrid ensemble check (F11);
- a pre-registered single-factor run plan with seeds, statistics, a GPU budget and stop rules;
- risks, caveats and what each outcome would mean for the paper.

## 9. Caveats

- **Post-hoc pilot.** The arm list was chosen after reading the logs, and test accuracy was read for every arm. It is strong evidence for a hypothesis, not a final number. Report 2 gives the 5-seed, validation-selected protocol that turns it into one.
- **Three seeds.** The CIs use df = 2, so they are wide. The F1 effect is still about 6× the seed s.d. and positive on every seed.
- **Reload drift.** cuDNN is not bit-deterministic across processes, so the pilot's base arm differs from the canonical runs by ≤ 0.3 pp per seed.
