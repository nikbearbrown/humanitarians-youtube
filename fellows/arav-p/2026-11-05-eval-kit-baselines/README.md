# Eval kit and baselines

## Question
On a frozen single-cube kit, how do text-only, warped replay and a clean-motion planner compare?

## What was done
- Froze `eval_kit/` (one 3.75 cm cube, 6 x 6 cm box with 3 cm walls, randomized poses).
- Ran three controllers on seeds 100-149 (warped also on 0-49).

## Finding
Text-only 50/50 (Valid); clean-motion planner 38/50 (Valid); warped replay 17/50 and 14/50 on seeds 0-49 (Superseded: flat trajectory plus a hard-coded arc).

## Files
- `eval_kit/`: frozen kit; `FROZEN.md` records the two include-path changes
- `text_only/`: `controller.py`, `evaluate_100.py`, `run_100.py`, `eval_100_results.txt` (50/50)
- `warped_replay/`: `run_eval_100.py` (17/50, seeds 100-149), `run_eval.py` + `final_eval_output.txt` (14/50, seeds 0-49), `trajectory_3d_flat_old.json` (the flat trajectory they read)
- `clean_planner/`: `run_eval_final.py`, `run_output.txt` (38/50), `results.md`

Archival copies: scripts use the original workspace paths and are not expected to run from this folder. The kit itself loads from here.
