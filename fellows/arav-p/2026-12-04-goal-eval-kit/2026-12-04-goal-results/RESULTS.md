# Week 5 – goal kit (12x12 cm box, top-left quadrant), seeds 100-149

Kit: `eval_kit_goal/`, frozen and unmodified (file hashes match FROZEN.md; there is no git history, so this is a file-level check only). Runner: `week05/run_goal.py` overrides `range` inside the evaluate module so seeds 100-149 run (confirmed by logs); kit logic is unchanged. Target = top-left quadrant centre = box-frame (+0.03, +0.03) m via the kit's TOP_LEFT_SIGNS. Numbers re-derived from logs by Starscream (review in `week05/REVIEW.md`); the simulator was not re-run in review.

| Controller | Success | Missed grasp | Dropped | Hit wall | Landed outside | Wrong quadrant (evaluator label)** | Cube centre inside box at end* |
|---|---|---|---|---|---|---|---|
| Text-only (week04, no quadrant knowledge) | 11/50 | 0 | 0 | 0 | 0 | 39 | 50 |
| Warped replay (regenerated trajectory, no arc, end = TL centre, hand-aimed) | 17/50 | 5 | 4 | 24 | 0 | 0 | 32 |
| Clean-motion planner (TL centre, cube-over-target fix) | 39/50 | 1 | 3 | 7 | 0 | 0 | 45 |

*Cube centre |x|,|y| < 6 cm in the box frame. This includes cubes lying on a wall, so it is not evidence of correct placement.
**Labels are priority-ordered, so "Hit wall" can hide a wrong quadrant. Among failed trials, final poses inside the box but outside the top-left quadrant: clean 2 (seeds 117, 146), warped 10, all labelled "Hit wall on entry". Hit-wall can also hide perched/tilted/not-at-rest outcomes, and many passes touch the wall too (clean 6, warped 15), so the hit-wall column counts wall contact that coincided with failure.

## What it shows
With these implementations, the clean-motion planner scored 39/50, warped replay 17/50 and text-only 11/50. Text-only puts every cube at the box centre (median error under 1 mm), so its 11/50 is chance for a quadrant (25%) and reflects the kit needing a goal text-only lacks. The 39 vs 17 gap is large; 11 vs 17 is not distinguishable (a 50-trial binomial interval is about ±11 points).

**This is not an ablation of the video, so we cannot say whether the video helps.** The two new controllers differ in several ways at once, and none was isolated: (1) the clean planner aligns the **cube** with the target using the measured cube-in-gripper offset (the one-line fix from week 3), while warped aims the **hand** at the target, so any grasp offset pushes the cube toward a wall; this plausibly explains much of the 24 wall hits, but I did not quantify it; (2) different descent and release (slow dedicated descent vs blended descent along the video path; full vs partial opening); (3) different settle waits; (4) the warped trajectory ends at frame 31, before the cube comes to rest, and has no carry arc; (5) the trajectory's x/y are image-axis pixel offsets added to the world frame without any camera-to-world or box-yaw rotation, so the video's shape enters unrotated. It is also unknown whether the clean planner's fix was chosen after looking at seeds 100-149 (a possible selection effect). What the video clearly supplied is the goal (top-left quadrant), which both controllers use.

Other caveats: the top-left = (+x,+y) mapping is an assumption stated in `evaluate.py`, not derived, and it applies to every number in the table including text-only; the effect of flipping it was not run (the box is square with random yaw, so I expect similar scores for the two new controllers, untested). One seed set, no confidence intervals beyond the rough binomial figure above.

## Next step (not done)
Apply the cube-over-target offset to the warped controller and rerun; only then compare the video trajectory against a flat path on equal footing.

## Files
week05/run_goal.py, clean.log, warped.log, local_clean.json, local_warped.json, RESULTS.md, REVIEW.md. eval_kit_goal/ untouched.
