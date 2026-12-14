# Week 4: goal eval kit

## Question
Does text-only still succeed when the goal is a specific quadrant?

## What was done
- Built and froze `eval_kit_goal/` (12 x 12 cm static box, success = flat and at rest in the top-left quadrant).
- Checked labels with `test_quadrants.py` (caught an old-bounds bug before freezing); ran the unchanged text-only controller on seeds 100-149.

## Finding
Text-only 11/50: every cube at the box centre (median 0.44 mm), so the quadrant is chance (25%). The top-left mapping is an assumption. Status: Valid.

## Files
- `eval_kit_goal/`: frozen quadrant kit; `FROZEN.md` has hashes and both include-path changes
- `NOTES.md`: full notes
- `text_only.py`: byte-identical copy of the text-only controller
- `run_text_only.py`: runner for seeds 100-149
- `run_text_only.log`: 11/50 log
- `local_pos_exact.json`: final cube poses
- `test_quadrants.log`: label check

Archival copy: scripts use the paths of the workspace they ran in and are not expected to run from this folder. Runnable versions: `../controllers/` and `../pipeline/`.
