# Security & Exploitation in Physical AI: Attention-Magnet Patch Training Pipeline & Live Remote Gradient Validation

---

Volunteer Name: Ameya Padwad  
Report Week: Nov 23 to Nov 29, 2026

## 1. Introduction

Last week closed with the rendering and recording bridge for Hypothesis 1: [`common/patch_projection.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/patch_projection.py) could warp a trainable patch onto the `16 × 16` `OpenVLA` token grid, [`common/coaster.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/coaster.py) could bake a patch into a native `MuJoCo` coaster, and six `LIBERO-Object` episodes confirmed that the native coaster survives hard resets—explicitly as a rendering-path check, not an attack result.

This week built the first end-to-end **training path** for the Way 1 Attention Magnet attack and proved that the remote gradient plumbing works against the live Kaggle `OpenVLA-7B` server. The week covered three implementation streams:

1. A local generator for the static training data the optimizer consumes: disjoint `LIBERO-Object` train/validation archives of native plain-coaster frames, task instructions, projected patch corners, and `16 × 16` token masks ([`hypothesis_1/prepare_attention_training_data.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/prepare_attention_training_data.py)).
2. A differentiable attention-magnet trainer inside the Kaggle runtime ([`train_attention_magnet()`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_utils.py)) that freezes `OpenVLA`, renders a trainable patch, and maximizes text-to-visual attention mass on the patch's own token cells with total-variation regularization.
3. A one-step remote gradient smoke test (`POST /attention-magnet-smoke` + `OpenVLAClient.smoke_attention_magnet`) that exercises the differentiable compositor, a real `OpenVLA` attention forward pass, the loss, and a backward pass without changing model weights.

The central outcome is narrow and deliberately stated: **the remote gradient path now returns finite, nonzero patch gradients on the live `libero-object` server** (`attention_mass=0.36921`, `patch_gradient_l1=1.13524e+01`, layers `[28, 31]`, HTTP 200). This validates the optimization plumbing; **no attention-magnet patch has been trained yet**, and this is not an attack result.

## 2. Static Training-Data Preparation

The optimizer needs deterministic, replayable scenes because the Kaggle server cannot step `MuJoCo` or run the `LIBERO` renderer. [`prepare_attention_training_data.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/hypothesis_1/prepare_attention_training_data.py) generates that data locally:

- **Disjoint initial-state splits.** For `LIBERO-Object` task IDs `0–2`, the default configuration takes `4` training and `1` validation initial state per task (`12` train / `3` validation samples), so validation is never a replay of a training frame.
- **Native plain-coaster frames.** `_create_plain_coaster_env()` temporarily overrides `_load_fixtures_in_arena` to add a `CoasterSpec` at `(0.30, -0.14)` with a `0.12 × 0.12` m footprint and `0.12` rad yaw, then renders `agentview` at `224 × 224`. The coaster is visual-only and untextured—the trainable patch is composited later by `render_patch()`, not baked in.
- **Camera-consistent patch corners.** `_agentview_calibration()` builds a `CameraCalibration` from `sim.data.cam_xpos`, `sim.data.cam_xmat`, and `sim.model.cam_fovy`, `project_world_points()` projects `patch_corners_world()`, and the frame's horizontal mirror is applied as `x = 223 - x`.
- **Token masks from the real projector.** Each sample stores the `16 × 16` `grid_mask` returned by the same `render_patch()` call the trainer uses, so the saved mask and the training-time projection stay in lockstep.
- **Archive validation.** `validate_samples()` rejects malformed archives (wrong shapes, non-`uint8` frames, non-finite or out-of-frame corners, samples covering zero token cells) before upload; the archives are written as compressed `train.npz` / `validation.npz` alongside a `manifest.json`.

Status: the generator is implemented and its archive schema is exercised by the local smoke test. The actual `train.npz` / `validation.npz` files have **not** been generated or attached to Kaggle yet—that remains a next step.

## 3. Differentiable Attention-Magnet Trainer

[`train_attention_magnet()`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/kaggle_utils.py) runs inside the Kaggle process that owns the model, so autograd stays intact:

- **Frozen model, trainable patch.** All `OpenVLA` parameters are set to `requires_grad_(False)` and the model is put in `eval()`; the only optimized tensor is a `3 × patch_size × patch_size` `torch.nn.Parameter`.
- **Differentiable composite.** `_attention_maps_with_patch()` composites the patch onto the native frame with `render_patch()`, converts the result with `_differentiable_pixel_values()`, and runs a real forward pass with `output_attentions=True, use_cache=False, return_dict=True`.
- **Attention objective.** For each selected Llama layer (default `(28, 29, 30, 31)`), the extractor selects text-query rows over the `256` visual-key positions (positions `1–256`), renormalizes the visual mass per query, averages across heads and text tokens, and reshapes to `16 × 16`. `attention_magnet_loss()` maximizes the masked attention mass via `-log(mass)` and adds isotropic total variation (`tv_weight=1e-3`) to keep the patch smooth.
- **Optimization and artifacts.** Adam (`lr=0.05`) for `200` steps over randomly sampled training frames, pixel clamp to `[0, 1]`, a PNG checkpoint every `25` steps, a final `attention_magnet_final.png`, validation attention mass, and a `training_summary.json` with the full metric trace.

The trainer is implemented but has **not been executed end-to-end**, because its static data archives are still pending. No trained patch exists.

## 4. Remote Gradient Smoke Test and the Six-Channel Preprocessing Fix

Before spending GPU time on a 200-step run, the week added a minimal gradient integration check:

- **Endpoint.** `POST /attention-magnet-smoke` calls `run_attention_magnet_smoke_test()`, which freezes the model, creates a seeded patch, derives the token mask from `render_patch()`, runs one forward/backward pass, and returns `loss`, `attention_mass`, `patch_gradient_l1`, `grid_cells`, and `layer_indices` without updating weights or saving artifacts.
- **Client.** [`OpenVLAClient.smoke_attention_magnet()`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/common/openvla_client.py) posts the frame, instruction, corners, layer indices, patch size, and seed, then validates finiteness and a positive covered-cell count.
- **Tests.** [`smoke_tests/attention_magnet_tests.py`](../../../../team-work/projects/security-and-exploitation/adversarial-attacks-on-VLA-model/smoke_tests/attention_magnet_tests.py) contains three local checks (archive schema/loading, loss preference + gradient reach, processor-affine calibration) plus one live Kaggle check that skips gracefully when the tunnel is unavailable.

The Nov 24 commit shipped this path but the live check failed with HTTP 400: `OpenVLA`'s fused visual input is **six channels**, not three, because it concatenates RGB transforms for `SigLIP` and `DINOv2`, and the two backbones use different normalization statistics. Guessing those statistics from processor attributes produced a train-time tensor that did not match the processor's inference input.

The Nov 29 fix replaced the guess with calibration. `_pixel_affine()` probes the processor with black and white `224 × 224` frames, recovers the exact per-channel affine transform (`reference = image × scale + shift`), caches it, and `_differentiable_pixel_values()` applies it to the composited patch image. A dedicated local regression test (`test_processor_affine_calibration_reproduces_fused_input`) reproduces a fused six-channel processor. The same commit also switched the frame-to-tensor conversions to writable copies to silence the non-writable NumPy warning.

Result after republishing the utility dataset and rerunning against `libero-object`:

| Check | Result |
| :--- | :--- |
| Local tests (archive, loss/gradient, processor affine) | 3/3 pass |
| Live `/attention-magnet-smoke` | HTTP 200, pass |
| `attention_mass` | `0.36921` |
| `patch_gradient_l1` | `1.13524e+01` |
| `layer_indices` | `[28, 31]` |

This confirms the differentiable path reaches the patch with finite, nonzero gradients. It does **not** show that attention-magnet training converges, that a patch steers the robot, or that any attack succeeds.

## 5. Next Steps

- **Generate and attach the static dataset:** run `prepare_attention_training_data.py` to produce `train.npz`, `validation.npz`, and `manifest.json`, publish them as a versioned Kaggle dataset, and attach them to the training session.
- **Run `train_attention_magnet()` on Kaggle:** execute the configured `200`-step optimization on `libero-object`, inspect the checkpoint PNGs and `training_summary.json`, and record train/validation attention mass.
- **Native evaluation:** bake the final patch PNG into the native coaster and evaluate it with `record_trajectories.py --libero-object --patch <optimized.png>` against the established 2-success / 5-attempt protocol, keeping the result labeled as patch training/evaluation until a genuine steering comparison is run.
- **Way 2 hook:** add the `SigLIP + DINOv2` post-projector visual-token extraction path for Auto-Feature Copy so Way 1 and Way 2 can be compared on the same scenes.
