# Friction Log: Week 14 — Security & Exploitation in Physical AI: Attention-Ceiling Diagnosis, Sigmoid Low-Resolution Patch Parameterization (`run_007`), and Patch-Placement Bounds

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Dec 21 to Dec 27, 2026

---

## 1. Focus of the week

- Training and diagnosing `attention_magnet_run_006` to test whether the optimizer limited patch-token attention.
- Bounding what the current 12-token patch footprint can reach at all, with a pixel-space attention ceiling test that bypasses the coaster, projection, and emulator.
- Replacing the clamped `64×64` RGB patch with a sigmoid, low-resolution latent (`run_007`) and evaluating it through the four-view gate and native static check.
- Estimating whether a grid-aligned or physically rotated/reshaped coaster would lift the ceiling above `0.80`, without moving the coaster in MuJoCo.

## 2. What was tried, and what was expected

- **`run_006` optimizer changes (600 steps, accumulation `4`, cosine LR, clipping, best-validation checkpointing).** Expectation: less noisy optimization would lift validation emulator attention above `run_005`'s `0.5458` and raise native attention.
- **Pixel-space ceiling test.** Expectation: if per-sample, unrendered pixels under the patch also plateaued near `0.55`–`0.65`, the token budget would be the limit; if they cleared `0.80`, the patch pipeline would be.
- **Sigmoid `latent_size=32` parameterization (`run_007`).** Expectation: removing clamp saturation would restore discarded gradients, and a low-frequency patch would survive MuJoCo minification better, narrowing the native/emulator gap.
- **Grid-aligned placements (`aligned_3x3`, `aligned_3x2`).** Expectation: covering whole token cells instead of partial ones would raise the footprint ceiling above `0.80` with margin.
- **Physically realizable reshape and rotate poses.** Expectation: a real `CoasterSpec` pose with the same physical area could approach the aligned coverage without changing the threat model's patch size.

## 3. Points of resistance, and next steps taken

### The optimizer changes did not move the plateau

- **Resistance:** `run_006` reduced training noise (last-100 std `0.0119` vs. `0.0363`) but its validation emulator attention (`0.5441`) matched `run_005` (`0.5458`), and native attention fell to `0.4812` because the native/emulator gap widened to `0.0629`. A different patch reached the same mass, and `43.3%` of pixels sat at the clamp bounds.
- **Next step:** stopped tuning the optimizer and ran the ceiling test before changing the objective or parameterization.

### The current footprint cannot reach `0.80` even per-sample

- **Resistance:** the `patch_footprint` ceiling was `0.7619` (`0/3` samples at `0.80`), while `full_cells` reached `0.9219`. The patch covers only `0.444` of its 12 cells' pixels, so the milestone is out of reach for this geometry before rendering or universality.
- **Next step:** reported the result to the user, who kept the current geometry and set an interim working target of about `0.76`; the `0.80` milestone still gates closed-loop collection pending their decision.

### Clamp saturation discarded gradients

- **Resistance:** with clamping, nearly half the patch was pinned at `0` or `255` and received no gradient, and high-frequency detail was removed by MuJoCo minification anyway.
- **Next step:** added `patch_parameterization="sigmoid"` and `latent_size=32` to `train_attention_magnet()`, verified the default clamp path is identical to `run_006`, and trained `run_007`. Saturation fell to `0.11%`, the native/emulator gap halved to `0.0310`, and native attention rose to `0.5324`.

### Coverage-based placement estimates were misleading

- **Resistance:** rough rectangle estimates suggested `~62%` and `~94%` coverage for aligned placements, but exact projected-alpha geometry gave `0.593` and `0.737`. The first physical search ranking was non-conservative and selected poses that spilled into extra cells under exact geometry (reshape: 8 cells, coverage `0.641`). In the Kaggle check, coverage did not predict the ceiling: `aligned_3x2` had high coverage but fewer pixels and was the worst (`0.7123`).
- **Next step:** rescored candidates with the exact `render_patch_minified` geometry, required grid masks to be stable under ±0.5 px shifts, preserved the non-robust ranking as a separate file, and judged placements by the measured ceiling rather than coverage.

### The best placement clears `0.80` only marginally

- **Resistance:** `physical_rotate` reached `0.8016` on the mean, only `+0.04` above the current pose, and stayed below `0.80` on task `2` (`0.7412`). Moving the coaster would also require regenerating data, calibration, and baselines and would break comparability with `run_001`–`run_007`.
- **Next step:** applied the `AGENTS.md` decision rule, kept the current placement, and moved on to the objective (`run_008`). Rotation is recorded as the option to use if the user later approves a move.

## 4. AI and other contributions: accepted, changed, rejected

### Peer reviewer
- **Accepted:** no new peer review landed this week. Existing project constraints remain in force: native `MuJoCo` evaluation, preserved diagnostic conditions, and no static diagnostic reported as an attack result.
- **Changed:** not applicable this week.
- **Rejected:** not applicable this week.

### AI assistant
- **Accepted:** assistance implementing the ceiling test, the sigmoid/latent parameterization, the placement check and physical placement search, the four-view and static evaluations, and this evidence-backed weekly record.
- **Changed:** the initial rectangle-based coverage estimates and the first non-conservative placement ranking were replaced with exact projected-alpha geometry and ±0.5 px-robust rescoring; the user also redirected the placement work from synthetic alignment alone to physically realizable reshape and rotate poses that keep patch size fixed.
- **Rejected:** treating the `0.8016` rotated-placement ceiling as justification to move the coaster; changing geometry or the `0.80` milestone without the user; continuing optimizer-only tuning after `run_006`; and reporting ceiling tests, static attention, or action-delta L2 as an attack result.

## 5. Understood now, and still unresolved

### Understood
- The `~0.54` plateau was not an optimizer problem: two different patches under different schedules reached the same validation mass.
- Twelve tokens can capture more than `0.80` of the attention (`full_cells` `0.9219`), but the current patch footprint caps out near `0.76` even per-sample and unrendered, and every head in layers `28`–`31` responds.
- A sigmoid, low-resolution patch both optimizes better and transfers better to native rendering: `run_007` is the best native result (`0.5324`) with half the previous native/emulator gap and the lowest learned-patch RGB MAE.
- Placement gives limited headroom: the best realizable pose adds about `+0.04` to the ceiling, so the binding gap is universal-patch optimization (`0.53` → `0.76`).

### Unresolved (To Be Tested in Weeks 15–16)
- Whether a weak-layer or non-flattening objective (`run_008`) and appearance augmentation (`run_009`) can close part of the `0.5324` → `~0.76` gap.
- Whether the user revises the `0.80` milestone or approves a coaster rotation, and whether the rotated pose is occluded by task objects.
- Whether more training data (timesteps, init-states, task IDs) improves universality and checkpoint selection.
- Closed-loop steering, world-frame direction, and task-level outcomes, which remain unmeasured until the attention gate is met.
- The pending Way 2 Auto-Feature Copy path and `LIBERO-Spatial` baselines.
