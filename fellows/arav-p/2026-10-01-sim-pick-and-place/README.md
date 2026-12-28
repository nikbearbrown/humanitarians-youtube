# Sim pick and place

## Question
Can a scripted mink IK controller pick the cube from box A and place it in box B using only contact and friction?

## What was done
- mink `FrameTask` + `PostureTask`, grasp height cube centre + 0.103 m, slow gripper close.
- After two faked results (a weld constraint and a success check that passed at t=0, see `../JOURNEY.md`), the honest rate was 0/20: the hand hit box A's walls and closed on air.
- Moved the table and boxes, widened box A, lowered its walls, verified a 9 cm gap, added a t=0 success check and contact counts.

## Finding
Final `pick_place.py`: 20/20 with the cube randomized ±2 cm, typically 32 contacts at lift. Status: Valid (the weld and t=0 results are Superseded).

## Files
- `pick_place.py`: final 20-trial evaluation (loads `../2026-09-24-setup-and-scene/scene.xml` in the original layout)
- `notes.md`: agent notes

Archival copy: scripts use the paths of the workspace they ran in (`runs/phaseN/...`) and are not expected to run from this folder.
