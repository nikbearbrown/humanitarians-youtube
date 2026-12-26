# Camera Mapping and Fair Ablation: Notes

## Goal
- **Part A:** settle the image->box mapping. Build a sim camera that matches the clip's view (overhead, straight down, image "up" the same way as in the clip relative to the box). Render 3 passing clean-planner trials from seeds 200-249 and report which image quadrant the cube lands in.
- **Part B:** run a fair ablation. Give the warped controller the clean planner's cube-over-target aim, so that the only remaining difference is the transport path: video path vs. straight up/over/down. Run both on seeds 200-249 with the frozen kit, hashing the kit before and after.

Constraints kept: no edits to `eval_kit_goal/` or to existing controllers (`../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py` is exec'd read-only, as in week 6). All new files are in this folder.

## Kit integrity
- **kit-v2 correction:** `hash_before.txt` was created on 2026-12-21, about 48 h before the first camera-mapping run on 2026-12-23 (`.optimus/executions/f291369b.../metadata.json`). It does not bracket the runs. Instead, the kit's full sha256 values in the kit-v2 check match `../2026-12-04-goal-eval-kit/eval_kit_goal/FROZEN.md` and the prefixes Week 6 recorded in `../2026-12-10-new-seeds-and-mapping-check/hash_after.txt` (b4c8d124609f, f7c7a2d96c40, 96aafe85cdfb). `hash_after.txt` does fall in the run window.
- **Before:** `hash_before.txt` shows all three files MATCH `FROZEN.md`, `FROZEN_OK`.
- **After:** `hash_after.txt` (written after the last Part B run) shows all three MATCH, `FROZEN_OK`.
- An earlier after-check, taken after the first Part B pair, also matched. It was overwritten by the final check.
- The only scene variant is `scene_video_cam.xml`, a generated copy of the frozen scene with one added `<camera>`. It is used only for Part A rendering. Cameras have no physics effect.

## Part A - the mapping

### What the clip shows
I looked at clip frames f0, f20, f31 and f79 (`clip_frames/`, which `prep_clip.py` cuts from `source.mp4` frames 35-114, so f0 = source frame 35). I also looked at `source.mp4` frames 0, 300, 600, 900, 1200, 1800, 2400 and 3000.

Evidence files (local only, gitignored: frames of the source clip):
- `_clip_montage.jpg`
- `_source_montage.jpg`
- `clip_f0_box.jpg` and `clip_f0_box_corners.jpg`
- `_box_crop_f0_f79.jpg`

| Observation | Frames | Supports |
|---|---|---|
| Box edges are parallel to the image edges in every frame checked | f0, f20, f31, f79; source 0-3000 | The camera's image axes are aligned with the box axes |
| The inner faces of all four walls are visible with similar apparent widths (`clip_f0_box_corners.jpg`) | f0 | Near-overhead, roughly centred above the box (judged by eye, not measured) |
| The operator's hands enter from the image bottom and sides, never the top | f0, f20, f31, f79; source 900, 1200, 2400 | Image bottom = operator side, so image "up" = away from the operator |
| The box is square and plain, with no marking that tells one side from another (`_box_crop_f0_f79.jpg`) | f0, f79 | The clip **cannot** say which side of the sim box should be "up" |
| Cube rests in the image top-left of the box | f79 (and week 1: offset -2.17, -2.20 cm) | Goal = image top-left (already known) |

### Camera built
`render_video_view.py` places the camera `video_view` 0.45 m above the box centre, looking straight down (-z) with fovy 45 deg.

- **Image "up":** the box axis (+/-x_box or +/-y_box) closest to world +x, i.e. robot-forward, away from the base. This uses the only anchor the clip offers: operator = robot, so image up = away from the robot. It also keeps the box axis-aligned in the image, as in the clip.
- **The two up conventions as world vectors (the kit-v2 work):** (1) "away from the robot" = world forward **u = (1, 0, 0)**, then snapped to the nearest box axis (`render_video_view.py: up_axis`, `fwd=[1,0,0]`); gives top-left 6/40. (2) "away from the robot base" (radial) = **u = (b_x, b_y, 0)/|(b_x, b_y)|**, where (b_x, b_y) is the box centre in world coordinates (robot base at the origin), also snapped to the nearest box axis; varies per seed; gives top-left 7/40.
- **Anchor sensitivity:** "image up = world +x" is a simplification. Using the radial direction from the robot base instead changes 3 of 40 passes (seeds 223, 239, 245): TL 7 / TR 9 / BL 13 / BR 11. The conclusion does not change (Starscream).
- **Not mirrored:** I assumed a rear (non-selfie) phone camera. The clip gives no evidence for or against mirroring.
- **Overlay:** yellow lines mark the image centre. The arm is faded to 12% alpha for the render only, after the trial has finished.

### Renders (`video_view_seed201/202/203.png`, `video_view_renders.json`, `render.log`)
These are the first three passing clean seeds in 200-249, re-simulated with the unchanged clean planner. Their final positions match `clean_200.json` exactly.

| Seed | Pass | Box yaw | Image up | Cube (box frame) | Image quadrant |
|---|---|---|---|---|---|
| 201 | yes | 40.0 deg | +x_box | (0.014, 0.027) m | **top-left** |
| 202 | yes | 171.9 deg | -x_box | (0.040, 0.032) m | **bottom-right** |
| 203 | yes | -17.8 deg | +x_box | (0.025, 0.030) m | **top-left** |

The image quadrant for all passes, computed from box yaw (`quadrant_by_yaw.py` -> `quadrant_by_yaw.json`, no re-simulation):

| Passing trials | Top-left | Top-right | Bottom-left | Bottom-right |
|---|---|---|---|---|
| Seeds 200-249, clean (40 passes) | 6 | 9 | 12 | 13 |
| Seeds 100-149, clean (39 flat cubes in (+,+), filtered from `../2026-12-04-goal-eval-kit/2026-12-04-goal-results/local_clean.json`) | 14 | 10 | 5 | 10 |

For seeds 100-149 the pass set was selected by "flat and in (+,+)" from `../2026-12-04-goal-eval-kit/2026-12-04-goal-results/local_clean.json`; Starscream confirmed this equals the logged week 5 pass set exactly (39).

### Answer to Part A
- **Does the cube appear in the image's top-left?** In 2 of the 3 renders, yes (seeds 201 and 203). In seed 202 it is in the **bottom-right**. Across all 40 passes on seeds 200-249, only **6/40** are in the image top-left under this camera.
- **Why:** the kit randomises box yaw over +/-180 deg (`sample_env`) and defines the target in the **box frame**, while the clip's camera is fixed relative to the operator/robot. Box-frame (+,+) is image top-left only when the box's +x axis is the one pointing away from the robot (yaw within +/-45 deg). The other three yaw ranges put it in the other three image quadrants. Seeds 201/203 have yaw 40 deg/-17.8 deg, which gives top-left; seed 202 has yaw 171.9 deg, which gives bottom-right.
- **Settled:** the mapping question as posed has no single answer. Because the clip's box is symmetric, the clip fixes the camera orientation relative to the operator but **not** relative to any particular box side. `TOP_LEFT_SIGNS = (1, 1)` is therefore a definition (camera rotates with the box), not an error and not a fact derived from the video.

What it means for Weeks 4-6:
1. The scores in Weeks 4-6 (text-only 11/50 and 6/50, warped 17/50 and 15/50, clean 39/50 and 40/50) are valid for the task "**place in the fixed box-frame corner (+x_box, +y_box)**". They do **not** measure "place where the video placed it, as seen by the video's camera". Under a camera-frame definition (robot-anchored camera), the clean planner would score **6/50 on seeds 200-249 and 14/50 on seeds 100-149** (6 of 40 passes in the image top-left; not significantly different from 25%, p = 0.20).
2. The flipped-kit result (week 6) needs no change: it already showed the label follows `TOP_LEFT_SIGNS`.
3. A video-faithful benchmark would need one of two changes:
   - (a) define the target in the image/robot frame: choose the box quadrant whose centre lies furthest "up and left" in the camera above (as built here). This is a kit change and needs approval, because the kit is frozen.
   - (b) restrict box yaw to +/-45 deg so the two definitions coincide.
4. Week 5's statement that "the video's real contribution is the goal (top-left quadrant)" is **not supported as written**: the kit's goal is a fixed box corner, not the video's top-left as seen by the camera.
5. That the clean planner would follow a camera-frame definition is **expected, not shown**: its target is a parameter, and week 6's flipped run showed it follows a changed box-frame target, but a per-seed camera-frame target has not been tested.

## Part B - fair ablation

> **Caveat (moved here in the kit-v2 work): this is not a transport-only ablation.** Two differences besides the path remain:
> - **Descent is not shared.** Clean descends vertically over 500 steps; aligned arrives at the final pose along the end of the warped path, at an angle. Only the final pose is shared.
> - **Hand speed differs.** Both use 2000 steps, but the warped path is longer and is followed by arc length, so hand speed differs.

### What changed
`warped_aligned.py` is a copy of the clean planner (`../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py: clean_motion_controller`) with the transport replaced. Shared with clean, identical:
- pre-grasp / grasp (500 + 500 steps)
- gripper close ramp and 200-step settle
- cube-over-target aim (`target_xy - (cube - hand)`)
- final hand height (cube centre 0.03375 m, 5 mm above the box floor)
- place orientation (box yaw)
- release ramp, lift-away, 1000-step settle
- IK settings and per-step interpolated setpoints
- total transport length 2000 steps (clean: lift 500 + move 1000 + descend 500)

The only intended difference is the transport path:
- **Clean:** straight lift to cube-centre z 0.07875 m, then a straight move over the target, then a straight descent.
- **Aligned warped:** the 32-point video path (`trajectory_3d.json`, frames 0-31, peak z 7.90 cm), warped by the verbatim `get_warped_trajectory` so that it starts at the hand pose after grasping and ends at the clean planner's descend pose. It is followed by arc length over the 2000 steps.

Residual differences I could not remove without changing the method:
- The cube-minus-hand offset is measured after the grasp settle, whereas clean measures it after its lift. The video path has no separate lift.
- Clean re-plans each straight segment from the actual hand position, whereas aligned interpolates one continuous path.
- The warp's linear end-correction adds horizontal motion from the first step (see diagnosis).
- **Wrist rotation while the cube is low.** v2 rotates in proportion to horizontal progress. Clean holds its grasp orientation during the vertical lift, but the warp moves sideways from the first step, so v2 is already turning the hand at table height: 0.15-0.24 of the grasp->place rotation was applied at the diagnosed loss steps (Starscream). "Matches clean" holds only as an index, not physically.

### Two versions were run (both kept)
- **v1** (`aligned_v1_index_200.json/.log`) rotated the hand uniformly over the whole transport, starting while the cube was still on the table. That differs from clean, which rotates only during its horizontal move.
- **v2** (`warped_aligned.py` as it stands, `ROT_SCHEDULE="xy"`, default) rotates in proportion to horizontal path progress, so the rotation schedule matches clean.
- v2 is the reported result. v1 is reported for transparency; the change was made after seeing v1's results.

### Results (seeds 200-249, frozen `eval_kit_goal`, target (+0.03, +0.03) box frame)

| Controller | Success | Missed grasp | Dropped in transport | Hit wall on entry | Landed outside | Wrong quadrant | Cube centre in box | Passes touching wall |
|---|---|---|---|---|---|---|---|---|
| Clean planner (`clean_200.json`) | **40/50** | 1 | 5 | 4 | 0 | 0 | 42 | 7 |
| Warped aligned v2 (`aligned_200.json`) | **27/50** | 10 | 4 | 8 | 0 | 1 | 33 | 13 |
| Warped aligned v1 (`aligned_v1_index_200.json`) | 25/50 | 10 | 4 | 10 | 0 | 1 | 32 | 11 |
| *Week 6 warped, hand-aimed (reference)* | *15/50* | *6* | *4* | *20* | *5* | *0* | *29* | *13* |

Failure totals: clean 10 (1 + 5 + 4), aligned v2 23 (10 + 4 + 8 + 1), aligned v1 25 (10 + 4 + 10 + 1), Week 6 warped reference 35 (6 + 4 + 20 + 5 Landed outside box; from `../2026-12-10-new-seeds-and-mapping-check/warped_200.json` labels). In this table the last two columns of the Week 6 row (29, 13) are cube-in-box and passes-touching-wall, not failure totals.

- **Clean re-run:** identical to week 6 seed by seed (same labels, same final x to 1e-9), so the simulation is deterministic.
- **Paired comparison, clean vs aligned v2, same seeds:**
  - 24 seeds pass both.
  - 16 pass only with clean.
  - 3 pass only with aligned.
  - 7 fail both.
  - Exact McNemar p = 0.0044 (`aligned_missed_diag.log`).
  - Supported claim: **this warped implementation of the video path (linear end-correction) is worse than straight up/over/down** (p = 0.004). Whether the human path shape itself is worse is untested; path shape, warp and wrist twist are not separated.
  - The post-hoc v1->v2 choice does not drive this: clean vs v1 gives 17 clean-only, 2 aligned-only, exact p = 0.0007 (Starscream).
- **The aim fix matters for warped too:** 15 -> 27/50 (week 6 warped vs aligned v2), with wall hits 20 -> 8 and landed-outside 5 -> 0. This comparison is not paired: v2 also changed descent, release, settle, and orientation timing.

### Why the video path loses: 10 missed grasps (`aligned_missed_diag.py/.json/.log`)
Clean has 1 missed grasp; aligned has 10 (seeds 200, 201, 202, 204, 214, 225, 234, 236, 238, 240). For each one, I re-simulated aligned v2 and found the step where finger opening fell below 1 cm (the cube was lost):

- The cube was lost 290-471 steps into the transport.
- By then the hand had risen only **0.5-1.8 cm** but moved **4.7-8.6 cm horizontally**.
- The cube never rose above z 0.0296 m. It was dragged or left behind, not lifted.

The mechanism: the video path rises slowly at first (z = 0, 0.1, 0.4, 1.0, 1.8 cm over the first 5 points). The warp then adds `alpha*(actual - nominal)` horizontal displacement linearly from the first point. With cube-to-target distances of 16-56 cm (median 28 cm; Starscream, from `sample_env`), most of that correction is applied while the cube is still at table height. The kit labels these "Missed grasp" because the cube never reached z > 0.04 m. They are really grasp losses during an early sideways drag.

So the loss coincides with sideways drag **and** wrist twist at table height; the two are not separated. Lift timing itself is similar: the nominal warped path brings the cube bottom to wall-top height after 15-29% of the transport (median 22%) vs 25% for clean (Starscream). The loss is therefore most plausibly from how the path is warped (linear end-correction, plus the rotation that follows it), not necessarily from the human's path shape. Separating path shape, warp and twist needs a lift-first / rotate-after-lift run, which I did not perform.

## What's unclear
- **Part A anchor:** the "away from robot = image up" anchor is my choice. The clip supports "image up = away from the operator" but cannot say which box side faces the operator, and it cannot rule out a mirrored (front-camera) recording.
- **Overhead check:** judged by eye from wall-face widths in f0; not measured.
- **v1 -> v2 change:** made after seeing v1's results. v2 is the more faithful ablation by construction, but the 25 -> 27 difference is within noise either way.
- **Residual differences in Part B** (listed above) are not ablated individually.
- **Seed history:** whether seeds 200-249 were seen during development is unchanged from week 6 (unknown).
- **Hash timing:** `hash_before.txt` was written two days before the runs. The after-check still matches `FROZEN.md`, so the kit was unchanged at run time.

Review: `REVIEW.md` (Starscream, verdict supported with changes; all 7 required changes applied above).

## Files

Part A:
- `render_video_view.py` - camera and renderer
- `scene_video_cam.xml` - generated by the renderer
- `video_view_seed201.png`, `video_view_seed202.png`, `video_view_seed203.png` - renders
- `video_view_renders.json`, `render.log` - render outputs
- `box_mats.py`, `box_mats.json`, `quadrant_by_yaw.py`, `quadrant_by_yaw.json` - image quadrant from box yaw
- `_clip_montage.jpg`, `_source_montage.jpg`, `clip_f0_box.jpg`, `clip_f0_box_corners.jpg`, `_box_crop_f0_f79.jpg` - clip evidence (local only, gitignored: frames of the source clip)
- `_montage.py`, `_source_montage.py`, `_corners.py`, `_boxcrop.py` - scripts that made the clip images
- `_clip_f0_full.jpg` - full clip frame 0 (local only, gitignored: frames of the source clip)

Part B:
- `warped_aligned.py` - the aligned controller
- `_worker.py` - runner, a copy of the week 6 worker plus the `aligned` option
- `clean_200.json/.log` - clean planner run
- `aligned_200.json/.log` - aligned v2 run
- `aligned_v1_index_200.json/.log` - aligned v1 run
- `diag_grasp.py` - single-seed trace
- `aligned_missed_diag.py/.json/.log` - missed-grasp diagnosis and paired test

Kit integrity: `hash_before.txt`, `hash_after.txt`.

## Next week
1. Run a lift-first warp: preserve the video's vertical profile and apply the horizontal end-correction only after the cube clears the wall height. This tests whether the 10 missed grasps come from the warp or from the path.
2. Decide the benchmark definition (box-frame corner vs. camera-frame top-left, or restricted yaw). This is a kit change and needs your approval.
3. Re-score Weeks 4-7 under the camera-frame definition from the saved final poses (no re-simulation needed).


## Execution model (added in the kit-v2 work)
The camera-mapping files were written by the `.optimus` executions on 2026-12-23, all owned by chat session `chat_v4_1793038861718_24`. That session's log switched to model **claude-opus-5-5, provider anthropic** shortly before the runs and used it for every assistant message until the end of the runs. Earlier that day it briefly used nvidia/nemotron-3.5-super-vl:free (openrouter) and claude-opus-5 (anthropic). `gemini-4-hydrogen` (provider google) appears in that log only on 2026-12-21, the minute `hash_before.txt` was written. Whose API key was used is not recorded in the logs.
