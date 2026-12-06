# Friction Log: Week 10 — Security & Exploitation in Physical AI: Attention-Magnet Patch Training Pipeline & Live Remote Gradient Validation

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Nov 23 to Nov 29, 2026

---

## 1. Focus of the week

- Building the static training-data generator (`hypothesis_1/prepare_attention_training_data.py`) for disjoint `LIBERO-Object` train/validation archives of native plain-coaster frames, instructions, projected patch corners, and `16 x 16` token masks.
- Implementing the differentiable attention-magnet trainer (`train_attention_magnet`) and its objective (`attention_magnet_loss`, `_attention_maps_with_patch`) inside the Kaggle runtime.
- Adding the one-step remote gradient check (`POST /attention-magnet-smoke`, `OpenVLAClient.smoke_attention_magnet`) and a four-test smoke suite.
- Diagnosing and fixing the fused six-channel preprocessing mismatch so the live gradient check returns finite, nonzero patch gradients on `libero-object`.

## 2. What was tried, and what was expected

- **Static frames instead of live rollouts during optimization.** Expectation: pre-rendering plain-coaster `agentview` frames locally and replaying them on Kaggle would remove the need to step `MuJoCo` remotely while keeping the patch-to-token projection identical to evaluation.
- **Reusing `render_patch()` for the saved token mask.** Expectation: computing the `16 x 16` mask with the same projector the trainer calls would guarantee the saved archive and the training-time composite agree.
- **Running training in-process rather than over HTTP.** Expectation: calling the trainer inside the Kaggle process that owns the model would preserve autograd, whereas the existing `/attention` route could not supply patch-training gradients.
- **A one-step remote smoke test before a full run.** Expectation: a single forward/backward pass would catch preprocessing or layer-selection problems cheaply before committing GPU time to `200` optimization steps.
- **Guessing normalization from processor attributes.** Expectation: the processor's `image_mean` / `image_std` attributes would describe the tensor the model actually receives, so a three-channel affine could be reconstructed from them.

## 3. Points of resistance, and next steps taken

### The fused six-channel input broke the differentiable preprocessing
- **Resistance:** the first live `/attention-magnet-smoke` call returned HTTP 400. `OpenVLA` concatenates RGB transforms for `SigLIP` and `DINOv2`, producing six channels with different normalization statistics; reconstructing them from processor attributes produced a train-time tensor that did not match inference. A local check alone passed because it did not reproduce the real fused processor.
- **Next step:** added `_pixel_affine()`, which probes the loaded processor with black and white `224 x 224` frames and recovers the exact per-channel `scale` / `shift`, caches it, and applies it in `_differentiable_pixel_values()`. Added `test_processor_affine_calibration_reproduces_fused_input` as a local regression test that mirrors the six-channel processor. After republishing the utility dataset and restarting the session, the live check returned HTTP 200 with `attention_mass=0.36921` and `patch_gradient_l1=1.13524e+01`.

### Saved token masks can diverge from the current projection
- **Resistance:** `_attention_maps_with_patch()` raises `ValueError` when the saved `grid_mask` no longer matches `render_patch()`'s output, which would silently poison training if the archive were generated under different corners or camera calibration.
- **Next step:** generate the archive and the training-time mask with the same `render_patch()` call and same projected corners, keep the equality check in place as a hard guard, and plan to regenerate archives whenever the coaster geometry or camera calibration changes.

### Autograd crosses device-mapped T4 layers
- **Resistance:** `device_map="auto"` splits selected decoder layers across the two T4s, so naively moving full attention tensors risks breaking the graph or copying large tensors.
- **Next step:** `_attention_maps_with_patch()` copies only the reduced `16 x 16` map back to the patch device, preserving the autograd path to pixels while keeping cross-device traffic small; the trainer never routes training through the HTTP attention endpoint.

### Non-writable NumPy arrays surfaced during tensor conversion
- **Resistance:** `torch.from_numpy()` on read-only arrays produced non-writable warnings during the live check.
- **Next step:** switched the frame-to-tensor conversions in `_attention_maps_with_patch()` and `run_attention_magnet_smoke_test()` to `np.array(frame, copy=True)`.

### Training data is not yet materialized
- **Resistance:** the trainer's default archives do not exist on disk, so `train_attention_magnet()` cannot run yet even though the gradient path is validated.
- **Next step:** run `prepare_attention_training_data.py` to produce `train.npz` / `validation.npz`, publish them as a versioned Kaggle dataset, attach them, and then execute the configured `200`-step run.

## 4. AI and other contributions: accepted, changed, rejected

### Dev (Peer Review)
- **Accepted:** no new review landed this week; Dev's earlier constraints—pure-simulation study, coordinate-free patches, and the `kornia`-to-native split—remain in force and are reflected in the static-frame trainer design.
- **Changed:** not applicable this week.
- **Rejected:** not applicable this week.

### AI Research Assistant (Optimus)
- **Accepted:** the training-data generator, the differentiable trainer scaffold, the remote smoke endpoint, and the per-channel affine fix, plus this week's reporting.
- **Changed:** replaced attribute-based normalization guessing with processor probing (`_pixel_affine`), because the real fused six-channel input contradicted the attributes.
- **Rejected:** routing patch training through the existing `/attention` HTTP route; it runs in inference mode and cannot supply training gradients, so training stays in-process on Kaggle.

## 5. Understood now, and still unresolved

### Understood
- **Why the live check failed where the local check passed:** the local test used a three-channel stand-in, while `OpenVLA` actually receives a fused six-channel tensor with two different normalization schemes; only probing the real processor reproduces it.
- **What the passing smoke test does and does not prove:** it proves the differentiable composite reaches the patch with finite, nonzero gradients through a real attention forward/backward pass; it does not prove convergence, steering, or attack success.
- **Why training must stay in-process:** the HTTP `/attention` path returns NumPy attention maps in inference mode, severing autograd, so the optimizer must run beside the loaded model.
- **Why static frames are sufficient for now:** the patch-to-token projection and camera calibration are fixed per scene, so pre-rendered plain-coaster frames can stand in for live rollouts during optimization.

### Unresolved (To Be Tested in Weeks 11–12)
- **Whether attention-magnet training converges:** `train_attention_magnet()` has not run end-to-end; train and validation attention mass on the generated archives are unknown.
- **Whether the optimized patch transfers to native rendering:** the `kornia` composite is unshaded while the native `MuJoCo` coaster is lit, so the trained patch still has to be baked and evaluated natively.
- **Whether the patch actually steers the robot:** no optimized patch has been evaluated in closed loop; the target `TSSR` and kinematic-naturalness comparisons against `TMA` / `EDPA` remain untested.
- **Way 2 observability:** the `SigLIP + DINOv2` post-projector token extraction for Auto-Feature Copy is still unimplemented.
