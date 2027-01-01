# Goal Provenance and Named Corner: Plan (written before any run; not edited after results)

Seeds: v2/v3 seeds 300-349 throughout. Kits v1 (`../2026-12-04-goal-eval-kit/eval_kit_goal/`) and v2 (`../2026-12-23-kit-v2-goal-and-lift-first/eval_kit_goal_v2/`) are hashed at start and end; neither is edited.

## Part 0 - cleanup
- 7/40 radial figure: write `radial_up_count.py`, which recomputes the camera-mapping image quadrant of the 40 clean passes (seeds 200-249, `../2026-12-19-camera-mapping-and-fair-ablation/clean_200.json` final poses + box pose from `sample_env`) with up = radial direction from the base, snapped to the nearest box axis. If it gives 7/40 -> link it from the camera-mapping and kit-v2 files. If it gives another number -> replace 7/40 with the reproduced number everywhere and say so. If it can't be reproduced -> remove the figure everywhere.
- Add "iteration, not calendar week" + real start/end times to the camera-mapping and kit-v2 PROGRESS.md.
- Ensure ../2026-12-23-kit-v2-goal-and-lift-first/PROGRESS.md does not present 46/50 (v2) as an improvement over 40/50 (v1).
- Starscream re-checks current kit-v2 NOTES/PROGRESS -> "Re-check (goal provenance)" in ../2026-12-23-kit-v2-goal-and-lift-first/REVIEW.md.

## Part A - goal provenance (reading, plus re-running any clip->goal script)
Trace the signs and the 0.03 separately, with file:line, timestamps, and whether each value is computed from clip data or typed in.
- If a script turns clip frames into the quadrant signs used by the clean planner -> rerun it from scratch in  and do Part B.
- If the signs are typed (assumption/convention) and no code connects clip data to them -> state that plainly, write no such code, and **skip Part B**.
- Intermediate cases (code computes something from the clip, e.g. a pixel offset, but nothing passes it to the goal) count as "no code turns clip data into the goal"; Part B is skipped.

## Part B - mirror test (only if Part A finds clip->goal code)
Flip LR / flip TB / rotate 180 deg copies of the frames; run extraction unchanged. Expected if the goal truly comes from the video: TL, TR, BL, BR. Then run the clean planner with each extracted goal on v2 seeds 300-349 and compute final quadrants from saved final positions.
- Extraction follows the flips -> the goal is video-derived. It doesn't follow (same answer for all) -> the goal is not video-derived, regardless of what the code claims.

## Part C - text names the corner
Text-only (`../2026-12-04-goal-eval-kit/text_only.py`) is not goal-conditioned: `controller_fn(model, data)` takes no goal. Plan: parse the corner phrase from the text ("top-left") with a fixed phrase list, ground it with `../2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.target_local`, and pass it to text_only through a copy in this folder that changes only the drop target (box centre -> box centre + box_mat @ goal). The diff goes in NOTES.
- Compare with kit-v2 clean (../2026-12-23-kit-v2-goal-and-lift-first/clean_300.json), same seeds: head-to-head and exact McNemar.
- Text+corner ~ clean (p >= 0.05) -> once the corner is named and grounded the same way, the clean planner's "video" goal adds nothing over text. Clean significantly better -> the difference is controller mechanics, not the goal source (both get the same goal). Text+corner significantly better -> same conclusion in reverse.
- Also reported under v2 (no margin), 2 mm margin and v3 (Part D), since the no-margin score is what produced text-only's artifact in the kit-v2 work.

## Part D - eval_kit_goal_v3 (scoring margin)
Copy v2; change only success(): all four footprint corners of the cube (half-size from the cube geom `size` in the model, orientation from cube xmat) inside the target quadrant. Checks: t=0 false for all 50 seeds; cube at target-quadrant centre passes; at box centre fails; straddling each midline fails. Freeze (hash) before scoring and after.
- Re-score saved final positions of all kit-v2 runs and this work's runs. The kit-v2 runs saved only the cube centre (no orientation) -> use the centre-based rule (centre >= half cube width from both midlines) for them, stated as such. For this work's runs I will also save the cube orientation so the full v3 rule applies.
- Report each controller at no margin / 2 mm / v3. Predicted: text-only (no corner) ~ 0 under 2 mm and v3; clean stays high. If clean also drops sharply under v3 -> its placement is near the midline and the v2 scores overstate placement skill.
