# week02 – was trajectory_3d.json built from a bad track?

## Goal
Part A: trace which track built trajectory_3d.json, compare with the Week 1 re-track, say which results depended on it. No reruns.
Part B (text-only 50/50 vs clean 38/50): NOT STARTED.

## What I did
- Searched scripts, timestamps, and file contents for trajectory_3d.json and its source tracks.
- Overlaid the Week 1 cube path and trajectory_3d.json on 3 frames (start f0, mid-carry f20, rest f79).
- Plotted both paths in cm and compared peak displacement and shape.

## What I found
1. **Source track: cannot be determined.** Eight scripts write trajectory_3d.json (extract_traj, extract_proper_traj, extract_final_traj, extract_trimmed_traj, extract_traj_150, fix_traj, fix_trajectory, analyze_actual_first), each from a different track (output_real, output_clean, output_trimmed, output_first_150, output_first_pick). All of those directories are now empty (modified 10-26 19:32), so the tracks are gone. The JSON was last written 10-26 19:28, after every one of those scripts was last modified (14:50-17:53). So the timestamps do not single out one writer.
2. **Not from cube_track_final2.json.** That file is dated 10-27 09:11, after trajectory_3d.json (10-26 19:28) and after the warped-replay eval script (10-27 00:26 is also earlier). It could not have built it. (`cube_track_final*.json`/`_new` came from the later goal-extraction work, not the trajectory.)
3. **The file itself is essentially flat.** 48 points, max |xy| displacement 0.89 cm, path length 1.39 cm, **z = 0.0 at every point**. The Week 1 re-track of the cube moves 8.36 cm peak (12.6 cm path) at the 166 px = 3.75 cm scale. The yellow dots in overlay_midcarry_f20.jpg are a tiny cluster, the red carry path is long. A previous session summary described a 13.3 cm / 10.9 cm-lift trajectory; the file on disk is not that. The z=0 pattern matches the "negative lift clipped to 0" episode (area-based depth, hand occlusion), so the likely story is that this flat version overwrote the good one. That is an inference, not verified.
4. **Comparison caveat.** A best-window alignment gives max pointwise difference 0.42 cm (frames 33-48), but that only shows the JSON matches a nearly static stretch of the clip. It is not evidence the JSON captures the carry. Peak displacement difference is ~7.5 cm (8.36 vs 0.89).

## Which results depended on trajectory_3d.json
- Warped replay 17/50 (seeds 100-149), `run_eval_100.py`, loads trajectory_3d.json; run at 10-27 00:26, after the file was last written. So it used the flat file. Its XY/Z shape is then essentially a straight line between start and the goal plus the controller's own `0.10*sin(pi*alpha)` clearance arc, not the video motion.
- The seeds 0-49 warped-replay baseline (14/50) most likely too (same controller); not checked.
- The 4-cube demo and 10/10 trials (`run_trials.py`, 10-26 19:26): this ran 2 minutes BEFORE the file's last write, so it may have used an earlier, different version. Cannot verify; four_cubes_demo.mp4 is not in this folder.
- Clean-motion planner (38/50) and text-only do not use it.

## What's unclear
- Which script wrote the current file, and what the earlier version contained.
- Whether the 10/10 demo used a good trajectory.
- Whether the Week 1 cube scale (166 px) is right for the lifted cube; the carry looks larger than it is because the cube is closer to the camera.

## Files
week02/overlay_start_f0.jpg, overlay_midcarry_f20.jpg, overlay_rest_f79.jpg (blue = Week 1 cube, red = its path, yellow = trajectory_3d.json anchored at f33, because the JSON has no pixel coordinates), path_compare.png, plot_compare.py, compare2.py, overlay.py.

## Next week
1. Regenerate the trajectory from week01/tracks.json (cube, frames ~10-45) with a documented release frame and depth model, and save with a provenance header (source track, frames, scale).
2. Then rerun the warped replay with the real trajectory and compare against 17/50. Not done here.
3. Re-read the demo claim: rerun run_trials.py and record a new video.
4. Part B: diff the text-only controller against the clean planner.
