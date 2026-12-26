# Weekly Hours: Week 14 — Security & Exploitation in Physical AI: Attention-Ceiling Diagnosis, Sigmoid Low-Resolution Patch Parameterization (`run_007`), and Patch-Placement Bounds

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Dec 21 to Dec 27, 2026  
**Total Hours:** 32.0 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **`attention_magnet_run_006` Training and Native Diagnosis** | Verifying the 600-step `run_006` artifacts (accumulation `4`, cosine LR `0.03` → `0.002`, clip `1.0`); held-out structured appearance validation; four-view gate on task IDs `0`–`2` at init-state `4`; native static check into `attention_magnet_run_006_static_check/`; patch comparison against `run_005` (pixel MAE `80.47`, correlation `0.4016`) and plateau analysis | 4.0 |
| **Attention Ceiling Test Implementation (`common/kaggle_utils.py`, `common/kaggle_openvla_server.ipynb`)** | Factoring `_attention_maps_for_image()` out of `_attention_maps_with_patch()` with optional per-head maps; implementing `run_attention_ceiling_test()` (`patch_footprint` and `full_cells` variants, sigmoid pixels, per-layer/per-head/uint8-quantized logging, atomic summary writes); notebook CELL 3b; two new smoke tests | 4.5 |
| **Attention Ceiling Test Run and Analysis** | Publishing `kaggle_utils.py`, running the ceiling test on Kaggle (`libero-object`, T4 ×2), and analyzing per-layer/per-head results (`patch_footprint` `0.7619`, `full_cells` `0.9219`); confirming clean masses match the native plain-coaster values | 3.0 |
| **`run_007` Sigmoid/Latent Parameterization (`train_attention_magnet()`)** | Adding `patch_parameterization` (`"clamp"`/`"sigmoid"`) and `latent_size` with bilinear upsampling to `64`, the sigmoid saturated-pixel metric, and summary fields; clamp-path equivalence check against the `run_006` trainer; notebook configuration; new smoke test | 4.0 |
| **`run_007` Training Review and Native Diagnosis** | Verifying `run_007` artifacts; structured appearance validation, four-view gate, and native static check into `attention_magnet_run_007_static_check/` (native mean `0.5324`, `6.21x`); cross-run comparison with `run_005`/`run_006` | 3.5 |
| **Placement Ceiling Check and Physical Placement Search (`common/kaggle_utils.py`, `hypothesis_1/search_patch_placements.py`)** | Implementing `grid_aligned_placement_corners()`, `placement_ceiling_candidates()`, `patch_corners_override`, and `run_attention_placement_check()` (notebook CELL 3c); writing the CPU `CoasterSpec` pose search with fixed physical area, exact `render_patch_minified` rescoring, and ±0.5 px mask-stability filtering; diagnosing and preserving the non-robust first ranking; storing `LIBERO_OBJECT_PHYSICAL_PLACEMENTS`; new smoke test | 6.0 |
| **Placement Ceiling Run and Decision Analysis** | Running the five-placement check on Kaggle and applying the `AGENTS.md` decision rule (`physical_rotate` `0.8016`, `2/3`; current placement kept) | 2.0 |
| **Local Validation** | Running `smoke_tests/attention_magnet_tests.py` after each change (`11/11` local and `12/12` live after the ceiling test; `13/13` with live gradient after `run_007`; `13/13` local after the placement check), plus `patch_and_coaster_tests.py` (`9/9`), `setup_tests.py` (`4/4`), and `utils_tests.py` (`4/4`) | 1.5 |
| **Documentation and Work Logging (`docs/attention_magnet_render_transfer_results.md`, `WORK_PROGRESS.md`, `AGENTS.md`)** | Recording `run_006`, ceiling, `run_007`, and placement results; updating the attention-lifting plan and interim-target decision; authoring this report, friction log, and hours table | 2.5 |
| **Meetings** | Weekly Humanitarians AI fellow meeting and coordination on the interim attention target and geometry decision | 1.0 |
| **Total** | | **32.0** |
