# Friction Log: Week 13 — Security & Exploitation in Physical AI: Corrected Native-Transfer Emulation, Attention-Magnet `run_005` Evaluation, and `run_006` Optimizer Preparation

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Dec 14 to Dec 20, 2026

---

## 1. Focus of the week

- Diagnosing the residual native-render mismatch left by the spatial-filter emulator and replacing the fixed frame-space blur with anisotropic texture-space minification.
- Fixing the camera principal-point half-pixel bias and regenerating the calibration and attention-magnet training archives on calibration-only textures.
- Re-validating the corrected emulator on held-out structured textures and frozen prior patches with the four-view attention gate.
- Evaluating `attention_magnet_run_005`, which trained on the corrected calibration, through the four-view gate and the canonical native static check.
- Preparing the `run_006` optimizer and checkpoint changes without starting training or closed-loop collection.

## 2. What was tried, and what was expected

- **Anisotropic texture-space minification before the color transform.** Expectation: modeling MuJoCo's projective minification would reduce the high-frequency residual that the fixed frame-space Gaussian could not capture.
- **Calibration-only high-frequency textures.** Expectation: fitting `texture_blur_sigma` on new checkerboards and fine color/noise grids, never on held-out validation textures or frozen patches, would produce a transferable calibration.
- **Corrected camera principal point.** Expectation: replacing `FRAME_SIZE / 2.0` with `(FRAME_SIZE - 1) / 2.0` would remove the constant `(+0.5, -0.5)` px shift and improve held-out patch appearance.
- **Four-view gate on frozen patches.** Expectation: after the geometry fix, emulator attention would be closer to native than raw `kornia` for all held-out frozen-patch samples and all three prior runs.
- **Corrected calibration for `run_005` training.** Expectation: a rendered view closer to native would let `run_005` raise native static patch-token attention above `run_004`'s `0.3635`.
- **`run_006` optimizer and checkpoint changes.** Expectation: gradient accumulation, cosine learning-rate decay, gradient clipping, periodic validation, and best-validation checkpointing would improve attention capture while keeping the corrected geometry and calibration fixed.

## 3. Points of resistance, and next steps taken

### A fixed frame-space blur did not model content-dependent spatial low-pass

- **Resistance:** residual diagnosis showed native high-frequency power was only `0.11–0.30` of the raw learned-patch composite, with attenuation depending on texture and viewing geometry. The first minification calibration selected `texture_blur_sigma=1.5` and failed the strict per-run four-view criterion for `run_004` (raw gap `0.0017`, emulator gap `0.0261`).
- **Next step:** replaced fixed frame-space filtering with anisotropic texture-space minification in `common/native_appearance.py`, added calibration-only high-frequency textures, tested and rejected the texel-edge convention, then traced the remaining residual to the camera principal point.

### The principal-point bias produced a half-pixel phase error

- **Resistance:** every calibration-only texture still reported the same `(+0.5, -0.5)` px residual. `_agentview_calibration` in `hypothesis_1/prepare_attention_training_data.py` used `FRAME_SIZE / 2.0 = 112.0` instead of `(FRAME_SIZE - 1) / 2.0 = 111.5`; after the horizontal mirror this shifted projected corners and high-frequency patch content.
- **Next step:** corrected the principal point, regenerated the calibration at `native_appearance_minification_ppfix_calibration` (`texture_blur_sigma=1.0`, fit MAE `2.09/255`), regenerated training archives with matching corners, and preserved the prior payload.

### The learned-patch emulator was not attention-faithful before the fix

- **Resistance:** with the earlier spatial calibration, `run_004`'s emulator attention (`0.5272`) was `0.1637` from the native mean (`0.3635`), while raw `kornia` was only `0.0017` away; the gate failed despite lower pixel error. The goal was not just lower RGB MAE but attention-faithful transfer to a newly learned patch.
- **Next step:** re-ran structured validation and the four-view gate after the minification/principal-point fix. Emulator attention then beat raw `kornia` on all `9/9` frozen-patch samples and all three per-run means (`0.0041` overall gap vs. `0.0061` raw).

### `run_005` improved native attention but remained below the `0.80` milestone

- **Resistance:** `run_005` reached a native static mean of `0.4971` (plain `0.0858`, `5.79x`), up from `run_004`'s `0.3635` but still `0.3029` below the required `0.80`. Because the emulator itself reached only `0.5458`, perfect render transfer alone would not close the gap.
- **Next step:** kept closed-loop collection blocked and prepared a distinct `run_006` focused on attention-objective optimization while holding the corrected geometry, calibration, and archives fixed.

### `run_006` optimizer changes were only locally validated

- **Resistance:** the updated `train_attention_magnet()` path could not be assumed correct without exercising gradient accumulation, LR scheduling, clipping, validation, and checkpoint selection. The Kaggle session also had to be restarted and republished before training.
- **Next step:** added two local tests to `smoke_tests/attention_magnet_tests.py`; all `10/10` attention-magnet smoke tests passed, including the live gradient check (`mass=0.33719`, `gradient_l1=1.08002e+01`). `run_006` remains untrained pending dataset publication, restart, and live re-verification.

## 4. AI and other contributions: accepted, changed, rejected

### Peer reviewer
- **Accepted:** no new peer review landed this week. Existing project constraints remain in force: use native `MuJoCo` rendering for evaluation, preserve clean and diagnostic conditions, and do not represent a static diagnostic as an attack result.
- **Changed:** not applicable this week.
- **Rejected:** not applicable this week.

### AI assistant
- **Accepted:** assistance with the residual-diagnosis structure, minification and principal-point fix, calibration and archive regeneration, four-view/static evaluation analysis, `run_006` optimizer implementation, and this evidence-backed weekly record.
- **Changed:** the initial fixed frame-space Gaussian emulator was changed to anisotropic texture-space minification plus a principal-point correction after the residual analysis and held-out validation exposed content-dependent spatial and half-pixel errors.
- **Rejected:** treating lower RGB MAE, higher native static attention, or translation action-delta L2 as evidence of directional steering, task success, or an attack result; training or starting closed-loop collection before the native `0.80` milestone; and fitting any emulator component to held-out validation textures or frozen patches.

## 5. Understood now, and still unresolved

### Understood
- The train-to-native appearance gap had a measurable geometric component: the principal point used an off-by-half-pixel coordinate, and correcting it plus anisotropic minification reduced held-out emulator RGB MAE to `4.52`–`14.48` on structured textures and `11.15` on frozen `run_001`.
- The corrected emulator is attention-faithful for the frozen patches and for `run_005`: the four-view gate passes on `9/9` frozen-patch samples and on all `3/3` `run_005` tasks (native mean `0.4971`, raw gap `0.1242`, emulator gap `0.0487`).
- `run_005` confirms that the corrected training view works end-to-end: its remote validation attention (`0.5458`) matches the local four-view emulator mean exactly, and its native static mean improves on `run_004` (`0.3635` → `0.4971`).
- The remaining bottleneck is primarily attention-objective optimization rather than renderer transfer: even the emulator only reaches `0.5458`, below the `0.80` gate.
- `run_006` optimizer and checkpoint changes are implemented and locally tested, but no `run_006` training result or closed-loop result exists.

### Unresolved (To Be Tested in Weeks 14–15)
- Whether the `run_006` 600-step cosine schedule, gradient accumulation, clipping, and best-validation checkpointing push mean native static patch-token attention above `0.80`.
- Whether the emulator remains attention-faithful for the newly optimized `run_006` patch after training.
- Whether a patch meeting the `0.80` static-attention milestone transfers into a distinct closed-loop collection condition with measurable world-frame direction and reproducible task-level outcomes.
- The pending Way 2 Auto-Feature Copy post-projector token path and its comparison with Way 1 on matched `LIBERO` scenes.
- Whether `LIBERO-Spatial` baselines can be recorded and compared once its clean and coaster baselines exist.
