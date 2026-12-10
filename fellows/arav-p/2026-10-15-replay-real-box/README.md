# Replay into the real box

## Question
Does replaying the video trajectory move the cube into a realistic box (4 walls, 6 x 6 cm inner area, 3 cm walls)?

## What was done
- Fixed, anchored and warped replay of `../2026-10-08-video-to-3d/trajectory_3d.json`.
- First made to succeed by lowering box B's walls to 1 cm and using a U-shaped (3-walled) barrier; then the realistic box was restored.
- Fixed a classifier bug: wall hits were checked before whether the cube was lifted.

## Finding
Realistic box, wall touches allowed: fixed 19/20 and 12/20, anchored 16/20 and 16/20, warped 19/20 and 20/20 (±2 / ±3 cm). Status: Valid as reported (the weakened-box and pre-fix results are Superseded).

## Files
- `replay_final.py`: final replay script (`--record` writes the demo)
- `scene.xml`: replay scene
- `warped_demo.mp4`: recorded warped replay (H.264)
- `notes.md`: agent notes

Archival copy: scripts use the paths of the workspace they ran in (`runs/phaseN/...`) and are not expected to run from this folder.
