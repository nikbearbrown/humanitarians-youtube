# Results

## Headline: goal kit (`eval_kit_goal`), seeds 100–149

12 × 12 cm static box; success = cube flat and at rest in the **top-left quadrant** (the video's goal). Kit frozen: hashes in `2026-12-04-goal-eval-kit/eval_kit_goal/FROZEN.md`, with only the Menagerie include path changed since. Logs: `2026-12-04-goal-eval-kit/2026-12-04-goal-results/{clean,warped}.log`, `2026-12-04-goal-eval-kit/run_text_only.log`.

| Controller | Success | Missed grasp | Dropped | Hit wall | Wrong quadrant (evaluator label)** | Cube centre inside box at end* |
|---|---|---|---|---|---|---|
| Clean-motion planner, targeting the video's quadrant (`controllers/clean_planner.py`) | **39/50** | 1 | 3 | 7 | 0 | 45 |
| Warped replay of the video trajectory (`controllers/warped_replay.py`) | **17/50** | 5 | 4 | 24 | 0 | 32 |
| Text-only, "put the cube in the box." (`controllers/text_only.py`) | **11/50** (chance) | 0 | 0 | 0 | 39 | 50 |

\*Cube centre |x|, |y| < 6 cm in the box frame. This includes cubes lying on a wall, so it is not evidence of correct placement.
\*\*Labels are priority-ordered (missed grasp -> dropped -> hit wall -> in box or wrong quadrant), so "Hit wall" can hide a wrong quadrant. Among failed trials, finals inside the box but outside the top-left quadrant: clean 2 (seeds 117, 146), warped 10, all labelled "Hit wall on entry". Many passes also touch the wall (clean 6, warped 15).

Text-only puts every cube at the box centre (median 0.44 mm), so which quadrant it lands in is mm-scale noise: 11/50 matches chance (25%). A 50-trial binomial interval is about ±11 points, so 39 vs 17 is a large gap, while 11 vs 17 can't be told apart.

### Caveats (from `2026-12-04-goal-eval-kit/2026-12-04-goal-results/REVIEW.md`)
- **The quadrant mapping is an assumption.** `eval_kit` has no camera, so "top-left in the video" = box-frame (+x, +y) (`TOP_LEFT_SIGNS`) was assumed, not derived. This applies to every number in the table, including text-only. The effect of flipping the mapping was not run.
- **Clean vs warped is not an ablation of the video.** The two controllers differ in several ways at once, and none was isolated:
  - The cube-over-target fix is applied to the clean planner only; warped aims the hand.
  - Descent and release differ.
  - Settle waits differ.
  - The warped trajectory ends at frame 31, before the cube comes to rest, and has no carry arc.
  - The trajectory's x/y are image-axis offsets added to the world frame without rotation.

  What the video clearly supplied is the goal (the quadrant), which both use.
- **Possible selection effect on seeds 100–149.** The files don't show whether the clean planner's fix was chosen after looking at these seeds. One seed set was used, and there are no confidence intervals beyond the rough binomial figure.
- **The goal is hard-coded from the Week 1 analysis.** Both controllers target the quadrant centre (`QC = 0.03*TOP_LEFT_SIGNS`), taken from Week 1's resting-pose analysis (-2.17 / -2.20 cm, top-left). It is not extracted from the video at run time.
- No controller was re-run in the review; it re-derived the numbers from logs and JSON. There is no git history to prove the freeze beyond file hashes.

## Earlier: single-cube kit (`eval_kit`)

One 3.75 cm cube; closed box with 3 cm walls and a 6 × 6 cm inner area; success = cube inside, flat, at rest.

| Controller | Seeds | Success | Failures | Status | Source |
|---|---|---|---|---|---|
| Text-only scripted | 100–149 | 50/50 | none | Valid | `2026-11-05-eval-kit-baselines/text_only/eval_100_results.txt` |
| Clean-motion planner (hand over box centre) | 100–149 | 38/50 | 8 landed outside, 3 hit wall, 1 missed grasp | Valid | `2026-11-05-eval-kit-baselines/clean_planner/run_output.txt` |
| Clean-motion planner + cube-over-target fix | 100–149 | 41/50 | 7 landed outside, 1 dropped, 1 missed grasp | Valid | `2026-11-26-regenerated-trajectory-planner-gap/clean_fix.txt` |
| Warped replay, regenerated trajectory, no arc | 100–149 | 11/50 | 28 hit wall, 4 missed grasp, 4 dropped, 3 landed outside | Valid (trajectory and arc changed together) | `2026-11-26-regenerated-trajectory-planner-gap/warped_noarc.txt` |
| ~~Warped replay~~ | 100–149 | ~~17/50~~ | 21 hit wall, 6 dropped, 3 missed grasp, 3 landed outside | Superseded: flat trajectory (z = 0) + hard-coded 10 cm arc | Week 2 |
| ~~Warped replay~~ | 0–49 | ~~14/50~~ | 25 hit wall, 8 dropped, 2 landed outside, 1 missed grasp | Superseded: same flat trajectory + arc | `2026-11-05-eval-kit-baselines/warped_replay/final_eval_output.txt`, Week 2 |

Phase 5's warped 35/50 and warped + yaw 23/50 (own randomization, not `eval_kit`) are from the phase 5 notes; the producing script and seeds were not identified, so they are not reproducible. Superseded by the Week 5 results above.
