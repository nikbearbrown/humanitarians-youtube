# Week 5: goal results

## Question
On the goal kit, how do the clean planner and warped replay compare when both target the video's quadrant?

## What was done
- Ran both controllers (`run_goal.py`) on seeds 100-149; independent review by Starscream (`REVIEW.md`).
- Re-ran all three controllers from the repo layout twice (before and after the restructure) in `verification/`.

## Finding
Clean planner 39/50, warped replay 17/50, text-only 11/50. Not an ablation of the video; see the caveats in `RESULTS.md` and `../../RESULTS.md`. Both verification runs reproduced every seed exactly. Status: Valid.

## Files
- `RESULTS.md`: week results
- `REVIEW.md`: independent review
- `run_goal.py`: runner for both controllers
- `clean.log`: 39/50
- `warped.log`: 17/50
- `local_clean.json`: final cube poses
- `local_warped.json`: final cube poses
- `verification/`: two re-runs with logs, JSONs and READMEs

Archival copy: scripts use the paths of the workspace they ran in and are not expected to run from this folder. Runnable versions: `../../controllers/` and `../../pipeline/`.
