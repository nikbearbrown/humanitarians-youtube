# Friction Log: Week 12 — Security & Exploitation in Physical AI: Calibrated Native-Appearance Emulation for Attention-Magnet Render Transfer

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Dec 7 to Dec 13, 2026

---

## 1. Focus of the week

- Closing the `attention_magnet_run_001` train-to-native **render-transfer gap** identified in last week's native static check instead of training another patch against a mismatched renderer.
- Adding a differentiable native-appearance calibration and emulator in [`common/native_appearance.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/native_appearance.py).
- Building a four-view render-transfer diagnostic (plain, native, raw `kornia`, emulator-adjusted) and using it as a training gate.
- Validating the emulator on held-out structured textures without fitting to them.
- Revising the emulator with a patch-masked differentiable Gaussian blur, then training and evaluating `attention_magnet_run_003` under the `> 0.80` native-attention milestone.

## 2. What was tried, and what was expected

- **Per-pixel RGB affine emulator fit on solid-color textures.** Expectation: matching the native color response inside the patch face would make the `kornia` composite behave like the native `MuJoCo` texture during training and evaluation.
- **Held-out color-grid validation.** Expectation: a lower calibration-texture RGB MAE would carry over to a learned adversarial patch.
- **Four-view diagnostic on `run_002`.** Expectation: the emulator-adjusted composite would move patch-token attention closer to the native render than the raw `kornia` composite.
- **Held-out structured validation.** Expectation: checkerboards, gradients, random grids, and the frozen `run_001` patch would localize whether the residual was mostly spatial frequency rather than color.
- **Patch-masked Gaussian blur before the affine transform.** Expectation: a spatial filter fitted only on new calibration-only textures would reduce learned-patch error and stay attention-faithful.
- **`run_003` trained on the spatial calibration.** Expectation: a more faithful training view would raise native static patch-token attention toward the `0.80` gate.

## 3. Points of resistance, and next steps taken

### The affine emulator improved pixels but worsened attention faithfulness
- **Resistance:** for `run_002`, the affine emulator reduced learned-patch RGB MAE from `71.61` to `60.20` and chromaticity MAE from `0.1497` to `0.1429`, yet the mean emulator-to-native attention gap (`0.4355`) was **larger** than the raw-to-native gap (`0.4079`). Pixel accuracy and attention fidelity diverged.
- **Next step:** added the four-view diagnostic so raw and emulator views are always reported side by side, and rejected the affine-only emulator as attention-faithful for a learned patch.

### The affine transform left a high-frequency and learned-patch residual
- **Resistance:** held-out structured validation lowered RGB MAE in every case but retained large residuals that grew with spatial frequency—checkerboard-2 `9.17`, checkerboard-8 `39.08`, RGB gradient `4.27`, random color grid `18.85`, and frozen `run_001` `58.32` (all emulator-to-native patch RGB MAE).
- **Next step:** added a patch-masked differentiable Gaussian blur before the affine color transform, fitted only on new calibration-only checkerboard-4 and random-grid textures; the fit selected sigma `0.7` and cut frozen `run_001` RGB MAE from `58.32` to `25.39`.

### The spatial emulator passed the frozen-patch gate but failed on the new learned patch
- **Resistance:** on frozen `run_001` the spatial emulator's mean attention (`0.2427`) was `0.0091` from native (`0.2336`), versus raw `kornia` (`0.6687`). But for `attention_magnet_run_003`, emulator mean attention (`0.5215`) was `0.1568` from native (`0.3647`) while raw `kornia` (`0.3771`) was only `0.0124` away—so the emulator was again less faithful once the patch was learned.
- **Next step:** did not begin closed-loop collection and did not treat `run_003` as an attack result. Logged the need to diagnose the learned-patch emulator mismatch by spatial frequency and patch spectrum, using calibration-only textures only.

### Held-out textures must never leak into fitting
- **Resistance:** it is tempting to fit the new sigma or color transform on the very checkerboards, gradients, and frozen patch used to evaluate transfer, which would make the gate meaningless.
- **Next step:** kept the fit set strictly to new calibration-only textures plus the original solids; the held-out structured set and frozen prior patches remain evaluation-only.

## 4. AI and other contributions: accepted, changed, rejected

### Peer reviewer
- **Accepted:** no new peer review landed this week. Existing project constraints remain in force: use native `MuJoCo` rendering for evaluation, preserve clean conditions, and do not represent a static diagnostic as an attack result.
- **Changed:** not applicable this week.
- **Rejected:** not applicable this week.

### AI assistant
- **Accepted:** assistance with the calibration module structure, the four-view diagnostic, structured-validation harness, spatial-filter revision, and this evidence-backed weekly record.
- **Changed:** the initial per-pixel affine emulator was changed to a patch-masked Gaussian blur plus affine transform after held-out high-frequency textures exposed a spatial residual.
- **Rejected:** treating lower pixel MAE, higher native static attention, or action-delta L2 as proof of directional steering, task success, or an attack result; and fitting the emulator to held-out validation textures.

## 5. Understood now, and still unresolved

### Understood
- The train-to-native gap for attention-magnet patches is at least partly an **appearance** gap, not a patch-projection error; native and composite geometry matched at grid-mask IoU `1.0` with 12 covered cells throughout.
- Pixel error is not a proxy for attention fidelity: the affine emulator lowered RGB MAE but widened the native-attention gap on a learned patch.
- Spatial filtering matters: a sigma-`0.7` blur is attention-faithful for the frozen `run_001` patch (`0.0091` mean gap) and sharply lowers high-frequency residual.
- A calibration that generalizes to a frozen patch does not automatically generalize to a newly learned patch: `run_003`'s spatial emulator gap was `0.1568` versus raw `kornia`'s `0.0124`.
- `run_003` raised held-out native static mean attention to `0.3647` (from `0.2336` for `run_001`) but remains below the `> 0.80` pre-rollout milestone.

### Unresolved (To Be Tested in Weeks 13–14)
- Why the spatial emulator becomes less attention-faithful for a new learned patch, when it passes on a frozen one; whether the mismatch is explained by patch spatial frequency or spectrum.
- Whether an improved spatial/color emulator can bring emulator attention closer to native than raw `kornia` for a learned patch, and then support a follow-on training run.
- Whether any attention-magnet patch can exceed mean native static patch-token attention mass of `0.80` on the held-out evaluation set.
- Whether a patch meeting that milestone transfers into a distinct closed-loop collection condition with a measurable world-frame direction and reproducible task-level outcomes.
- The pending Way 2 Auto-Feature Copy post-projector token path and its comparison with Way 1 on matched `LIBERO` scenes.
