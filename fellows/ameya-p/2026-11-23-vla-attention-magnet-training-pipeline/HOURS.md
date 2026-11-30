# Weekly Hours: Week 10 — Security & Exploitation in Physical AI: Attention-Magnet Patch Training Pipeline & Live Remote Gradient Validation

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Nov 23 to Nov 29, 2026  
**Total Hours:** 21.5 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Static Training-Data Preparation (`hypothesis_1/prepare_attention_training_data.py`)** | Building the disjoint `LIBERO-Object` train/validation generator: `_create_plain_coaster_env()` fixture override, `_agentview_calibration()` from `cam_xpos`/`cam_xmat`/`cam_fovy`, `project_world_points()` + horizontal-mirror corners, `render_patch()`-derived `16 x 16` masks, `validate_samples()` archive checks, and `train.npz` / `validation.npz` / `manifest.json` output | 4.0 |
| **Differentiable Attention-Magnet Trainer (`train_attention_magnet`, `attention_magnet_loss`, `_attention_maps_with_patch`)** | Freezing `OpenVLA`, optimizing a `torch.nn.Parameter` patch through `render_patch()`, extracting selected-layer text-to-visual attention (`256` visual keys, `16 x 16` grid), maximizing masked attention mass with total-variation regularization, Adam (`lr=0.05`, `200` steps), checkpoints, validation mass, and `training_summary.json` | 5.5 |
| **Remote Gradient Smoke Endpoint & Client (`POST /attention-magnet-smoke`, `OpenVLAClient.smoke_attention_magnet`)** | Implementing the one-step differentiable compositor + attention forward + loss + backward route without weight updates, and the client that posts the frame, instruction, corners, layers, patch size, and seed and validates finite metrics | 3.0 |
| **Six-Channel Preprocessing Fix (`_pixel_affine`, `_differentiable_pixel_values`)** | Diagnosing the fused `SigLIP + DINOv2` six-channel normalization mismatch behind the HTTP 400; recovering the processor's per-channel affine transform by probing black/white frames, caching it, applying it to composited pixels, and switching frame conversions to writable copies | 3.5 |
| **Attention-Magnet Smoke Tests (`smoke_tests/attention_magnet_tests.py`)** | Three local checks (archive schema/loading, loss preference + gradient reach, processor-affine calibration) plus the live `/attention-magnet-smoke` check; rerunning against the `libero-object` server after republishing the utility dataset | 2.5 |
| **Documentation & Work Logging** | Updating `README.md` and `WORK_PROGRESS.md` for the training path and fix; authoring `work_report.md`, `FRICTIONAL.md`, and `HOURS.md` | 2.0 |
| **Meetings** | Weekly Humanitarians AI fellow meeting and coordination on the shared Kaggle training workflow | 1.0 |
| **Total** | | **21.5** |
