# 4-cube skill test

## Question
Can the skill place four cubes into a 2 x 2 box from the video trajectory?

## What was done
- `run_trials.py` replays `trajectory_3d.json` four times per trial and records a demo; 10 trials.

## Finding
10/10 trials with 4/4 cubes. The "video-driven" claim is Superseded: `get_warped_trajectory` adds a scripted `0.10*np.sin(np.pi*alpha)` arc (line 22), and the trajectory itself was flat (see `../2026-11-19-flat-trajectory/`). The "flat-path test verified" claim could not have been true.

## Files
- `run_trials.py`: 4-cube trials and demo recording
- `scene.xml`: 4-cube scene
- `four_cubes_demo_discord.mp4`: demo video (H.264)

Archival copy: scripts use the paths of the workspace they ran in (`runs/phaseN/...`) and are not expected to run from this folder.
