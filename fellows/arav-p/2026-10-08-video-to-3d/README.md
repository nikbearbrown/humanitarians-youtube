# Video to 3D

## Question
Can we turn the human clip into a 3D cube trajectory?

## What was done
- SAM 2 cube track; MediaPipe for the hand (first replaced by a skin-colour heuristic whose numbers were fabricated, later redone).
- Depth Anything V2 dropped for geometric projection: 166 px = 3.75 cm, height from apparent cube size, sqrt(mask area) for rotation invariance.

## Finding
Cube displacement 6.59 cm, max lift 6.71 cm; hand marked unreliable. Status: Valid (the heuristic hand numbers are Superseded).

## Files
- `run_pipeline.sh`: runs the two steps
- `extract_cube_track_features.py`: SAM 2 cube tracking
- `compute_3d_geometric_v2.py`: geometric 2D-to-3D lift
- `trajectory_3d.json`: output, read by the replay and RL subfolders
- `trajectory_3d_plot.png`: 3D path plot
- `notes.md`: agent notes

Archival copy: scripts use the paths of the workspace they ran in (`runs/phaseN/...`) and are not expected to run from this folder.
