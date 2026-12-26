# Security & Exploitation in Physical AI: Corrected Native-Transfer Emulation, Attention-Magnet `run_005` Evaluation, and `run_006` Optimizer Preparation

---

Volunteer Name: Ameya Padwad  
Report Week: Dec 14 to Dec 20, 2026

## 1. Introduction

Last week closed with a spatial-filter native-appearance emulator that was attention-faithful for a frozen `attention_magnet_run_001` patch (`0.2427` emulator attention vs. `0.2336` native) but not for the newly learned `run_003` patch (`0.1568` emulator gap vs. `0.0124` raw `kornia` gap). This week diagnosed that residual, fixed the geometry that produced it, and re-ran the validation gate before training and evaluating the next attention-magnet patch.

The completed work covered four connected streams:

1. Diagnosing the residual native-render mismatch and replacing the fixed frame-space blur with anisotropic texture-space minification in [`common/native_appearance.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/native_appearance.py).
2. Fixing the camera principal-point half-pixel bias in [`hypothesis_1/prepare_attention_training_data.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/prepare_attention_training_data.py), regenerating the calibration on calibration-only textures, and verifying the held-out structured and four-view attention gates.
3. Evaluating `attention_magnet_run_005` through the four-view diagnostic and the canonical native static check; mean native patch-token attention rose to `0.4971`, still below the required `0.80` milestone.
4. Implementing and testing `run_006` optimizer and checkpoint changes in [`common/kaggle_utils.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_utils.py), [`common/kaggle_openvla_server.ipynb`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_openvla_server.ipynb), and [`smoke_tests/attention_magnet_tests.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/smoke_tests/attention_magnet_tests.py).

All reported metrics are static rendering and attention diagnostics. They do not step the simulator, infer a world-frame target direction, measure task success, or constitute an attack result. `run_005` remains below the `0.80` native-attention gate, `run_006` is configured but not yet trained, and no trained-patch closed-loop collection has begun.

## 2. Residual Diagnosis and Anisotropic Minification

[`hypothesis_1/diagnose_native_render_residual.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/diagnose_native_render_residual.py) was added to separate lighting, gamma, and spatial effects on paired native and composite renders. Lighting was already close to a per-pixel affine transform once calibration colors were used, and gamma accounted for only a small residual. The dominant difference was spatial low-pass filtering: native high-frequency power was `0.11–0.30` of the raw composite for learned patches, so a fixed isotropic frame-space blur could not capture how much detail MuJoCo attenuates for different textures and viewing geometries.

[`common/native_appearance.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/native_appearance.py) was therefore extended with anisotropic texture-space minification (`render_patch_minified` and `render_patch_with_native_emulation`) and an isotropic texture-space prefilter (`texture_blur_sigma`, calibration schema `3`). The minified alpha and grid masks remain identical to the existing `render_patch` masks so saved token masks stay valid. [`hypothesis_1/prepare_native_appearance_calibration.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/prepare_native_appearance_calibration.py) added four calibration-only high-frequency textures (`calibration_checkerboard_6`, `calibration_checkerboard_10`, `calibration_fine_color_grid`, `calibration_fine_noise`), distinct from the held-out structured evaluation set.

The first minification calibration selected `texture_blur_sigma=1.5` with fit MAE `4.75/255` and improved overall mean gap from raw `0.1497` to emulator `0.0059`, but it failed the strict per-run gate for `run_004` (raw gap `0.0017`, emulator gap `0.0261`). A texel-edge sampling convention was tested and rejected (fit MAE `12.2` vs. `12.12`).

Residual inspection then showed a constant `(+0.5, -0.5)` px shift on every calibration-only texture. The root cause was in [`_agentview_calibration`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/prepare_attention_training_data.py): it used `FRAME_SIZE / 2.0 = 112.0` as the principal point instead of the pixel-index center `(FRAME_SIZE - 1) / 2.0 = 111.5`. After the horizontal mirror, that produced the exact half-pixel bias and shifted the phase of high-frequency patch content. With the corrected principal point, the regenerated calibration at `hypothesis_1/outputs/libero-object/diagnostics/native_appearance_minification_ppfix_calibration/` selected `texture_blur_sigma=1.0`, fit MAE `2.09/255`, and reduced held-out color-grid error from `15.31` to `5.37`.

The attention-magnet training archives were regenerated with the corrected corners at `hypothesis_1/outputs/libero-object/diagnostics/attention_magnet_training_data_ppfix/`. Frames, instructions, task/init-state fields, and grid masks were identical to the previous archives; every projected corner shifted by exactly `(+0.5, -0.5)` px. The prior payload is preserved under `training_data_archive_pre_ppfix`, and the updated calibration and archives are in `hypothesis_1/training_data/attention_magnet/libero-object/`.

## 3. Held-Out Structured Validation and Four-View Gate

[`hypothesis_1/validate_native_appearance_emulator.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/validate_native_appearance_emulator.py) evaluated the frozen corrected calibration without refitting on held-out textures at `LIBERO-Object` task `0`, init-state `0`. The emulator-to-native patch RGB MAE results were:

| Held-out texture | Emulator RGB MAE |
| --- | ---: |
| 2-cell checkerboard | 4.52 |
| 8-cell checkerboard | 14.48 |
| RGB gradient | 3.95 |
| Random color grid | 8.14 |
| Frozen `run_001` patch | 11.15 |

All conditions matched at grid-mask IoU `1.0` with 12 native and composite cells. These values improved on the pre-fix validation (`9.87`, `35.17`, `7.20`, `19.76`, and `23.30`, respectively).

[`hypothesis_1/diagnose_attention_magnet_render_transfer.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/diagnose_attention_magnet_render_transfer.py) then repeated the four-view comparison on frozen `run_001`, `run_003`, and `run_004` patches for held-out task IDs `0`, `1`, and `2` at init-state `4`, using decoder layers `28`–`31`:

| Run | Native mean | Raw `kornia` mean | Emulator mean | Raw gap | Emulator gap | RGB MAE raw / minified / emulator |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `run_001` | 0.2336 | 0.2650 | 0.2139 | 0.0314 | **0.0198** | 30.91 / 16.07 / 11.15 |
| `run_003` | 0.3647 | 0.3532 | 0.3734 | 0.0115 | **0.0087** | 34.04 / 18.82 / 12.02 |
| `run_004` | 0.3635 | 0.3253 | 0.3622 | 0.0382 | **0.0013** | 33.93 / 18.92 / 12.11 |
| All | 0.3206 | 0.3145 | 0.3165 | 0.0061 | **0.0041** | 32.96 / 17.93 / 11.76 |

The emulator was closer to native attention than raw `kornia` for all `9/9` frozen-patch samples and all three per-run means, so the four-view emulator gate passes. This validates the rendering approximation only; it is not an attention improvement or an attack result.

## 4. `attention_magnet_run_005`: Four-View Gate and Native Static Check

`attention_magnet_run_005` was trained for 200 steps using the corrected geometry, calibration, and training archives (`seed=0`, `lr=0.05`, `patch_size=64`, `tv_weight=1e-3`, layers `28`–`31`; 12 train / 3 validation samples). Its final train/validation emulator attention masses were `0.5416`/`0.5458`, up from `run_004`'s `0.5013`/`0.5270`. Training attention peaked at `0.6074` at step `165` and ended with a last-50-step mean of `0.5262`; the validation mass `0.5458` exactly matched the local four-view emulator mean, confirming that the remote run used the corrected calibration and corners.

The held-out four-view diagnostic at task IDs `0`, `1`, and `2`, init-state `4` produced:

| Task ID | Plain coaster | Native textured coaster | Raw `kornia` composite | Emulator composite |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0.1199 | 0.5311 | 0.3999 | 0.5728 |
| 1 | 0.0826 | 0.5189 | 0.3874 | 0.5673 |
| 2 | 0.0549 | 0.4413 | 0.3313 | 0.4973 |
| Mean | **0.0858** | **0.4971** | **0.3729** | **0.5458** |

The emulator mean gap to native was `0.0487`, smaller than the raw `kornia` gap of `0.1242`, so the four-view gate passes for `run_005`. Patch RGB MAE was `46.91` raw / `18.53` minified-prefilter / `12.25` emulator-adjusted, with grid-mask IoU `1.0` and 12 covered cells.

The canonical native static check in [`static_action_report.json`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/outputs/libero-object/attention_magnet_run_005_static_check/static_action_report.json) measured plain-coaster masses `0.1199`, `0.0826`, and `0.0549` (mean `0.0858`) versus trained-patch masses `0.5311`, `0.5189`, and `0.4413` (mean `0.4971`), a `5.79x` increase (`+0.4113`). Translation action-delta L2 values were `0.9010`, `0.0275`, and `0.5088`; these are non-directional action-discrepancy diagnostics only.

Checkpoint screening on task `0` found native masses of `0.5252` at step `150`, `0.5275` at step `175`, and `0.5311` for the final patch, so the final checkpoint was the best saved candidate. `run_005` improves native mean attention over `run_004` (`0.3635` → `0.4971`, `+0.1336`, `1.37x`) but remains `0.3029` below the `0.80` milestone. Because the emulator itself reaches only `0.5458`, perfect render transfer alone would not clear the gate; the main remaining bottleneck is attention-objective optimization, plus a smaller native/emulator residual (`0.0487`). No closed-loop collection has begun.

## 5. `run_006` Optimizer and Checkpoint Preparation (Implemented, Not Trained)

[`train_attention_magnet()`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_utils.py) was extended for `run_006` with gradient accumulation, cosine learning-rate decay to an optional minimum, gradient-norm clipping, periodic validation, per-layer/per-sample validation logging, best-validation checkpoint saving, and atomic periodic `training_summary.json` writes. Training metrics now also record learning rate, gradient norm, and patch saturated-pixel fraction.

[`common/kaggle_openvla_server.ipynb`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_openvla_server.ipynb) configures `run_006` with the corrected geometry, calibration, and training archives held fixed: `steps=600`, `learning_rate=0.03` decaying to `0.002`, `grad_accumulation_steps=4`, `grad_clip_norm=1.0`, `validate_every=25`, `patch_size=64`, `tv_weight=1e-3`, layers `(28, 29, 30, 31)`, `seed=0`, and `checkpoint_every=25`. The notebook remains opt-in (`RUN_ATTENTION_MAGNET_TRAINING = False`).

Two local smoke tests were added to [`smoke_tests/attention_magnet_tests.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/smoke_tests/attention_magnet_tests.py): one for the cosine learning-rate schedule and one end-to-end fake-attention training check covering gradient accumulation, later-sample preprocessing validation, validation history, best-checkpoint selection, metric/summary persistence, and atomic summary cleanup. Validation results:

- `conda run --no-capture-output -n vla-adv python smoke_tests/attention_magnet_tests.py`: `10/10` passed, including the live `/attention-magnet-smoke` gradient check on `libero-object` (`mass=0.33719`, `gradient_l1=1.08002e+01`).
- `conda run --no-capture-output -n vla-adv python smoke_tests/patch_and_coaster_tests.py`: `9/9` passed.

No `run_006` training result, four-view gate, native static check, or closed-loop collection exists yet. The implementation is also recorded in [`docs/attention_magnet_render_transfer_results.md`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/docs/attention_magnet_render_transfer_results.md), [`README.md`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/README.md), and [`WORK_PROGRESS.md`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/WORK_PROGRESS.md). The committed article [`my_adversarial_patch_didnt_survive_mujoco_yet.md`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/docs/articles/my_adversarial_patch_didnt_survive_mujoco_yet/my_adversarial_patch_didnt_survive_mujoco_yet.md) records the rendering-gap diagnosis and figures through the `run_001`–`run_004` state; the `run_005` evaluation is recorded in `WORK_PROGRESS.md` and the local static-check artifacts.

## 6. Next Steps

- Publish the updated [`common/kaggle_utils.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_utils.py) to the Kaggle `ameyapadwad44/kaggle_utils` dataset, restart the Kaggle session, and rerun processor-equivalence and live-gradient checks.
- Train `run_006` with the unchanged corrected geometry/calibration/training archives, download `training_summary.json` and checkpoints, and evaluate the best-validation checkpoint through the four-view gate and native static check.
- Require mean native patch-token attention above `0.80` on the held-out evaluation set before adding a distinct trained-patch rollout condition or beginning closed-loop collection.
- Keep the corrected geometry/calibration fixed while isolating optimizer changes, preserve all `run_001`–`run_005` diagnostic and static-check artifacts, and keep `clean_with_coaster_patch` as the unoptimized native rendering baseline.
- After the attention milestone is met, evaluate closed-loop steering and kinematic outcomes against the clean and coaster baselines; the Way 2 Auto-Feature Copy path and `LIBERO-Spatial` baselines remain unstarted.
