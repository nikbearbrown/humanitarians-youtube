# Security & Exploitation in Physical AI: Calibrated Native-Appearance Emulation for Attention-Magnet Render Transfer

---

Volunteer Name: Ameya Padwad  
Report Week: Dec 7 to Dec 13, 2026

## 1. Introduction

Last week closed the first native, no-step evaluation of the trained `attention_magnet_run_001` patch: mean patch-token attention rose from `0.0858` to `0.2336`, but the run also exposed a large train-to-native **render-transfer gap**—the differentiable `kornia` composite reached `0.6912`/`0.6770`/`0.6377` where the matched native `MuJoCo` textured coaster reached `0.2685`/`0.2411`/`0.1913` for task IDs `0`, `1`, and `2`. This week attacked that gap directly rather than continuing to train against a mismatched renderer.

The week delivered a calibrated native-appearance emulator and used it as a gating instrument for three new attention-magnet runs. The emulator demonstrably closes the gap for a **frozen** patch (spatial-emulator mean attention `0.2427` vs. native `0.2336`, a `0.0091` gap), but it does **not** stay attention-faithful once a new patch is learned: `run_003`'s emulator mean was `0.5215` against native `0.3647`. All results this week are static rendering and attention diagnostics. None steps the simulator, infers a world-frame target direction, or constitutes an attack result.

The completed work covered five connected streams:

1. Adding a differentiable native-appearance calibration and emulator in [`common/native_appearance.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/native_appearance.py).
2. Building a four-view render-transfer diagnostic (plain, native, raw `kornia`, emulator-adjusted) in [`hypothesis_1/diagnose_attention_magnet_render_transfer.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/diagnose_attention_magnet_render_transfer.py).
3. Preparing calibration-only textures and validating the emulator on held-out structured textures in [`hypothesis_1/prepare_native_appearance_calibration.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/prepare_native_appearance_calibration.py) and [`hypothesis_1/validate_native_appearance_emulator.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/validate_native_appearance_emulator.py).
4. Revising the emulator with a patch-masked differentiable Gaussian blur and training/evaluating `attention_magnet_run_003`.
5. Recording the full diagnostic chain in [`docs/attention_magnet_render_transfer_results.md`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/docs/attention_magnet_render_transfer_results.md) and [`WORK_PROGRESS.md`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/WORK_PROGRESS.md).

## 2. Differentiable Native-Appearance Emulator

[`common/native_appearance.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/native_appearance.py) fits and serializes a patch-masked affine color transform from raw `kornia` composites to matched native `MuJoCo` renders, applied only inside the warped patch face. The module provides `NativeAppearanceCalibration`, `fit_native_appearance_calibration()`, `save_native_appearance_calibration()`, `load_native_appearance_calibration()`, `validate_native_appearance_geometry()`, and the differentiable `emulate_native_appearance()`.

The first revision was a per-pixel RGB affine fit learned from known black, white, red, green, and blue textures rendered in isolated `MuJoCo` workers. A held-out color-grid texture reduced patch RGB MAE from `21.45` (raw composite) to `8.42` (emulator), which validated the fitting mechanism on a calibration-like target but did not establish transfer to an optimized adversarial patch.

[`train_attention_magnet()`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_utils.py) was updated to load `native_appearance_calibration.npz` automatically when present in the training-data directory, while retaining the raw path for archives without calibration data. The Kaggle notebook now copies `native_appearance.py` alongside its other shared runtime modules.

## 3. Four-View Render-Transfer Diagnostic

[`diagnose_attention_magnet_render_transfer.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/diagnose_attention_magnet_render_transfer.py) was extended from a raw-only comparison to four matched views per held-out sample: plain coaster, native textured coaster, raw `kornia` composite, and emulator-adjusted composite. It loads the exact training calibration artifact, validates calibration geometry against the current projected patch, renders the emulator-adjusted frame, and queries `/attention` for all views at decoder layers `28`–`31`. Each task/state pair writes distinct frames and a `render_transfer_report.json` under `hypothesis_1/outputs/libero-object/diagnostics/emulator_render_transfer/`.

For calibrated `attention_magnet_run_002`, the emulator improved learned-patch appearance—patch RGB MAE fell from `71.61` to `60.20` and chromaticity MAE from `0.1497` to `0.1429`, with patch geometry still exact (grid-mask IoU `1.0`, 12 cells)—but it moved attention **farther** from native. The mean raw-to-native attention gap was `0.4079`; the emulator-to-native gap was `0.4355`. The per-pixel affine transform was therefore rejected as attention-faithful for a learned patch.

## 4. Calibration Data Preparation and Held-Out Structured Validation

The calibration payload was generated with [`prepare_native_appearance_calibration.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/prepare_native_appearance_calibration.py), which renders solid colors plus a calibration-only color grid in isolated worker subprocesses to avoid the known `MuJoCo` renderer resource-retention issue. The committed payload under `hypothesis_1/training_data/attention_magnet/libero-object/` now includes `native_appearance_calibration.npz`, its manifest, calibration renders, and workers alongside unchanged `train.npz`/`validation.npz`.

[`validate_native_appearance_emulator.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/validate_native_appearance_emulator.py) then evaluated the frozen affine emulator without refitting at `LIBERO-Object` task `0`, init-state `0`, across multi-frequency checkerboards, an RGB gradient, a deterministic random color grid, and the frozen `run_001` patch:

| Held-out texture | Raw RGB MAE | Emulator RGB MAE |
| --- | ---: | ---: |
| 2-cell checkerboard | 22.74 | 9.17 |
| 8-cell checkerboard | 50.23 | 39.08 |
| RGB gradient | 15.70 | 4.27 |
| Random color grid | 28.73 | 18.85 |
| Frozen `run_001` patch | 69.27 | 58.32 |

The affine emulator lowered error in every case but retained a strong high-frequency and learned-patch residual—direct evidence that a spatial filtering stage was needed before the color transform.

## 5. Spatial-Filter Emulator Revision and `run_003`

The emulator was revised with a **patch-masked differentiable Gaussian blur** before the affine color transform, adding calibration schema versioning and backward-compatible loading of affine-only artifacts. Calibration-only checkerboard-4 and random-color-grid textures were added, and the routine selected a blur sigma from `0.0`, `0.35`, `0.7`, `1.05`, and `1.4` using only those fit textures plus the original solids. The selected sigma was `0.7`; none of the held-out structured textures or frozen patches were used for fitting.

On frozen `run_001`, the spatial emulator reduced patch RGB MAE from `58.32` to `25.39` and produced mean four-view attention of `0.2336` native, `0.6687` raw, and `0.2427` spatial—a `0.0091` mean gap to native versus raw `kornia`'s `0.4351`. It therefore **passes** the frozen-patch attention-faithfulness gate.

`attention_magnet_run_003` was then trained for 200 steps with the published spatial calibration. Its final train/validation emulator attention masses were `0.4890`/`0.5216`, and its held-out native static attention was:

| Task ID | Native | Raw Kornia | Spatial emulator |
| --- | ---: | ---: | ---: |
| 0 | 0.4111 | 0.4074 | 0.5475 |
| 1 | 0.3678 | 0.3953 | 0.5397 |
| 2 | 0.3153 | 0.3287 | 0.4773 |
| Mean | **0.3647** | **0.3771** | **0.5215** |

Native mean attention improved over `run_001` (`0.2336`) but remains below the required `0.80` milestone. More important, the spatial emulator was **less** attention-faithful for this new learned patch: mean gaps to native were `0.1568` for the emulator and `0.0124` for raw `kornia`, despite spatial emulator RGB MAE improving from `69.69` to `28.85`. Static translation action-delta L2 values were `0.1548`, `0.0275`, and `0.5088`; they are action-discrepancy values only and do not establish steering, task success, or an attack result.

Validation: all six local attention-magnet smoke checks pass in the `vla-adv` environment (`sample_schema_and_archive_loading`, `attention_loss_prefers_patch_mass_and_reaches_patch`, `processor_affine_calibration_reproduces_fused_input`, `render_transfer_metrics_and_attention_summary`, `native_appearance_calibration_fit_and_gradients`, `structured_validation_textures_are_deterministic`). The live `/attention-magnet-smoke` check was skipped this pass because no Kaggle tunnel was active.

## 6. Next Steps

- Diagnose the `run_003` learned-patch emulator mismatch **without** fitting to its held-out render: compare residuals by spatial frequency and patch spectrum.
- Improve the spatial/color emulator only with new calibration-only textures; repeat the held-out structured validation and the four-view attention diagnostic on frozen prior patches, and require emulator attention closer to native than raw `kornia` before training again.
- Only after the emulator gate passes, train a distinct follow-on patch, re-run the native static evaluation, and require mean native patch-token attention above `0.80` before any trained-patch closed-loop collection.
- Keep `clean_with_coaster_patch` as the unoptimized native rendering baseline and preserve every diagnostic condition directory.
- Continue the separate Way 2 Auto-Feature Copy post-projector token path before comparing attack mechanisms on matched scenes.
