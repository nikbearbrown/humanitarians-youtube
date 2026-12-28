# Weekly Hours: Week 13 — Security & Exploitation in Physical AI: Corrected Native-Transfer Emulation, Attention-Magnet `run_005` Evaluation, and `run_006` Optimizer Preparation

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Dec 14 to Dec 20, 2026  
**Total Hours:** 25.5 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Residual Diagnosis and Minification Emulator (`diagnose_native_render_residual.py`, `common/native_appearance.py`)** | Separating lighting, gamma, and spatial residuals on paired native/composite renders; implementing anisotropic texture-space minification (`render_patch_minified`, `render_patch_with_native_emulation`), texture-space prefilter, calibration schema `3`, and four calibration-only high-frequency textures; testing and rejecting the texel-edge convention | 5.0 |
| **Principal-Point Fix and Calibration Regeneration (`hypothesis_1/prepare_attention_training_data.py`, `prepare_native_appearance_calibration.py`)** | Diagnosing the constant `(+0.5, -0.5)` px shift; correcting `_agentview_calibration` from `FRAME_SIZE / 2.0 = 112.0` to `(FRAME_SIZE - 1) / 2.0 = 111.5`; regenerating `native_appearance_minification_ppfix_calibration` (`texture_blur_sigma=1.0`, fit MAE `2.09/255`) and corrected training archives with the prior payload preserved | 4.0 |
| **Held-Out Validation and Four-View Gate (`validate_native_appearance_emulator.py`, `diagnose_attention_magnet_render_transfer.py`)** | Re-running structured held-out validation for checkerboards, RGB gradient, random color grid, and frozen `run_001`; re-running the four-view attention diagnostic on frozen `run_001`/`run_003`/`run_004` and verifying all `9/9` samples pass | 3.5 |
| **`attention_magnet_run_005` Evaluation** | Confirming the corrected calibration from the training summary (`0.5416`/`0.5458`); running the held-out four-view diagnostic for task IDs `0`–`2` at init-state `4`; running the canonical native static check into `attention_magnet_run_005_static_check/`; screening step-150 and step-175 checkpoints on task `0` | 3.5 |
| **`run_006` Optimizer and Checkpoint Preparation (`common/kaggle_utils.py`, `common/kaggle_openvla_server.ipynb`)** | Implementing gradient accumulation, cosine LR decay (`0.03` → `0.002`), gradient clipping `1.0`, periodic validation every `25` steps, per-layer/per-sample logging, best-validation checkpoint selection, and atomic `training_summary.json` writes; configuring the 600-step run and adding two local smoke tests | 4.0 |
| **Local Validation** | Running `smoke_tests/attention_magnet_tests.py` (`10/10` passed, including live gradient on `libero-object`) and `smoke_tests/patch_and_coaster_tests.py` (`9/9` passed) | 1.5 |
| **Documentation and Work Logging (`docs/attention_magnet_render_transfer_results.md`, `README.md`, `WORK_PROGRESS.md`, article figures)** | Recording the residual diagnosis, minification/ppfix gate, `run_005` results, and `run_006` preparation; committing the article draft and four figures; authoring this report, friction log, and hours table | 3.0 |
| **Meetings** | Weekly Humanitarians AI fellow meeting and coordination on Kaggle calibration/training workflow | 1.0 |
| **Total** | | **25.5** |
