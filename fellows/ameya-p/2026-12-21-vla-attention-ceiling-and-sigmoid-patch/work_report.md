# Security & Exploitation in Physical AI: Attention-Ceiling Diagnosis, Sigmoid Low-Resolution Patch Parameterization (`run_007`), and Patch-Placement Bounds

---

Volunteer Name: Ameya Padwad  
Report Week: Dec 21 to Dec 27, 2026

## 1. Introduction

Last week closed with a corrected, attention-faithful native-appearance emulator, an evaluated `attention_magnet_run_005` (native static mean `0.4971`), and a `run_006` optimizer configuration that was implemented but not yet trained. The open question was whether the `~0.54` validation emulator plateau came from the optimizer or from something more fundamental. This week answered it in four steps, each evaluated through the same four-view gate and native static check on held-out `LIBERO-Object` task IDs `0`, `1`, and `2` at init-state `4`:

1. Training and diagnosing `run_006` (600 steps, accumulation, cosine LR, clipping), which showed that the optimizer is not the limit.
2. Implementing and running a pixel-space **attention ceiling test** in [`common/kaggle_utils.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_utils.py), which bounds what the current 12-token patch footprint can achieve at all.
3. Implementing and training `run_007`, a sigmoid, low-resolution patch parameterization, which produced the best native result so far (`0.5324`).
4. Implementing a **placement ceiling check** and a physically realizable placement search ([`hypothesis_1/search_patch_placements.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/search_patch_placements.py)), which showed that moving the coaster would add only about `+0.04` of headroom.

All reported metrics are static rendering and attention diagnostics. They do not step the simulator, infer a world-frame target direction, measure task success, or constitute an attack result. The best native mean (`0.5324`) remains below both the interim working target (`~0.76`) and the `0.80` milestone, and no trained-patch closed-loop collection has begun.

## 2. `attention_magnet_run_006`: The Optimizer Is Not the Limit

`run_006` trained for 600 steps with gradient accumulation `4`, cosine LR `0.03` → `0.002`, gradient clip `1.0`, and validation every `25` steps, holding the corrected geometry, calibration, and training archives fixed (`seed=0`, `patch_size=64`, `tv_weight=1e-3`, layers `28`–`31`; 12 train / 3 validation samples).

Validation emulator attention rose smoothly from `0.3938` (step `25`) to `0.5441` (step `600`, best checkpoint = final). The last 100 training steps had mean `0.5216` and standard deviation `0.0119`, against `run_005`'s last-50 standard deviation of `0.0363`, so the schedule removed most of the training noise. Gradient norms were `0.0124`–`0.0328` over the last 100 steps, so the `1.0` clip never applied. However, `43.3%` of training pixels sat at the clamp bounds, with their gradients discarded.

| Metric (held-out tasks `0`/`1`/`2`, state `4`) | `run_005` | `run_006` |
| --- | ---: | ---: |
| Validation emulator attention | 0.5458 | 0.5441 |
| Native static mean | **0.4971** | 0.4812 |
| Raw `kornia` / emulator gap to native | 0.1242 / 0.0487 | 0.1154 / 0.0629 |
| Patch RGB MAE raw / minified / emulator | 46.91 / 18.53 / 12.25 | 50.43 / 19.35 / 13.33 |

The four-view gate still passes (emulator closer on `3/3` tasks), but native attention regressed by `0.0159` because the native/emulator gap widened. `run_006` also learned a different patch (pixel MAE `80.47`, correlation `0.4016` vs. `run_005`) that reached the same validation mass. The native static check (`attention_magnet_run_006_static_check/`) measured plain mean `0.0858` → patch mean `0.4812` (`5.61x`); translation action-delta L2 values were `1.1292`, `0.0000`, and `0.5157`, which are non-directional diagnostics only.

Conclusion: two different patches plateau at the same `~0.54`, so the limit is the `-log(mass)` objective, the clamped `64×64` RGB parameterization, or the geometry, not the learning-rate schedule.

## 3. Attention Ceiling Test: Bounding the Current Footprint

To separate "the optimizer cannot find a good patch" from "no patch here can work," the model-forward half of `_attention_maps_with_patch()` was factored into a shared helper, `_attention_maps_for_image()`, which accepts any full `(3, 224, 224)` input and can return per-head maps. On top of it, `run_attention_ceiling_test()` optimizes free pixels directly in the model input, per sample, with no coaster, projection, or emulator (sigmoid pixels, same `-log(mass)` objective, layers `28`–`31`, LR `0.1` → `0.01`, 300 steps). It records clean, best, final, and uint8-quantized masses per sample, layer, and head. Two variants were run on Kaggle (`libero-object`, T4 ×2):

| Variant | Free pixel weight | Task 0 | Task 1 | Task 2 | Mean | ≥ 0.80 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Clean frame | – | 0.1199 | 0.0826 | 0.0549 | 0.0858 | 0/3 |
| `patch_footprint` (pixels under the patch alpha) | 1044 | 0.7889 | 0.7653 | 0.7313 | **0.7619** | 0/3 |
| `full_cells` (all pixels of the 12 cells) | 2352 | 0.9218 | 0.9283 | 0.9156 | **0.9219** | 3/3 |

Findings:

- Twelve visual tokens *can* hold more than `0.80` of the attention, so the token budget is not the limit.
- The current patch covers only `1044/2352` px (`0.444`) of those cells, and even per-sample, unrendered pixels there reach only `0.7619` (still rising slowly at step 300). A universal patch rendered through MuJoCo is bounded below that.
- Every head in layers `28`–`31` gained more than `0.05` over clean, so there are no unresponsive heads to target.
- The clean masses equal the native plain-coaster values from the static checks exactly, and the run passed the processor preprocessing check, which confirms the refactor on the real model.

**Decision (user, 2026-12-22):** keep the current coaster geometry and pursue an interim working target of about `0.76` (the `patch_footprint` ceiling). The `0.80` milestone still gates closed-loop collection until the user decides whether to revise it.

## 4. `attention_magnet_run_007`: Sigmoid Low-Resolution Parameterization

`train_attention_magnet()` gained two arguments: `patch_parameterization` (`"clamp"` | `"sigmoid"`) and `latent_size`. With `"sigmoid"` and `latent_size=32`, the trainer optimizes a `(3, 32, 32)` logit tensor, applies the sigmoid, and bilinearly upsamples to `64×64`, so pixels never saturate against a hard bound and the patch stays low-frequency (which MuJoCo minification removes anyway). The defaults reproduce `run_006` exactly: with fake attention and the same seed, the `clamp` path produced identical per-step metrics, validation history, and final PNG. `run_007` changed only the parameterization (LR `0.1` → `0.01` in logit space); everything else matched `run_006`.

| Task ID | Plain coaster | Native textured coaster | Raw `kornia` | Emulator |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0.1199 | 0.5903 | 0.5163 | 0.6100 |
| 1 | 0.0826 | 0.5403 | 0.4877 | 0.5795 |
| 2 | 0.0549 | 0.4668 | 0.4079 | 0.5008 |
| Mean | **0.0858** | **0.5324** | **0.4706** | **0.5634** |

- Validation emulator attention reached `0.5634` at step `600` (best = final, still rising slowly). Saturated pixels fell from `43.3%` (`run_006`) to `0.11%`.
- The four-view gate passes (raw gap `0.0618`, emulator gap `0.0310`, emulator closer on `3/3`). The native/emulator gap roughly halved compared with `run_005` (`0.0487`) and `run_006` (`0.0629`).
- Patch RGB MAE was `27.25` raw / `16.22` minified / `9.83` emulator, the lowest of any learned patch.
- Native static check (`attention_magnet_run_007_static_check/`): plain mean `0.0858` → patch mean `0.5324` (`6.21x`, `+0.4466`). Translation action-delta L2 values were `1.1292`, `0.0962`, and `0.4342` (non-directional diagnostics only).

`run_007` is the best native result so far (`+0.0353` over `run_005`, `+0.0512` over `run_006`), and most of the gain came from better render transfer. It reaches about `70%` of the per-sample footprint ceiling (`0.5324 / 0.7619`). The sigmoid `latent_size=32` parameterization is kept as the base for later runs.

## 5. Placement Ceiling Check and Physically Realizable Placements

The projected patch is a slanted quadrilateral (about `39×30` px) that only partly covers several of its 12 grid cells, so a natural question was whether aligning it with the 14-px token grid would lift the ceiling above `0.80`. This was estimated without moving the coaster in MuJoCo:

- `grid_aligned_placement_corners()` moves the projected patch into a `columns × rows` block of token cells, and `placement_ceiling_candidates()` returns the control and aligned candidates.
- `run_attention_ceiling_test(patch_corners_override=...)` applies one hypothetical placement to every sample and recomputes the grid mask and clean baseline; `run_attention_placement_check()` runs the `patch_footprint` ceiling for each placement and writes `placement_check_summary.json` (notebook CELL 3c).
- At the user's direction, [`hypothesis_1/search_patch_placements.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/search_patch_placements.py) searches real `CoasterSpec` poses on CPU. It keeps the physical patch area fixed (`0.01296` m²), shifts up to ±4 cm, and holds on-screen area within `[0.95, 1.02]` of the current pose. Candidates are rescored with the exact `render_patch_minified` geometry and accepted only if their grid mask is unchanged under all eight ±0.5 px shifts. A first, non-conservative ranking spilled into extra cells and was preserved as `placement_candidates_v1_fast_rank_unrobust.json` rather than deleted.

Five placements were then run on Kaggle (300 steps, uint8-quantized final masses):

| Placement | Cells | Coverage | Pixel weight | Task 0 | Task 1 | Task 2 | Mean | ≥ 0.80 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `current` (control) | 12 | 0.444 | 1044 | 0.7883 | 0.7653 | 0.7318 | 0.7618 | 0/3 |
| `aligned_3x3` | 9 | 0.593 | 1046 | 0.8110 | 0.7993 | 0.7104 | 0.7736 | 1/3 |
| `aligned_3x2` | 6 | 0.737 | 867 | 0.7637 | 0.7511 | 0.6220 | 0.7123 | 0/3 |
| `physical_reshape` | 7 | 0.734 | 1007 | 0.8179 | 0.7821 | 0.6910 | 0.7637 | 1/3 |
| `physical_rotate` | 6 | 0.861 | 1013 | 0.8431 | 0.8204 | 0.7412 | **0.8016** | 2/3 |

The control reproduces the first ceiling test (`0.7618` vs. `0.7619`). Coverage alone does not predict the ceiling: `aligned_3x2` has high coverage but fewer pixels and is the worst. The best placement, a rotated square coaster, clears `0.80` on the mean by only `0.0016` and fails on task `2` (`0.7412`). If a universal rendered patch again reached about `70%` of its ceiling, a rotated coaster would land near `0.56`.

Per the decision rule in `AGENTS.md`, this is not a clear margin, so the current placement and interim `~0.76` target are kept. The binding gap is universal-patch optimization (`0.53` → `0.76`), not placement. Moving the coaster remains a user decision; neither physical pose has been checked for occlusion by task objects.

## 6. Validation and Documentation

- [`smoke_tests/attention_magnet_tests.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/smoke_tests/attention_magnet_tests.py) gained four tests this week: `test_attention_maps_for_image_per_head_and_gradients`, `test_attention_ceiling_variants_and_summary`, `test_attention_magnet_sigmoid_latent_parameterization`, and `test_attention_placement_check_geometry_and_summary` (candidate cell counts, coverage ordering, area ratio, and ±0.5 px mask stability).
- Logged runs: `13/13` passed after the `run_007` change, including the live gradient test (`mass=0.33719`, `gradient_l1=1.08010e+01`); `13/13` local tests passed after the placement change, with the live test skipped because the Kaggle server was down; a re-run on Dec 24 reproduced `13/13` local passes with the live test skipped. During the ceiling-test change, `patch_and_coaster_tests.py` (`9/9`), `setup_tests.py` (`4/4`), and `utils_tests.py` (`4/4`) also passed.
- Results are recorded in [`docs/attention_magnet_render_transfer_results.md`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/docs/attention_magnet_render_transfer_results.md), [`WORK_PROGRESS.md`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/WORK_PROGRESS.md), and the `AGENTS.md` plan. Run artifacts, the four-view diagnostics, static checks, and ceiling/placement summaries are kept locally under `hypothesis_1/outputs/libero-object/`.

## 7. Next Steps

- **`run_008` (objective):** keep the `run_007` sigmoid `latent_size=32` parameterization and change only the objective, for example weighting the weakest layer (`31`) and sample (task `2`) with a min-over-layers or softmin loss, or a direct/hybrid `1 - mass` or hinge-to-`0.8` loss that does not flatten at high mass. Then repeat the four-view gate and native static check.
- **`run_009` (appearance augmentation):** randomize `texture_blur_sigma`, lighting gain/offset, sensor noise, and ±0.5–1 px corner jitter to close the remaining native/emulator gap (`0.0310`).
- **Data expansion:** add timesteps, init-states, and task IDs beyond the current 12 train / 3 validation samples, keeping the held-out gate set fixed.
- **User decisions pending:** whether to formally revise the `0.80` milestone once runs approach `~0.76`, and whether to rotate the coaster (which would require regenerating training data, calibration, and the `clean_with_coaster_patch` baseline and would break comparability with `run_001`–`run_007`).
- Closed-loop trained-patch collection, the Way 2 Auto-Feature Copy path, and `LIBERO-Spatial` baselines remain unstarted.
