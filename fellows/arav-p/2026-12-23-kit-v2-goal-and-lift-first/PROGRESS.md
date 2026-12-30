# Kit v2 Goal and Lift-First Warp

**Period covered:** 2026-12-23. The camera-mapping corrections and `PLAN.md` were written first, before any run. The last evidence file is `kit_v1_hash_after.txt`; NOTES.md, PROGRESS.md and REVIEW.md were written after the runs.

**Model / provider:** claude-opus-5-5 (anthropic) for all kit-v2 work, per session log `chat_v4_1797884396196_1`. The same log has 4 gemini-4-hydrogen (google) messages from 21:15:07Z to 21:15:23Z (16:15 local), before the kit-v2 files existed; one of them ran an `ls` execution. The project runs on claude-opus-5-5. gemini-4-hydrogen was tried briefly, but its context length was too short for this work, so the session switched back to claude-opus-5-5 before anything was built. The gemini-4-hydrogen messages in the camera-mapping log, around when `hash_before.txt` was written, have the same cause; all camera-mapping runs were on claude-opus-5-5.

## What was done
- Part 0: corrected the camera-mapping record (see the end of `../2026-12-19-camera-mapping-and-fair-ablation/PROGRESS.md`). Two requested corrections turned out not to apply: the Week 6 row already summed to 35 (the 5 = Landed outside box), and the logs show camera-mapping ran on claude-opus-5-5, not Gemini 4 Hydrogen.
- Part A: built `eval_kit_goal_v2/` (yaw +/-30 deg via `YAW_LIMIT_DEG`, target = camera-projected top-left corner, camera up = world (1,0,0)). All checks passed 50/50. Froze it and hashed before and after the runs (identical). v1 hashes are identical before and after.
- Part B: clean, aligned warped and text-only on v2, seeds 300-349, goal from one shared camera function (`goal_from_camera.py`); no controller copied or edited.
- Part C: lift-first and lift-first-rotate-after copies of the aligned warped controller.

## Results (v2, seeds 300-349)
| Controller | Goal source | Success | Missed | Dropped | Hit wall | Outside | Wrong quad | Other | Failures | Sum |
|---|---|---|---|---|---|---|---|---|---|---|
| Clean | goal_from_camera | 46 | 2 | 1 | 1 | 0 | 0 | 0 | 4 | 50 |
| Warped aligned | goal_from_camera | 31 | 5 | 1 | 13 | 0 | 0 | 0 | 19 | 50 |
| Text-only | none ("put the cube in the box.") | 28 | 0 | 1 | 0 | 0 | 21 | 0 | 22 | 50 |
| Warped lift-first | goal_from_camera | 39 | 2 | 2 | 7 | 0 | 0 | 0 | 11 | 50 |
| Warped lift-first, rotate after | goal_from_camera | 39 | 2 | 2 | 7 | 0 | 0 | 0 | 11 | 50 |

- Clean vs text-only: 21 vs 3 discordant, McNemar p = 0.00028 -> meets the PLAN.md numeric criterion (gap 18 >= 15, p < 0.05), but what it shows is "a quadrant goal from the assumed camera convention beats no goal": the goal is the constant (0.03, 0.03) on all seeds and no clip data enters it. Caveat: text-only's 28/50 is a kit artifact. Its cubes end within 1.4 mm of the centre and any positive offset counts; with a 2 mm margin it scores 0/50 (clean 46).
- Clean vs aligned: 15 vs 0, p = 0.000061 -> the video path adds nothing beyond the goal.
- Part C: missed grasps 5 -> 2 with lift-first, and 2 with rotate-after too. Lifting first removes 3 of 5 (confounded with measuring the aim after the lift); holding the wrist during the lift, versus a <= 25% twist, made no further difference; the remaining 2 (seeds 307, 339) are also missed by clean. Lift-first still trails clean (39 vs 46, p = 0.016).
- v2 target corner = box (+x, +y) on all 50 seeds (yaw <= 30 deg < 45 deg), so v2 scores the same corner as v1 on these seeds.

## Still open
- The image-up/no-mirror mapping is still assumed (inherited from the camera-mapping work).
- The kit has no in-quadrant margin (see the text-only caveat).
- Part C changed lift and aim-measurement point together.
- The remaining 7-trial gap between lift-first and clean (descent angle, speed, path shape).

## Next week
1. Propose a kit v3 that requires the cube centre to be a margin (e.g. half a cube width) inside the quadrant; v1/v2 stay frozen. Needs your approval.
2. Warped with lift-first and a vertical final descent, to isolate the path shape.
3. Decide whether to test the mirrored mapping (target (+x, -y)) as a sensitivity run.

## Evidence files (``)
- [NOTES.md](NOTES.md)
- [PLAN.md](PLAN.md)
- [aligned_300.json](aligned_300.json)
- [aligned_300.log](aligned_300.log)
- [aligned_300.stdout](aligned_300.stdout)
- [clean_300.json](clean_300.json)
- [clean_300.log](clean_300.log)
- [clean_300.stdout](clean_300.stdout)
- [goal_from_camera.py](goal_from_camera.py)
- [kit_v1_hash_after.txt](kit_v1_hash_after.txt)
- [kit_v1_hash_before.txt](kit_v1_hash_before.txt)
- [kit_v2_checks.py](kit_v2_checks.py)
- [kit_v2_checks.txt](kit_v2_checks.txt)
- [kit_v2_hashes.txt](kit_v2_hashes.txt)
- [kit_v2_render_seed300.png](kit_v2_render_seed300.png)
- [kit_v2_render_seed301.png](kit_v2_render_seed301.png)
- [kit_v2_render_seed302.png](kit_v2_render_seed302.png)
- [kit_v2_render_seed303.png](kit_v2_render_seed303.png)
- [kit_v2_render_seed304.png](kit_v2_render_seed304.png)
- [liftfirst_300.json](liftfirst_300.json)
- [liftfirst_300.log](liftfirst_300.log)
- [liftfirst_300.stdout](liftfirst_300.stdout)
- [liftfirst_rotafter_300.json](liftfirst_rotafter_300.json)
- [liftfirst_rotafter_300.log](liftfirst_rotafter_300.log)
- [liftfirst_rotafter_300.stdout](liftfirst_rotafter_300.stdout)
- [partB_stats.json](partB_stats.json)
- [partC_stats.json](partC_stats.json)
- [run_v2.py](run_v2.py)
- [text_300.json](text_300.json)
- [text_300.log](text_300.log)
- [text_300.stdout](text_300.stdout)
- [warped_liftfirst.py](warped_liftfirst.py)
- [warped_liftfirst_rotafter.py](warped_liftfirst_rotafter.py)
- [REVIEW.md](REVIEW.md)
- Kit: [eval_kit_goal_v2/](eval_kit_goal_v2/)

## Post-review changes (after Starscream's review; no results or runs changed)
1. Verdict renamed to "a quadrant goal from the assumed camera convention beats no goal".
2. Text-only 28/50 re-explained as a no-margin scoring artifact (2 mm margin recount added); next-week item replaced.
3. Part C wording de-confounded.
4. camera-mapping folder Correction 5 narrowed (hash_before.txt was written during the gemini turn).
5. 7/40 radial figure marked as backed only by ../2026-12-19-camera-mapping-and-fair-ablation/REVIEW.md.
6. Gemini timing in the kit-v2 work widened to 21:15:07-21:15:23Z.
