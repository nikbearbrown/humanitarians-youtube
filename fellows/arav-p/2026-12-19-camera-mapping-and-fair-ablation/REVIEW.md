# Review of NOTES.md and PROGRESS.md (Starscream, independent)

**Verdict: supported with changes.** Every number and date in PROGRESS.md reproduces. The Part A conclusion is correct and the camera math checks out. Part B is a much fairer comparison than weeks 5-6, but it is not "transport only": two undisclosed differences remain. The headline "the video path is worse" says more than the evidence does. Nothing was re-run at 50 seeds. My scripts wrote only to `/tmp`.

## 1. Numbers and dates (all confirmed)

| Item | PROGRESS / NOTES | My check |
|---|---|---|
| Period start | 2026-12-21 | `hash_before.txt` mtime and its `FROZEN_OK` stamp |
| Period end | 2026-12-23 | `aligned_missed_diag.log/.json` mtime |
| Run order | hash_before, then clean and aligned, then hash_after | file mtimes and `finished` fields match |
| NOTES / PROGRESS written | after the runs, on 2026-12-23 | file mtimes |
| Clean | 40; 1/5/4/0/0; failures 10 | same, recounted from the rows |
| Aligned v2 | 27; 10/4/8/0/1; failures 23 | same |
| Aligned v1 | 25; 10/4/10/0/1; failures 25 | same |
| Week 6 warped reference | 15; 6/4/20/5/0; in-box 29; wall passes 13 | same (`../2026-12-10-new-seeds-and-mapping-check/warped_200.json`) |
| Cube centre in box | 42 / 33 / 32 | same |
| Passes touching a wall | 7 / 13 / 11 | same |
| Paired, clean vs v2 | 24 / 16 / 3 / 7; p = 0.0044 | same; exact binomial p = 0.004425 |
| Missed-grasp diagnosis | 290-471 steps; 0.5-1.8 cm rise; 4.7-8.6 cm sideways | log: 290-471; 0.47-1.84; 4.73-8.61. Seeds match the 10 aligned misses. |
| Image quadrants, seeds 200-249 | TL 6 / TR 9 / BL 12 / BR 13 | `quadrant_by_yaw.json` same |
| Image quadrants, seeds 100-149 | 14 / 10 / 5 / 10 | same |
| Renders | 201 TL (yaw 40.0 deg), 202 BR (171.9 deg), 203 TL (-17.8 deg) | `video_view_renders.json` same |

Other checks:
- **Seeds:** all three JSONs cover seeds 200-249, 50 rows each.
- **Clean re-run vs week 6:** identical to `../2026-12-10-new-seeds-and-mapping-check/clean_200.json`. Every label matches, and the maximum pose difference is 0.0.
- **Week 5 quadrant counts:** NOTES calls the "flat and in (+,+)" filter an approximation. It selects exactly the 39 seeds that pass in `../2026-12-04-goal-eval-kit/2026-12-04-goal-results/clean.log`, so the 14/10/5/10 counts are exact. That caveat can be removed.

## 2. Kit integrity (confirmed)
- `shasum -a 256` of `evaluate.py`, `scene.xml` and `test_quadrants.py` matches `FROZEN.md` in full.
- `hash_before.txt` and `hash_after.txt` both show MATCH.
- The kit files were last modified before `hash_before.txt` was written, so the two-day gap between hash_before and the runs does not matter.
- The interim after-check cannot be verified, because it was overwritten.

## 3. Part B fairness

I diffed `warped_aligned.py` against `clean_motion_controller` (`../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py` lines 13-139). The following are the same in both:
- the 100-step start
- pre-grasp and grasp (500 + 500 steps)
- the close ramp and 200-step settle
- the cube-over-target aim
- the final hand height
- the place orientation
- the release ramp
- the lift-away and 1000-step settle
- the IK settings
- the 2000-step transport budget

`get_warped_trajectory` is a verbatim copy. The disclosed residuals (offset measured before the lift; one continuous path instead of re-planned segments) are accurate.

Differences that are not disclosed, or are misdescribed:
1. **Wrist rotation while the cube is still low.** v2 rotates in proportion to horizontal progress. That copies clean only if clean also moved sideways at table height, and it does not (clean holds the grasp orientation during its vertical lift). Because the warp moves sideways from the first step, v2 is already turning the hand when the cube is lost.
   - Fraction of the grasp-to-place rotation already applied at each diagnosed loss step: 0.15-0.24.
   - The missed-grasp mechanism is therefore confounded: sideways drag and wrist twist happen together. "Rotation schedule matches clean" is true only as an index, not physically.
2. **Descent is not the same.** PROGRESS says "aim, descent, release and step budget are the same as clean." Clean's descent is a vertical 500-step move. Aligned's descent is the end of the warped path, which arrives at an angle. Only the final pose is shared. Descent is part of what was replaced, so it should not be listed as shared.
3. **Speed profile.** Both use 2000 steps, but aligned follows a longer path, scaled by arc length, so the hand speed differs. This is minor and not mentioned.
4. **Cube-to-target distance.** NOTES says "roughly 15-45 cm". From `sample_env` on seeds 200-249 I get 15.8-55.7 cm (median 28.4).

Supporting evidence for the diagnosis:
- In the nominal warped path, the cube bottom reaches wall-top height after 15-29% of the transport (median 22%). Clean reaches it at 25%.
- So the lift timing is similar; what differs is the sideways motion (and rotation) during it. This is consistent with the drag explanation but does not separate it from the twist.

**v1 -> v2 disclosure** is adequate. Both files state that v2 was chosen after seeing v1. The choice does not change the conclusion: clean vs v1 has 17 clean-only and 2 aligned-only seeds, exact p = 0.0007. PROGRESS could say so in one line.

**Headline.** PROGRESS says "In this sim the video path is worse." Its own "Why" section, and NOTES, attribute the loss to the linear warp, possibly together with the twist (item 1), not to the human path shape. The supported claim is: "this warped implementation of the video path is worse than straight up/over/down (p = 0.004); whether the path shape itself is worse is untested."

## 4. Part A

**Camera math: verified.** I placed the cube at known offsets on seeds 201, 202, 203 and 210 and rendered segmentation images with the camera-mapping camera. I did not run the controller.
- An offset of +4 cm along `u` lands about 30 px **above** centre in the image.
- An offset along `r` lands about 29 px to the **right**.
- The camera matrix has determinant +1, so there is no mirroring.
- Box (+,+) projects to the quadrant the script reports in all four seeds (201 TL, 202 BR, 203 TL, 210 BL).
- In the PNGs, the cube visibly sits in the labelled quadrant for seeds 201 and 202.

**Camera orientation from the clip: reasonably justified, judged by eye.**
- In `_clip_montage.jpg` and `_source_montage.jpg`, the box edges are parallel to the image edges.
- The hands enter from the sides and the bottom, never across the top edge, and the box is plain and symmetric. The cube ends top-left in f79.
- "Near-overhead" is plausible but not measured, which NOTES already says.

**Anchor sensitivity.** "Image up = world +x" is a simplification. The robot base is at the origin, and the box is placed at x 0.3-0.7, y +/-0.2. Using the radial direction from the base instead changes 3 of 40 passes (seeds 223, 239, 245), giving TL 7 / TR 9 / BL 13 / BR 11. The conclusion does not change.

**Conclusion: correct.** The kit's target is box-frame (+,+), box yaw is uniform over +/-180 deg, and the clip's box is symmetric. The image quadrant therefore varies with yaw, and the clip cannot pick a box side. 6/40 is not significantly different from 25% (p = 0.20).

**Implications for weeks 4-6: correctly stated, with three refinements.**
- (a) NOTES says "6/50 trials ... about chance". PROGRESS gives 6/40 passes. Use one consistent framing: under a camera-frame definition, clean would score about 6/50 on seeds 200-249 and 14/50 on seeds 100-149.
- (b) Week 5's statement that "the video's real contribution ... is the goal (top-left quadrant)" no longer holds as written, because the kit's goal is a box corner, not the video's top-left. Say so explicitly.
- (c) "The clean planner would follow either definition" is plausible, since the target is a parameter, but it has not been tested for a per-seed camera-frame target. Mark it as expected, not shown.

## 5. Files
All 37 other files in the folder are linked from PROGRESS.md and exist. `REVIEW.md` was a dead link until this file was written. PROGRESS.md does not link itself, which is fine.

## Required changes
1. PROGRESS "What was done": remove "descent" from the list of things shared with clean. Add the wrist-rotation-during-drag difference (0.15-0.24 of the rotation applied at the loss step) to NOTES' residuals and to the "Why" section as a confound.
2. Reword the headline to "this warped video path (linear end-correction) is worse than clean, p = 0.004; path shape vs warp vs wrist twist not separated."
3. Add one line saying that v1 gives the same conclusion (clean vs v1 p = 0.0007), so the post-hoc choice does not drive the result.
4. NOTES: change "roughly 15-45 cm" to 16-56 cm (median 28). Add a short note on the speed difference.
5. NOTES Part A: drop the caveat that the week 5 pass set is approximated; the filter equals the logged pass set exactly. Make the 6/40 vs 6/50 framing consistent.
6. State the anchor sensitivity: with a radial anchor TL is 7/40, so the conclusion is unchanged.
7. Add to the implications that week 5's "the video's contribution is the goal" is not supported under the kit's definition. Mark "clean would follow either definition" as untested.

## Not verified
- The interim after-check (overwritten).
- Whether the clip is mirrored, and the overhead angle; both were judged by eye.
- Whether seeds 200-249 were seen during development.
- Whether the twist or the drag causes the missed grasps. That needs a lift-first or rotate-after-lift run, which I did not perform.
- The diagnosis values in `aligned_missed_diag.log`. I checked them against the log but did not re-simulate them.
