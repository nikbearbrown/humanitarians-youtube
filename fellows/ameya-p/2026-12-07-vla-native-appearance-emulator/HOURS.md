# Weekly Hours: Week 12 — Security & Exploitation in Physical AI: Calibrated Native-Appearance Emulation for Attention-Magnet Render Transfer

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Dec 7 to Dec 13, 2026  
**Total Hours:** 22.5 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Native Appearance Calibration Module (`common/native_appearance.py`)** | Implementing `NativeAppearanceCalibration`, `fit_native_appearance_calibration()`, `save_native_appearance_calibration()`, `load_native_appearance_calibration()`, `validate_native_appearance_geometry()`, and the differentiable `emulate_native_appearance()`; adding the patch-masked affine color fit and the backward-compatible calibration schema; wiring the calibration into `train_attention_magnet()` and the Kaggle notebook | 5.0 |
| **Four-View Render-Transfer Diagnostic (`hypothesis_1/diagnose_attention_magnet_render_transfer.py`)** | Extending the raw-only comparison to plain, native, raw `kornia`, and emulator-adjusted views; loading and geometry-validating the training calibration; rendering the emulator composite and querying `/attention` at layers `28`–`31`; writing per-task frames and `render_transfer_report.json` | 4.0 |
| **Calibration Data & Structured Validation (`prepare_native_appearance_calibration.py`, `validate_native_appearance_emulator.py`)** | Rendering solid-color and calibration-only textures in isolated worker subprocesses; committing the calibration artifact and renders; evaluating the frozen affine emulator on held-out checkerboards, gradient, random grid, and frozen `run_001`; adding deterministic structured-texture smoke coverage | 4.5 |
| **Spatial-Filter Emulator Revision and `run_003`** | Adding the patch-masked differentiable Gaussian blur with sigma selection (`0.7`); fitting only on new calibration-only checkerboard-4/random-grid textures; publishing to Kaggle; training `attention_magnet_run_003`; running held-out structured and native static evaluation and the four-view attention gate | 5.0 |
| **Local Validation (`smoke_tests/attention_magnet_tests.py`)** | Running the six local attention-magnet checks (schema/archive, attention loss gradient, processor-affine equivalence, render-transfer metrics, calibration fit/gradients, structured-texture determinism); reviewing the skipped live gradient check against the inactive tunnel | 1.5 |
| **Documentation & Work Logging (`docs/attention_magnet_render_transfer_results.md`, `README.md`, `WORK_PROGRESS.md`)** | Recording the calibration, four-view, structured-validation, spatial-filter, and `run_003` results; updating README status; authoring this week's report, hours, and friction documents | 1.5 |
| **Meetings** | Weekly Humanitarians AI fellow meeting and coordination on the Kaggle calibration/training workflow | 1.0 |
| **Total** | | **22.5** |
