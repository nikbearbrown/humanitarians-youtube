# week03 – regenerated trajectory, no-arc warped replay, clean vs text-only gap

## Goal
1. Regenerate trajectory_3d.json from week01/tracks.json (166 px = 3.75 cm, geometric height), with provenance inside; keep the old file.
2. Remove the 0.10*sin(pi*alpha) arc from the warped controller.
3. Rerun warped replay on seeds 100-149 (eval_kit unchanged), compare with 17/50.
4. Explain clean planner 38/50 vs text-only 50/50; fix only if one line.

## What I did
- Copied old file to trajectory_3d_flat_old.json. `make_traj.py` builds the new file: cube track from week01/tracks.json frames 0-31, x/y = pixel offset from frame 0 * (0.0375/166), z = Z0*(1 - s0/s_t) with Z0 = 0.434 m (SKILL.md assumption), s = sqrt(mask area), gaussian sigma 1.5, z relative to frame 0. Format is now {"meta": {...source, frame range, scale, method...}, "points": [...]}.
- `run_warped_noarc.py` = copy of run_eval_100.py with the clearance term removed and the loader reading ["points"]. Original script untouched.
- `clean_diag.py` = copy of the clean planner (run_eval_final.py) that prints, for each failing seed, commanded hand xy, box xy, and cube-minus-hand offset before and at release.
- Read the text-only controller (read only).

## What I found
**Trajectory:** 32 points, peak |xy| 7.84 cm, peak lift 7.90 cm, end offset (1.97, 7.59) cm, z 3.3 cm at the last point. Old file: 0.89 cm, z = 0.
**Warped replay, no arc, new trajectory: 11/50 (old 17/50).** Failures: hit wall 28, missed grasp 4, dropped in transport 4, landed outside 3 (total 39; seeds in warped_noarc.txt). So the video-driven lift alone is worse than the old flat path plus arc. Caveats: (a) frames 0-31 end with z still 3.3 cm above the start and the warp forces the end to the box height, so the final descent is blended in, not the video's; (b) the new trajectory ends at the cube's pre-rest position (frame 31), not release; (c) I changed two things at once (trajectory and arc), so I cannot say which caused the drop. No flat-path-with-new-xy control was run.
**Clean vs text-only, step by step** (text-only: franka-text-baseline/independent2/eval_kit/controller.py):
- grasp height: text +0.104 above cube centre; mine +0.103 (same).
- yaw: both align to cube yaw; text snaps to the nearest 90 degrees, mine uses raw yaw.
- lift: text +0.35 m; mine to cube bottom 3 cm above the wall.
- **drop target:** text recomputes the cube-minus-hand offset in the gripper and places hand = box - offset, i.e. the CUBE goes over the box; it does this twice (before hover and before lowering). Mine put the HAND over the box centre and assumed the cube sat under it.
- release height: text hand at box z + 0.15; mine cube bottom 0.5 cm above floor.
- timing: text waits 400-600 extra steps after each move and uses a smoothstep; mine has no settle waits, linear interpolation, 500-1000 steps.
**3 failing seeds (clean_diag.txt, commanded hand xy == box xy in all):** seed 105: cube-in-gripper offset at release (0.083, -0.023) m, cube ended 8.2 cm from the box centre in x; seed 138: offset (0.129, 0.088) m before lift, i.e. the cube was never under the hand (missed grasp); seed 142: offset (-0.03, -0.144) m. In these the cube is simply displaced in the gripper by several cm, so a hand-centred drop lands outside a 6 cm box.
**One-line fix** (`week03/run_clean_fix.py`): set goal hand xy = box xy minus the current cube-minus-hand xy offset. Result **41/50 (was 38/50)**: missed grasp 1, dropped 1, landed outside 7. A real but small gain.

## What's unclear
- The fix recovers only 3 of the 12 failures. In the diagnostic, some failing seeds have a small gripper offset yet end far from the box (seed 117: offset (0.007, 0.008) but cube 6.8 cm off in y; 146: offset ~1 cm, cube 7 cm off). That means the hand was not at the commanded point at release (open-loop IK lag), or the cube slipped after release; I did not measure hand position vs command. I did not test either.
- Text-only 50/50 was not re-run by me here; I did not check that it uses the same eval_kit settings/seeds. The difference may also come from its settle waits and 0.15 m drop, which I did not isolate.
- Whether the new trajectory's frame range (0-31) is the right carry segment.

## Files
trajectory_3d.json (new), trajectory_3d_flat_old.json, week03/make_traj.py, run_warped_noarc.py, warped_noarc.txt, clean_diag.py, clean_diag.txt, run_clean_fix.py, clean_fix.txt. (A first run of run_clean_fix.py failed on an import path and was rerun; the 41/50 is from the rerun.)

## Next week
1. Log commanded vs actual hand pose at release in the clean planner; add post-move settle waits (text-only style) and see whether the remaining 9 failures go away.
2. Separate the two warped-replay changes (new xy/z vs no arc) with one run each, and fix the same hand-vs-cube offset in the warped controller if confirmed.
3. Re-run text-only with this repo's eval_kit to confirm 50/50.
4. Update RESULTS.md (warped 11/50, clean 41/50, trajectory provenance).
