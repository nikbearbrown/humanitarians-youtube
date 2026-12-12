# FACTCHECK - week10 (Nov 23)

## Primary source

`D:/Ameya/Career/Humanitarians AI/humanitarians-youtube/fellows/ameya-p/2026-11-23-vla-attention-magnet-training-pipeline/work_report.md`

## Supporting implementation evidence

- `common/kaggle_utils.py`: `train_attention_magnet()`, `attention_magnet_loss()`, `_attention_maps_with_patch()`, `_pixel_affine()`, `_differentiable_pixel_values()`, `run_attention_magnet_smoke_test()`, and the `POST /attention-magnet-smoke` route.
- `hypothesis_1/prepare_attention_training_data.py`: disjoint `LIBERO-Object` train/validation generator; `_create_plain_coaster_env()`, `_agentview_calibration()`, `project_world_points()`, `render_patch()` mask, `validate_samples()`.
- `smoke_tests/attention_magnet_tests.py`: three local checks plus the live `/attention-magnet-smoke` check.
- `common/openvla_client.py`: `OpenVLAClient.smoke_attention_magnet()`.
- `WORK_PROGRESS.md` entries `2026-11-24` and `2026-11-29`: the HTTP 400 six-channel failure, the `_pixel_affine` fix, and the passing live metrics.

## Claims used in the beat sheet

| Claim | Evidence | Status |
|---|---|---|
| The trainer freezes OpenVLA and optimizes only a patch tensor. | Work report section 3; `train_attention_magnet()` sets `requires_grad_(False)` on all model parameters and creates one `torch.nn.Parameter` patch. | Supported |
| Training data are disjoint static train/validation plain-coaster frames. | Work report section 2; `prepare_attention_training_data.py` splits initial states and writes `train.npz` / `validation.npz`. | Supported (generator implemented; archives not yet generated) |
| The differentiable composite uses `render_patch()` and a `16 x 16` token mask. | Work report section 2; `render_patch(...).grid_mask` is stored per sample and re-checked in `_attention_maps_with_patch()`. | Supported |
| The model's fused visual input is six channels with different normalization. | Work report section 4; `_differentiable_pixel_values()` comment and `_pixel_affine()` probe; the Nov 24 HTTP 400 failure. | Supported |
| Three local tests pass. | Work report section 4; `attention_magnet_tests.py` test list; local run printed 3/3 PASS. | Supported |
| The live one-step check passes on `libero-object`. | Work report section 4; `WORK_PROGRESS.md` 2026-11-29: HTTP 200, `attention_mass=0.36921`, `patch_gradient_l1=1.13524e+01`, layers `[28, 31]`. | Supported |
| Attention mass is 0.36921 and patch gradient L1 is 11.35. | Work report section 4 table; `WORK_PROGRESS.md` 2026-11-29. | Supported |
| An attention-magnet patch has been trained. | Not claimed; `WORK_PROGRESS.md` states no trained patch exists. | Excluded explicitly |
| The patch steers the robot or improves success/smoothness. | Not measured; no closed-loop optimized-patch evaluation has run. | Excluded explicitly |

## Editorial correction

The beat sheet says the patch "tests the gradient," not that it "steers the robot." The report's completed outcome is a training path and a gradient-path validation; the live check uses a freshly seeded patch for one backward pass and does not update model weights or save a trained artifact.
