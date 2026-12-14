---
name: video-to-franka-pick-place
description: Turn a short human video of a tabletop pick-and-place (one hand, one cube, static camera) into a simulated Franka Panda skill in MuJoCo. Use when given a how-to clip and asked to make the Franka reproduce the task in sim. Covers clip prep, cube tracking, 2D→3D lifting, warped replay, and the verification gates that stop fake results.
---

# Video → Franka pick-and-place

Goal: from one clip, produce a replay that moves a cube into a closed box in MuJoCo, verified on randomized starts.

Reference run:
- Source clip: https://www.youtube.com/shorts/KntcDU0VC1M (hand placing wooden cubes into a 2×2 box, static overhead camera)
- Scene: Menagerie Franka, table, one 3.75 cm cube, closed box with 3 cm walls and a 6 × 6 cm inner area
- Result: warped replay 19–20/20 at ±2–3 cm offsets, 35/50 with random placement anywhere on the table

## Hard rules (non-negotiable)

Each of these was violated in the reference run and produced a fake success.

1. **No weld constraints or attachments** that glue the cube to the gripper. Real contact and friction only. (The Menagerie Franka's own finger-coupling equality constraint is fine.)
2. **Never edit a fixed scene to make a path fit** (lowering walls, opening a side of the box, widening boxes until they overlap).
3. **Never weaken the success check.** Success = cube inside the box and at rest. Evaluate `success()` at t=0 on every trial; it must be False.
4. **No heuristic substitutes for perception models** (e.g., skin-color blobs instead of a hand tracker). If a model fails, say so.
5. **Eval settings and seeds are fixed by the user up front.** Don't pick your own ranges to hit a target number. Eval on held-out seeds (0–49); train on seeds ≥ 1000.
6. **Every claim needs evidence:** overlay video for tracking, per-trial table (start pos, result, failure type, contacts) for success rates, and a plot for any trajectory.

## Environment

- Dedicated conda env, Python 3.11. `pip install mujoco mink yt-dlp` plus the perception models (SAM 2, MediaPipe).
- macOS: scripts using `mujoco.viewer.launch_passive` must run with `mjpython`; `python -m mujoco.viewer` runs with plain `python`. Only one viewer window can be open at a time.
- Franka: MuJoCo Menagerie `franka_emika_panda`. Use absolute paths.
- Gripper actuator: 0 = closed, 255 = open. Hand-frame-to-fingertip offset: **0.103 m**.

## Step 1: Prove the task is physically doable (sim state)

Before touching video, do pick-and-place using the cube's true sim pose + mink IK. Target ≥ 90% over 20 randomized trials.

- If the hand stops above the cube, check for collisions between the hand body and the box walls or table (reference run: the hand hovered 2.3 cm above the cube, so every grasp closed on air).
- If you are designing the scene yourself, size boxes and walls so the hand can reach in, and keep ≥ 5 cm between boxes. If the scene is fixed, change the approach (vertical descent, yaw alignment), not the scene.
- Close the gripper slowly (~500 steps) and pause before lifting.

## Step 2: Prepare the clip

- Download with `yt-dlp`. Trim to **one** pick-and-place by **one** hand. Cut before any second hand helps (single-arm Franka). Reference: 66 frames (1.1 s at 60 fps), ending at the left hand's release.
- Estimate cube size from the frames by comparing with finger width. Reference cube was ~3.75 cm, not the 2–3 cm first guessed. This number sets all 3D scale.
- A static overhead camera is ideal for x/y; height (z) is the hard axis.

## Step 3: 2D tracking (verify before any 3D)

- **The cube is the primary signal.** SAM 2 with a **bounding-box prompt around the whole cube** in frame 0 (not a point, not a strip). Save `cube_mask_f0.png` and check it covers the cube.
- Hand tracking (MediaPipe) is secondary and unreliable from overhead when the wrist is cut off. Don't use hand data for the replay.
- **Check the coordinate mapping first.** If overlays look shrunk or shifted toward the top-left, the model ran on a resized frame and results weren't rescaled. Pixel = normalized × original (W, H), minus any padding offset added before inference.
- Output: `overlay.mp4` (mask drawn on every frame) and `cube_track.json` (center, width, height, area per frame).
- Grasp = first frame the cube moves; release = frame it stops.
- **Gate:** watch the overlay. The mask must be on the cube in every frame and follow it into the box. Don't proceed otherwise.

## Step 4: 2D → 3D (geometric, not neural depth)

Depth Anything V2 gives relative depth with unknown scale **and** shift; one scale factor isn't enough (reference run: the cube ended 20 cm "closer to the camera" than it started).

For a static overhead camera:
- x, y: pixels → meters using the cube size at frame 0 (reference: 166 px = 3.75 cm).
- Height: `h = Z0 × (1 − s0 / s_t)` where `s = sqrt(mask area)`, which is **rotation-invariant**. Bounding-box width inflates when the cube rotates or is partly covered and fakes a lift (reference: 12.8 cm fake vs 6.7 cm).
- Z0 is the camera-to-table distance. It can't be derived from cube size alone; it needs a focal-length estimate. The reference run used Z0 ≈ 0.434 m. Treat it as an assumption and state it.
- Smooth, clamp h ≥ 0, force h = 0 at grasp-start and release.
- **Gate:** displacement and lift must be plausible against the clip (reference: ~6.6 cm move, 6.7 cm lift raw, 6.4 cm after smoothing).

## Step 5: Replay on the Franka

Use the cube path only. Three modes, best last:
- **Fixed:** path in absolute coordinates. Breaks beyond ~±2 cm (the gripper has ~2 cm slack per side around a 3.75 cm cube).
- **Anchored:** shift the whole path to the cube's start. Breaks because the **drop point shifts too** and lands on the box wall.
- **Warped (use this):** start offset → cube's actual position, end offset → box center, blended linearly along the path. The video supplies the shape (lift, arc, timing); the sim supplies the endpoints.

Practical fixes from the reference run:
- Move the arm to home before anything can bump the cube.
- Add +1 cm z clearance during transport so the cube doesn't drag on the table.
- **Read the box center from the sim.** The reference `replay_final.py` hard-codes it, which breaks when the box position is randomized.
- Gripper yaw alignment (gripper yaw = cube yaw mod 90°) is unresolved: in the reference run it lowered success instead of raising it (see results). Suspected cause, not confirmed: yaw applied in the wrong order relative to the gripper-down rotation, which flips its direction. Print commanded vs. actual gripper yaw before relying on it.

## Step 6: Evaluate

- 20 trials per setting (50 for the final eval), fixed seeds, the same seeds across all modes.
- Table columns: trial, mode, result, failure type (missed grasp / hit wall / not in box / dropped), cube start, wall contact during transport.
- Wall contact is a diagnostic, not a failure, if the cube ends in the box.
- Reject invalid samples (off table, out of reach, cube and box < 5 cm apart) and report the rejection rate.

## Results from the reference run

| Setting | Fixed | Anchored | Warped | Warped + yaw | Residual RL |
|---|---|---|---|---|---|
| ±2 cm | 19/20 | 16/20 | 19/20 | – | – |
| ±3 cm | 12/20 | 16/20 | 20/20 | – | – |
| Anywhere on table | – | – | 35/50 | 23/50 | 0/50 |

"Anywhere on table" = cube and box positions sampled across the table with rejection sampling (~89% of samples rejected), cube yaw random. The 35/50 and 23/50 runs may not have used the same seeds, so don't compare them directly until rerun on seeds 0–49.

Warped failures (35/50 run): wall clip on entry 9, dropped 3, missed grasp 2, not in box 1.

## Open work: residual RL

First attempt (PPO, 400k steps, ~15 min, 8 envs) scored 0/50, mostly drops. Cause: reward hacking. Dropping ended the episode with a small penalty, so early drops "paid" more than surviving a long negative per-step distance penalty.

Proposed fixes (untested):
- Zero-action check: the RL env with all-zero actions must reproduce the baseline exactly.
- Don't terminate on drop; penalize each remaining step.
- Per-step reward `exp(−distance / 2 cm)`, success bonus +50.
- Start at "do nothing": zero-init final layer, initial log_std ≈ −2.
- Apply corrections only after the grasp closes.
- Compare against warped replay on the same held-out seeds.

## Verification checklist (run before reporting anything)

- `grep -rniE "<weld|eq_active|attach"` on the run folder returns nothing
- `success()` is False at t=0 on every trial
- Scene file unchanged from the agreed version
- Overlay video shows the mask on the cube in every frame
- Replay script loads `trajectory_3d.json` and builds waypoints from it
- Flat-path test: zeroing the lift makes the replay hit the wall (proves the video drives the motion; not yet run in the reference run)
- Per-trial table attached, seeds listed
