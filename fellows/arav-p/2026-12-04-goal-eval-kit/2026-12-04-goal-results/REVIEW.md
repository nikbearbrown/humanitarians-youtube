# Review of week05/RESULTS.md (Starscream, independent)

**Verdict: supported with changes.** The numbers are correct. The headline "clean 39/50 > warped 17/50" holds as a comparison of two controllers as built. The causal claim "the video did not help" and one sentence about wrong quadrants are not supported as written.

## What I checked

1. **Counts (verified).** I parsed the table rows in each log. Each log has exactly seeds 100-149.
   - `clean.log`: 39 Pass. Failures: hit wall 7, dropped 3, missed grasp 1. This matches the table.
   - `warped.log`: 17 Pass. Failures: hit wall 24, dropped 4, missed grasp 5. This matches.
   - `week04/run_text_only.log`: 11 Pass, 39 Wrong quadrant. This matches.
2. **Kit frozen (verified at the file level).** `shasum -a 256` of `evaluate.py`, `scene.xml` and `test_quadrants.py` matches FROZEN.md for all three files.
   - Limits: there is no git repository, so I cannot show FROZEN.md itself was not edited. I did not re-run `test_quadrants.py`.
   - `run_goal.py` line 10 only replaces `range` inside `evaluate` when called as `range(50)`. Other `range` calls are untouched. The seeds run are 100-149, confirmed by the logs and by the keys of `local_*.json`.
   - It changes the evaluation seeds only, not the kit's logic.
3. **Target.**
   - Both controllers use `QC = 0.03*TOP_LEFT_SIGNS`. The clean planner uses it as `local_target`, and the warped controller uses it in `target_drop_pos`.
   - The mapping is an assumption stated in evaluate.py ("NOT derived"). A flipped mapping changes the success region for all three controllers equally. I expect the two new controllers to score about the same, because the box is square and its yaw is random. I did not test this.
   - The risk is external validity: the numbers might not mean "top-left in the video".
   - The text-only 11/50 would also change with a flipped mapping.
4. **"Cube inside box" column (reproduced).** Using `local_*.json` with the criterion |x|,|y| < 0.06, I get clean 45, warped 32, text-only 50 (`week04/local_pos_exact.json`). All match.
   - The JSON positions agree with the log positions to within 5e-4 (rounding).
   - The criterion is the cube centre only. A cube centre 5.9 cm from the box centre is on the wall (the cube is 3.75 cm wide). The column therefore overstates "inside".
5. **Wrong-quadrant column (problem).** The evaluator assigns labels in priority order: missed grasp, then dropped, then hit wall, and only then in-box or wrong-quadrant. "Wrong quadrant: 0" for both new controllers is therefore a labelling artefact.
   - From the final poses of failed trials that ended inside the box but outside the top-left quadrant: clean has 2 (seeds 117, 146) and warped has 10 (104, 112, 114, 117, 121, 136, 143, 146, 148, 149). All of these are labelled "Hit wall on entry".
   - So "it never lands in the wrong quadrant" is not shown. It is trivially true for passes. Of the clean failures, 2 ended in a non-target quadrant.
   - The hit-wall label also masks other causes. Of the failed trials ending inside the box in the target quadrant, 4 clean and 5 warped carry that label. These cannot be told apart from perched, tilted or not-at-rest outcomes.
   - Wall contact is also common in passing trials: 6 clean and 15 warped passes have Hit Wall = True. So "24 wall hits" counts wall contact that coincided with failure, not wall contact as such.

## Is clean vs warped a fair test of "video did not help"? No.

I read both controllers in `run_goal.py`. They differ in all of these:
- **Cube-over-target fix.** Clean aligns the **cube** with the target (line 112). Warped aims the **hand** at the target (`end_pos_hand = target_drop_pos + offset_h`), so any grasp offset between hand and cube moves the cube toward a wall. Evidence that this matters: warped passes end at lower local x and y (for example seeds 100 and 101: 0.012/0.003 and 0.041/0.020, against clean 0.020-0.039 in x and 0.022-0.038 in y). I did not quantify this across all 50 trials.
- **Settle waits.** Both have waits, but they differ (clean: 200 steps after grasp, 1000 at the end; warped: 1000 after grasp, 500 after release, 1000 at the end, and none between trajectory waypoints beyond 100 IK steps each). RESULTS.md's "warped has no settle waits" is not accurate as worded.
- **Descent.** Clean has a dedicated slow descent to 0.034 m. Warped uses a blended descent along the video path.
- **Release.** Clean releases at the floor and lifts away. Warped opens the gripper partially (to 160) after the trajectory.
- **End of trajectory.** The warped trajectory ends at frame 31, before the cube comes to rest.
- **No carry arc.**
- **Coordinate frame.** `trajectory_3d.json` x and y are image-axis pixel offsets (`xy_convention`). They are added as world offsets with no box-yaw or camera-to-world rotation. Only the end point is pinned by the warp. The "video shape" therefore enters in an unrotated frame, so the test does not clearly test the video's motion.

None of the differences was isolated. The clean planner's "ONE-LINE FIX" was applied to one controller only. I cannot tell from the files whether it was tuned after seeing seeds 100-149. That is a possible selection effect and should be stated.

The defensible claim is: "with this implementation, the warped replay scored 17/50 and the clean planner 39/50. We did not isolate the video's contribution." Given the missing warped fix, this is a comparison of two different pipelines, not an ablation of the video.

## Required changes

1. Remove or rewrite the bolded "**the video did not help here**" and "the video's real contribution… is not the motion". Replace with the claim above. The caveat paragraph exists but contradicts the bold text.
2. State that the cube-offset fix was applied to the clean planner only. Either apply the same fix to warped and rerun (best), or label the comparison unfair in the table. Say whether the clean planner was tuned or fixed after looking at seeds 100-149.
3. Change "it never lands in the wrong quadrant": say instead that the evaluator reports 0 Wrong quadrant, but that the label is masked by Hit wall. Add the counts of non-top-left in-box finals (clean 2, warped 10), or relabel the column "Wrong quadrant (evaluator label)".
4. Note that the Hit-wall count is a priority-ordered label, that it can hide perched/tilted/not-at-rest outcomes, and that many passes also touch the wall (clean 6, warped 15).
5. Define "inside box" in the footnote: cube-centre |x|,|y| < 6 cm, which includes cubes lying on the wall. Do not use it as evidence of correct placement.
6. Say that the top-left mapping is an assumption that applies to every number in the table, including text-only, and that the text-only 11/50 result also depends on it. State that the effect of flipping was not run.
7. Add that the warped trajectory's x and y are in image axes, added without rotation into the world frame.
8. Say that no controllers were re-run in this review (I only re-derived numbers from the logs and JSON), and that there is no git history to prove the freeze.
9. Keep the existing caveats on a single seed set and no confidence intervals. For scale, a 50-trial binomial interval is about ±11 points at 39/50, so the 39 vs 17 gap is large and 11 vs 17 is not distinguishable.

## Not verified

- Whether the kit is unmodified beyond the freeze-time hashes.
- Whether the (+x,+y) = top-left mapping is correct.
- Whether the clean planner was tuned on seeds 100-149.
- Trial outcomes themselves. I did not re-run the simulator.
