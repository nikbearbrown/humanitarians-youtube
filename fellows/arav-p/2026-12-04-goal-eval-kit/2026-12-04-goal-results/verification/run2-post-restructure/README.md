# Verification run 2 (after the restructure into fellows/arav-p)

Re-ran the three controllers, unchanged, from `fellows/arav-p/controllers/` on the frozen `eval_kit_goal` (now in `2026-12-04-goal-eval-kit/`), seeds 100-149.

- **Environment:** conda env `franka` (Python 3.11.17, MuJoCo 3.17.0, mink); Menagerie Franka via `fellows/arav-p/third_party/mujoco_menagerie` (local symlink, gitignored)
- **Command** (run from `/tmp`, outside the repo, all three in parallel; paths relative to `fellows/arav-p/`):
  ```bash
  export PYTHONDONTWRITEBYTECODE=1
  R=2026-12-04-goal-results/verification/run2-post-restructure
  python controllers/clean_planner.py > $R/clean_planner.log 2>&1 &
  python controllers/warped_replay.py > $R/warped_replay.log 2>&1 &
  python controllers/text_only.py     > $R/text_only.log 2>&1 &
  wait
  ```
- **Kit check:** sha256 of `eval_kit_goal/evaluate.py`, `test_quadrants.py` and `scene.xml` matched `eval_kit_goal/FROZEN.md` before and after the run (for `scene.xml`, the latest path-change hash recorded there).

## Results

| Controller | This run | Original | Failures (this run) |
|---|---|---|---|
| Clean-motion planner | 39/50 | 39/50 (`../../clean.log`) | 1 missed grasp, 3 dropped, 7 hit wall |
| Warped replay | 17/50 | 17/50 (`../../warped.log`) | 5 missed grasp, 4 dropped, 24 hit wall |
| Text-only | 11/50 | 11/50 (`../../../run_text_only.log`) | 39 wrong quadrant |

Every seed has the same pass/fail result and failure label as the original logs. The final box-frame cube poses are identical to the original JSONs (max difference 0.0 m). Nothing was adjusted.

## Files
- `clean_planner.log`, `warped_replay.log`, `text_only.log`: full per-seed tables
- `clean_planner.json`, `warped_replay.json`, `text_only.json`: final box-frame cube position (x, y, z in m) per seed
