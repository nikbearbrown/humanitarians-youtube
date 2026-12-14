# Setup and scene

## Question
Can we build a MuJoCo scene with the Menagerie Franka, a table, two boxes and a free cube, with a `success()` check that can't pass by accident?

## What was done
- Built `scene.xml` (Franka, table, box A, box B, free-falling cube) and `success()` = cube resting in box B.
- Fixed a freejoint problem by placing the cube at the worldbody level; moved the boxes 15 cm apart.

## Finding
`success()` correctly reports False when the cube drops into box A. Status: Valid.

## Files
- `main.py`: builds the scene, prints `success()`, opens the viewer
- `scene.xml`: the scene (also used by the next subfolder)
- `notes.md`: agent notes

Archival copy: scripts use the paths of the workspace they ran in (`runs/phaseN/...`) and are not expected to run from this folder.
