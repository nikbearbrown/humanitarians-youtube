# Ameya P.

**Agreement end date (per Fellows roster):** February 15, 2027

**Role:** ML Engineer  
**Project:** RL Environment  
**GitHub:** [@AmeyaPadwad](https://github.com/AmeyaPadwad/)  
**Organization:** Humanitarians AI (Iacon Optimus Program)  
**Collaborative Project Repository:** [AmeyaPadwad/fine_tuner](https://github.com/AmeyaPadwad/fine_tuner)  
**Video Drive:** [RL_Environment_AmeyaPadwad](https://drive.google.com/drive/folders/1gH4FUFMF_hLI9aItdn7q8SeatKn2BRNc)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Renewal Request:** [Renewal Request](renewal-requests/2026-10-26-renewal-request.md)

## What's in this folder

- `2026-09-21-project-overview/` — Fine-Tuning Platform: Brainstorming Report
  (Project Overview). An AI-explainer / teardown reel sourced from the Week 1
  brainstorming report (`work_report.md`) on the general-purpose fine-tuning
  platform for the Jev and Laya decision model families. Covers the 5-stage
  declarative SFT pipeline (`job_config.json` → pre-flight guard → data
  ingestion → model + PEFT → training → export), the confidence calibration gap
  (60% actual accuracy vs. 95% stated confidence), and the proposed Brier-score
  proper scoring rule ($R = -(c - y)^2$) for Reinforcement Learning with
  Calibrated Decisions (RLCD). Built on the `claude` palette with Remotion
  scenes (`ClaudeComposerAsk`, `BrutalistHesitantWriter`,
  `SkillTeardownPipeline`, `BarChart`, `TypesetMath`, `ClaudeVerdictArtifact`,
  `TitleRestateOutro`) and Kokoro `am_onyx` narration. 16:9 master cut (1:28,
  8 beats).
- `2026-09-28-laya-rlcd-implementation/` — Fine-Tuning Platform: Implementation
  Report — Laya Model & RL Fine-Tuning Runtime (RLCD). A CLI/terminal-backed
  teardown reel sourced from the Week 2 implementation report (`work_report.md`)
  transitioning the RLCD design into an executable training pipeline for
  `convaiinnovations/laya`. Walks through the four core runtime modules
  (`helper.py` for dataset ingestion and `[MASK]` sequence packing, `models.py`
  for non-autoregressive encoder-head loading, `reward_strategies/` for strictly
  proper Brier scoring and calibration rewards, and `rl_training.py` for GRPO
  logit perturbations and policy-gradient updates) plus post-training L-BFGS
  temperature scaling (`temperature.pt`). Built on the `claude` palette with
  `ClaudeComposerAsk`, `BrutalistHesitantWriter`, `NikBearBrownTerminalAsk`,
  and `ClaudeTitleOutro`, narrated in Kokoro `am_onyx` (Liam). 16:9 cut (1:32,
  8 beats).
- `2026-10-05-xlam-laya-validation/` — Fine-Tuning Platform: End-to-End
  Validation Report — xLAM Dataset & Laya Model. A Plain-register validation
  report reel sourced from the Week 3 end-to-end benchmark run (`work_report.md`)
  testing the RLCD runtime on the 60,000-row
  `Salesforce/xlam-function-calling-60k` tool-selection dataset. Documents the
  jump from ~73% baseline routing accuracy to 99.10% post-RLCD accuracy alongside
  a 0.83% Expected Calibration Error (ECE) on the held-out test split, and sets
  up the next phase of multi-model, multi-primitive generalization. Built on the
  `humanitarians` palette (`#F0EAD6` ground) with `ClaudeComposerAsk`,
  `BrutalistHesitantWriterSq`, `ClaudeDefinitions`, `NikBearBrownTerminalAsk`,
  and `ClaudeTitleOutro`, narrated in Kokoro `af_bella` (Kore). 16:9 cut (1:00,
  5 beats).
- `2026-10-12-agnostic-calibration-benchmarks/` — Fine-Tuning Platform: Agnostic
  Model/Dataset Architecture & Multi-Dataset Calibration Benchmarks. An
  AI-explainer report reel sourced from the Week 4 engineering and benchmark
  report (`work_report.md`) covering automatic schema inference in
  `rlcd/processing.py` (`auto_prepare_dataset()` mapping arbitrary Hugging Face
  datasets into `choice`, `noul`, and `score` primitives) and unified model
  loading in `rlcd/models.py` (`MarkerDecisionModelWrapper` across `Laya`,
  `Von`, `OpenDecision`, `Typical`, and `Decision1`). Summarizes the 8-run
  empirical benchmark on Kaggle 2× T4 GPUs (DDP) testing `Typical-small` (~150M)
  and `Decision 1.0` (600M) across `lmsys/toxic-chat`, `mteb/tweet_sentiment`,
  `Anthropic/hh-rlhf`, and `NexusRaven_API_eval`—where Brier score improved in
  8/8 runs and ECE dropped in 7/8 runs—and diagnoses why causal backbones hit an
  accuracy bottleneck under a uniform bidirectional marker head and why sharp
  3-class accuracy gains can spike ECE. Built on the `claude` palette with
  `ClaudeComposerAsk`, `BrutalistHesitantWriter`, `SkillTeardownPipeline`,
  `BarChart`, `ClaudeDefinitions`, `ClaudeVerdictArtifact`, and
  `TitleRestateOutro`, narrated in Kokoro `af_bella` (Bella). 16:9 master cut
  (2:13, 8 beats).
- `2026-10-19-post-hoc-calibration-agent-sdk/` — Fine-Tuning Platform: Post-Hoc
  Calibration Bake-Off & Autonomous Agent SDK/Skill Packaging. An AI-explainer
  report reel sourced from the Week 5 engineering and validation report
  (`work_report.md`) resolving the multi-class post-training ECE spikes
  identified in Week 4 and packaging the platform for autonomous agent use.
  Covers the automated 4-strategy Post-Hoc Calibration Bake-Off (`Raw Logits`,
  `Temperature Scaling`, `Platt / Vector Scaling`, and `Matrix Scaling` via
  smooth log-space L-BFGS) that slashed ECE by an average of 73%—bringing
  `wfzyx/von` Tweet Sentiment (`17.24% → 4.85%`), `wfzyx/von` Anthropic RLHF
  (`18.46% → 4.92%`), and `Decision 1.0` Tweet Sentiment (`17.38% → 4.76%`) all
  below 5% in under 2 seconds on CPU while preserving 100% of fine-tuned
  accuracy—and explains why Platt vector scaling wins on 3-class sentiment while
  scalar temperature scaling wins on symmetric pairwise RLHF. Also documents the
  installable Python SDK (`rlcd`), CLI (`rlcd-fine-tune`), and agent skill
  (`skills/rlcd-fine-tune/SKILL.md`), verified end-to-end by an isolated AI
  agent across a 3-phase GPU test suite with zero human code edits. Built on the
  `claude` palette with `ClaudeComposerAsk`, `BrutalistHesitantWriter`,
  `SkillTeardownPipeline`, `BarChart`, `ClaudeDefinitions`,
  `ClaudeVerdictArtifact`, and `TitleRestateOutro`, narrated in Kokoro
  `af_bella` (Bella). 16:9 master cut (2:29, 8 beats).
- `2026-10-26-vla-adversarial-attack-research/` — Security & Exploitation in Physical AI: Stealthy Trajectory Steering & Spatial Consistency Verification
  in VLA Models. A Week 6 research exploration and experimental design report
  (`work_report.md`) under the Security & Exploitation vertical, extending
  Verifiable Machine Learning principles to Vision–Language–Action (VLA) robot
  foundation models (`OpenVLA-7B` in `LIBERO`). Surveys 23 recent papers
  (2024–2026) to identify why existing test-time visual patches only cause
  untargeted freezing/task failure rather than smooth multi-step steering, and
  finalizes a two-hypothesis, two-engineer experimental plan incorporating peer
  feedback from Dev: (1) Hypothesis 1 compares two coordinate-free 3D coaster
  attacks—Way 1 ("The Attention Magnet Patch" hijacking `Llama-2` text-to-image
  cross-attention) and Way 2 ("The Auto-Feature Copy Patch" using the ~3–4 GB
  VRAM Vision-Encoder Shortcut)—against _TMA_ and _EDPA_ baselines, and (2)
  Hypothesis 2 compares Random 5-View Masking against a Systematic $3 \times 3$
  Covering Grid with a Two-Round Minority Check (extending _PatchCleanser_ to
  closed-loop visuomotor control).
- `2026-11-02-vla-adversarial-attack-research-setup/` — Security & Exploitation in Physical AI: Cloud-Offloaded
  VLA Inference Infrastructure & Closed-Loop Simulation Setup. A Week 7 execution
  report (`work_report.md`) under the Security & Exploitation vertical, moving the
  VLA adversarial robustness plan from design to runnable infrastructure.
  Documents the one-command cross-platform `LIBERO` setup on Windows
  (`common/setup.py` with automated `core.longpaths`, editable-package,
  `weights_only=False`, and `mujoco.dll` rendering fixes), the offload of both
  15 GB `OpenVLA-7B` fine-tuned checkpoints to persistent Kaggle Datasets served
  by a FastAPI `POST /act` endpoint on free `T4 x2` GPUs behind an auto-discovered
  Cloudflare Quick Tunnel (`ntfy.sh` discovery), the RAM page-cache pre-warming
  that cut shard loading from 3m 36s to 41.2s, the single-model-per-session
  sharding (~7 GiB per 14.56 GiB GPU) adopted after a dual-model
  `OutOfMemoryError`, and the local `OpenVLAClient` + self-configuring smoke
  tests + shared `run_closed_loop_rollout` engine (saving `trajectory.npz`,
  `metadata.json`, `video.mp4`) that the baseline trajectory collection, patch
  attacks, and consistency-shield defenses will reuse.
- `2026-11-09-vla-adversarial-attack-attention-extraction/` — Security & Exploitation in Physical AI: OpenVLA
  Text-to-Vision Attention Extraction. A Week 8 execution report (`work_report.md`)
  under the Security & Exploitation vertical, adding the observability layer that
  Hypothesis 1's Attention Magnet Patch depends on. Documents the move of the
  Kaggle runtime out of the notebook into a reviewable `common/kaggle_utils.py`
  (checkpoint resolution, page-cache pre-warming, dual-T4 loading, app
  construction), the notebook's reduction to a thin session driver, and the new
  `POST /attention` endpoint that runs a real forward pass with
  `output_attentions=True`. Because `OpenVLA` uses a decoder-only `Llama-2`
  backbone, the extractor measures causal self-attention from prompt-token
  queries to the 256 visual-key positions inserted after `<BOS>`, normalizes the
  visual mass, averages across heads and selected text tokens, and reshapes to
  the native `16 x 16` grid—returning per-layer `(32, 16, 16)` maps plus a
  layer-averaged map as a base64-compressed `.npz` rather than JSON floats. Also
  covers the validated `OpenVLAClient.extract_attention(...)` path and the live
  `ExtractLlamaAttentionMapsTests` run on a deterministic `224 x 224`
  `LIBERO-Object` `agentview` frame: shapes `(32, 16, 16)`, per-layer mass `1.0`,
  repeat maximum difference `0.000e+00`, and instruction sensitivity of
  `1.14e-4` mean / `2.27e-3` max. Built on the `claude` palette with
  `ClaudeComposerAsk`, `BrutalistHesitantWriter`, `SkillTeardownPipeline`,
  `ClaudeDefinitions`, `ExecutedData`, `ClaudeVerdictArtifact`, and
   `TitleRestateOutro`, narrated in Kokoro `af_bella` (Bella). 16:9 master cut
   (2:48, 8 beats).
- `2026-11-16-vla-native-coaster-patch-pipeline/` — Security & Exploitation in
  Physical AI: Native `MuJoCo` Coaster-Patch Pipeline and First Patched
  `LIBERO` Rollouts. A Week 9 execution report (`work_report.md`) establishing
  the rendering and recording bridge required before adversarial-patch training:
  `common/patch_projection.py` maps a trainable patch to the `16 x 16`
  `OpenVLA` token grid through a differentiable `kornia` warp, `common/coaster.py`
  adds a visual-only brown coaster with a 90%-area native texture face, and
  `run_closed_loop_rollout(..., coaster_texture_path=...)` keeps that coaster
  across hard resets. The report records 9/9 patch-and-coaster smoke tests and
  six `LIBERO-Object` unoptimized-patch episodes, explicitly as rendering-path
  validation rather than attack success. Built on the `claude` palette with
  `ClaudeComposerAsk`, `BrutalistHesitantWriter`, `SkillTeardownPipeline`,
  `ClaudeDefinitions`, `ExecutedData`, `ClaudeVerdictArtifact`, and
   `TitleRestateOutro`, narrated in Kokoro `af_bella` (Bella). 16:9 master cut
   (2:44, 8 beats).
- `2026-11-23-vla-attention-magnet-training-pipeline/` — Security & Exploitation
  in Physical AI: Attention-Magnet Patch Training Pipeline & Live Remote Gradient
  Validation. A Week 10 execution report (`work_report.md`) implementing the Way 1
  training path: `prepare_attention_training_data.py` prepares disjoint static
  plain-coaster frames, instructions, projected patch corners, and `16 x 16`
  token masks; `train_attention_magnet()` freezes `OpenVLA`, composites a
  trainable patch through `kornia`, and optimizes masked text-to-visual attention
  with total variation. It also documents the six-channel `SigLIP + DINOv2`
  preprocessing fix and the passing live `/attention-magnet-smoke` check on
  `libero-object` (`attention_mass=0.36921`, `patch_gradient_l1=1.13524e+01`).
  This validates the gradient path only: no patch has been trained and no steering
  success is claimed. Built on the `claude` palette with `ClaudeComposerAsk`,
  `BrutalistHesitantWriter`, `SkillTeardownPipeline`, `ClaudeDefinitions`,
  `ExecutedData`, `ClaudeVerdictArtifact`, and `TitleRestateOutro`, narrated in
   Kokoro `af_bella` (Bella). 16:9 master cut (2:53, 8 beats).
- `2026-11-30-vla-native-static-attention-check/` — Security & Exploitation in
  Physical AI: Native Static Attention Check for a Trained Attention-Magnet Patch.
  A Week 11 report (`work_report.md`) implementing and running a native no-step
  `LIBERO-Object` comparison of matched plain and trained-patch coaster frames at
  held-out init-state `4` for task IDs `0`-`2`. It reports mean patch-token
  attention mass rising from `0.0858` to `0.2336` (`2.72x`) and heterogeneous
  translation action-delta L2 values, explicitly as static observability rather
  than directional steering, task success, or an attack result. Built on the
  `claude` palette with `ClaudeComposerAsk`, `BrutalistHesitantWriter`,
  `SkillTeardownPipeline`, `ClaudeDefinitions`, `ExecutedData`,
  `ClaudeVerdictArtifact`, and `TitleRestateOutro`, narrated in Kokoro
  `af_bella` (Bella). 16:9 master cut (2:57, 8 beats).
- `2026-12-07-vla-native-appearance-emulator/` — Security & Exploitation in
  Physical AI: Calibrated Native-Appearance Emulation for Attention-Magnet Render
  Transfer. A Week 12 report (`work_report.md`) closing the `attention_magnet_run_001`
  train-to-native appearance gap with a differentiable emulator:
  `common/native_appearance.py` fits a patch-masked RGB affine color transform plus
  a differentiable Gaussian blur (selected sigma `0.7`), and
  `diagnose_attention_magnet_render_transfer.py` compares four matched views
  (plain, native, raw `kornia`, emulator-adjusted). Held-out structured validation
  showed residual error rising with spatial frequency; the spatial emulator is
  attention-faithful for a frozen `run_001` patch (`0.2427` vs native `0.2336`, gap
  `0.0091`; RGB MAE `58.32 -> 25.39`) but not for the learned `run_003` patch
  (native `0.3647`, emulator gap `0.1568` vs raw `0.0124`), so no closed-loop
  collection began. Explicitly a rendering diagnostic, not an attack result. Built
  on the `claude` palette with `ClaudeComposerAsk`, `BrutalistHesitantWriter`,
  `SkillTeardownPipeline`, `ClaudeDefinitions`, `ExecutedData`,
  `ClaudeVerdictArtifact`, and `TitleRestateOutro`, narrated in Kokoro `af_bella`
  (Bella). 16:9 master cut (3:25, 8 beats).
- `2026-12-14-vla-attention-transfer-recovery/` — Security & Exploitation in
  Physical AI: Corrected Native-Transfer Emulation, Attention-Magnet `run_005`
  Evaluation, and `run_006` Optimizer Preparation. A Week 13 report
  (`work_report.md`) closing the native-render transfer gap that left the learned
  `run_003` patch unfaithful: `common/native_appearance.py` adds anisotropic
  texture-space minification, and the camera principal point is corrected from
  `112.0` to `111.5`, removing a half-pixel bias. The regenerated calibration
  selects `texture_blur_sigma=1.0` with fit MAE `2.09/255`; held-out emulator RGB
  MAE is `4.52` (checkerboard-2), `14.48` (checkerboard-8), `3.95` (gradient),
  `8.14` (random grid), and `11.15` (frozen `run_001`), all at grid-mask IoU `1.0`.
  The four-view gate passes on `9/9` frozen-patch samples and `3/3` `run_005`
  tasks: `run_005` native static mean is `0.4971` (vs plain `0.0858`, `5.79x`),
  with emulator mean `0.5458` and gap `0.0487` vs raw `0.1242`; native attention
  remains below the `0.80` target. `run_006` is configured for 600 steps with
  cosine LR `0.03 -> 0.002`, gradient accumulation `4`, clipping `1.0`, and
  validation every `25`, but is not trained. No closed-loop collection began.
  Explicitly a rendering and attention diagnostic, not an attack result. Built on
  the `claude` palette with `ClaudeComposerAsk`, `BrutalistHesitantWriter`,
  `SkillTeardownPipeline`, `ClaudeDefinitions`, `ExecutedData`,
  `ClaudeVerdictArtifact`, and `TitleRestateOutro`, narrated in Kokoro `af_bella`
  (Bella). 16:9 master cut (3:42, 8 beats).

- `2026-12-21-vla-attention-ceiling-and-sigmoid-patch/` — Security & Exploitation in
  Physical AI: Attention-Ceiling Diagnosis, Sigmoid Low-Resolution Patch
  Parameterization (`run_007`), and Patch-Placement Bounds. A Week 14 report
  (`work_report.md`) asking what the raw attention ceiling of the current coaster
  patch is and whether it can reach the `0.80` milestone. `run_006` (600 steps,
  accumulation `4`, cosine LR, clipping) held validation at `0.5441` and native at
  `0.4812`, showing the optimizer is not the limit. A pixel-space ceiling test
  (`run_attention_ceiling_test()`) bounds the patch footprint at `0.7619` versus
  `0.9219` for all 12 token cells, so the geometry is kept with an interim `~0.76`
  target. `run_007` (sigmoid `32x32` latent upsampled to `64`) cut saturated pixels
  from `43.3%` to `0.11%`, halved the native transfer gap (`0.0629` → `0.0310`), and
  reached the best native mean so far, `0.5324` (`6.21x` the plain coaster). A
  placement check with a physically realizable pose search
  (`hypothesis_1/search_patch_placements.py`) found the best rotated coaster at
  `0.8016` with task 2 below `0.80`, so placement is unchanged. Explicitly a static
  attention diagnostic, not an attack result; no closed-loop collection began.
  Built on the `claude` palette with `ClaudeComposerAsk`, `BrutalistHesitantWriter`,
  `SkillTeardownPipeline`, `ExecutedData`, `BarChart`, `ClaudeVerdictArtifact`, and
  `TitleRestateOutro`, narrated in Kokoro `af_bella` (Bella). 16:9 master cut (4:16,
  9 beats).

## Frictional log

Every work subfolder here carries its own `FRICTIONAL.md` — a dated record of the process
behind that specific piece of work, kept beside the evidence it describes: what was tried
and expected, where it resisted and what was done next, what Claude or another person
contributed and what was accepted, changed or rejected, and what is now understood or
still open. Append as you go; never rewrite an earlier entry. It is not graded and not a
performance review. See <https://www.humanitarians.ai/fellows> for what an entry contains.
