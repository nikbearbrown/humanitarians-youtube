# RL attempt

## Question
Where does warped replay break, and can a residual RL policy fix it?

## What was done
- Searched randomization ranges until warped replay fell into a 20-60% band (a cherry-picked eval range), then chose cube ±40 cm, box ±40 cm, yaw ±180°.
- Residual PPO (400k steps) on top of warped + yaw replay.

## Finding
Warped 35/50 and warped + yaw 23/50: from phase 5 notes; producing script and seeds not identified, not reproducible; Superseded by the Week 5 results. PPO: 0/50 (43 dropped). Status: PPO result Valid as reported.

## Files
- `train_ppo.py`: residual PPO environment and training
- `find_eval_setting_final.py`: eval-setting search
- `scene.xml`: RL scene
- `notes.md`: agent notes

Archival copy: scripts use the paths of the workspace they ran in (`runs/phaseN/...`) and are not expected to run from this folder.
