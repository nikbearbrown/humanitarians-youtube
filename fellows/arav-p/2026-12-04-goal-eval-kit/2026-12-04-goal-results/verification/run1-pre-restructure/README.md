# Verification run 1 (before the restructure)

Paths below are as they were in the pre-restructure layout (`controllers/` and `eval_kit_goal/` at the repo root). Run 2 repeats this from the current layout.

Re-ran the three controllers, unchanged, from this repo layout on the frozen `eval_kit_goal`, seeds 100-149.

- **Environment:** conda env `franka` (Python 3.11.17, MuJoCo 3.17.0, mink); Menagerie Franka via `third_party/mujoco_menagerie` (local symlink, gitignored)
- **Command** (run from `/tmp`, i.e. outside the repo, all three in parallel):
  ```bash
  export PYTHONDONTWRITEBYTECODE=1
  python controllers/clean_planner.py > verification/clean_planner.log 2>&1 &
  python controllers/warped_replay.py > verification/warped_replay.log 2>&1 &
  python controllers/text_only.py     > verification/text_only.log 2>&1 &
  wait
  ```
- **Kit check:** sha256 of `eval_kit_goal/evaluate.py`, `test_quadrants.py` and `scene.xml` matched `eval_kit_goal/FROZEN.md` both before and after the run (for `scene.xml`, the path-change hash recorded there).

## Results

| Controller | This run | Original | Failures (this run) |
|---|---|---|---|
| Clean-motion planner | 39/50 | 39/50 (`part2_research/week05/clean.log`) | 1 missed grasp, 3 dropped, 7 hit wall |
| Warped replay | 17/50 | 17/50 (`part2_research/week05/warped.log`) | 5 missed grasp, 4 dropped, 24 hit wall |
| Text-only | 11/50 | 11/50 (`part2_research/week04/run_text_only.log`) | 39 wrong quadrant |

Seed-by-seed, every seed has the same pass/fail result and failure label as the original logs. The final box-frame cube poses are identical to the original JSONs (`week05/local_clean.json`, `week05/local_warped.json`, `week04/local_pos_exact.json`; max difference 0.0 m). Nothing was adjusted.

## Files
- `clean_planner.log`, `warped_replay.log`, `text_only.log`: full per-seed tables
- `clean_planner.json`, `warped_replay.json`, `text_only.json`: final box-frame cube position (x, y, z in m) per seed
