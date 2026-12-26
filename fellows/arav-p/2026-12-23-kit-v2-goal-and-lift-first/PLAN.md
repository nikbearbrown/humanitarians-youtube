# Kit v2 Goal and Lift-First Warp: Plan (written before any run; not edited after results)

## Kit
- `eval_kit_goal_v2/` = copy of `../2026-12-04-goal-eval-kit/eval_kit_goal/` with two changes: box yaw limited to +/-`YAW_LIMIT_DEG` = 30 deg (single constant), and the target quadrant chosen per seed as the box-inner corner that projects to the image top-left of the camera-mapping overhead camera.
- Camera (the camera-mapping "away from the robot" convention, unsnapped): 0.45 m above the box centre, looking straight down; image up = world (1, 0, 0), image right = up x z = world (0, -1, 0). Target = the corner whose projected pixel is left of and above the image centre (exactly one must qualify).
- Checks (`kit_v2_checks.txt`): success false at t=0 for all seeds 300-349; cube placed by sim state in each of 4 corners: target passes, others fail, for all 50 seeds; 5 renders with the target marked. Then freeze (hashes in `kit_v2_hashes.txt` before and after the controller runs). v1 is hashed before/after the week.

## Runs (v2, seeds 300-349, one run each)
1. Clean planner (../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py, unedited), target from `goal_from_camera.py`.
2. Aligned warped (../2026-12-19-camera-mapping-and-fair-ablation/warped_aligned.py, unedited, default ROT_SCHEDULE=xy), same target function.
3. Text-only (../2026-12-04-goal-eval-kit/text_only.py, unedited), the same text as Week 6: "put the cube in the box." It names no corner, so nothing is grounded and it gets no goal.
4. Part C, after 1-3: `warped_liftfirst.py` and `warped_liftfirst_rotafter.py` (copies of warped_aligned.py).
Target injection is done in wrappers (set the controller's goal argument per seed), so no controller code is copied unless it has to be. No controller reads the kit's target.

## Decision rules (fixed now)
- **"The video adds the goal"**: clean (goal = video top-left via the camera) beats text-only (no goal) with exact McNemar p < 0.05 **and** at least 15 more successes out of 50. Text-only is expected near chance (<= ~25%) because it places at the box centre.
- **"It doesn't"**: p >= 0.05 or a difference under 15.
- Caveat stated in advance: this tests whether the *goal* derived from the clip (through the camera-mapping convention) is usable. It does not validate the mapping itself (image-up anchor and no mirroring are assumptions from the camera-mapping work).
- **Video path (motion) vs straight path**: clean vs aligned warped, McNemar. If warped is not better (p >= 0.05 or warped <= clean), the video motion adds nothing beyond the goal.
- **Part C**: compare missed-grasp counts against aligned warped (descriptive). If lift-first removes most missed grasps, the drag explains them; if only rotate-after-lift does, the twist does.
- Any code change after seeing a result: keep both runs, label the later one.
