# Week 3: regenerated trajectory and planner gap

## Question
Does a real video trajectory help warped replay, and why does the clean planner trail text-only?

## What was done
- Rebuilt the trajectory from `../2026-11-12-goal-extraction-bug/tracks.json` with provenance in the file.
- Ran warped replay with no arc; diffed the clean planner against text-only; tried a one-line fix.

## Finding
New trajectory: 7.84 cm peak, 7.90 cm lift. Warped, no arc: 11/50 (trajectory and arc changed together). Clean planner put the hand, not the cube, over the box; cube-over-target fix: 38 -> 41/50. Status: Valid.

## Files
- `NOTES.md`: full notes
- `make_traj.py`: builds the trajectory
- `trajectory_3d.json`: regenerated trajectory (read by Week 5)
- `run_warped_noarc.py`: warped replay without arc
- `warped_noarc.txt`: 11/50 log
- `clean_diag.py`: clean-planner diagnostics
- `clean_diag.txt`: diagnostic output
- `run_clean_fix.py`: one-line fix
- `clean_fix.txt`: 41/50 log

Archival copy: scripts use the paths of the workspace they ran in and are not expected to run from this folder. Runnable versions: `../controllers/` and `../pipeline/`.
