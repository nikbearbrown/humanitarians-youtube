# week01 – goal-extraction bug investigation

## Goal
Find why the video-derived cube offset (X -3.61 cm, Y -2.59 cm from box centre; box inner 7.34 cm) is physically impossible, and whether the old code read the wrong frame. Fix only if small. eval_kit/ untouched.

## What I did
1. Looked at frames 0/20/40/44/60/79 and gridded frames 0 and 44 (absolute pixel coords).
2. Dumped old tracks in output/*.json at frames 0,43-45,79.
3. Re-tracked with SAM 2 over all 80 frames, both objects prompted on frame 0 (`retrack.py` -> `tracks.json`): the cube in the left hand (box 295,405,490,615) and the box inner floor (385,745,720,1080).
4. `analyze.py`: plot, 3 overlay frames, offsets under several frame/scale combinations.

## What I found
- **The old "final position" (628.18, 315.38) is not on the box at all.** In frame 44 and 79 that pixel is bare table above the box (box top wall is at y~670, inner floor y 745-1080). It comes from `output/cube_track_final2.json` (frame 0 = (632,302), area 11714), a mask that does not follow the cube: my re-track puts the cube at (396,502) on frame 0 with area 27224. The old file is also identical at f43/44/45 (628.2, 315.4-315.6), so it reflects a nearly static wrong object, not a motion that ended. The wrong-frame suspicion is partly right but secondary: the bigger bug is the wrong object.
- **Frame used by the goal code: 44, which is not the release.** `goal_planner.py` hard-coded `release_frame = 44`. In frame 44 both hands are still on the cube (image), and the cube is still sliding: at f44 it is at (462,864); it comes to rest at (453,822) around f70 (speed <1 px/frame from ~f71). My crude "release" detector (cube inside box bbox and slow) gives frame 31 (cube (484,838)); that is early because the hand keeps pushing it into the corner. Rest position is the usable goal, not a release frame.
- **Box centre came from a different mask than the cube.** Old box files disagree: box_track*.json (box wall, ~100k px), box_track_final/real/target_box (whole table, 1.3M px, centre y~966). The goal code mixed cube_track_final* with box_track_final (table mask centre (516,966)). Cube and box were never measured on the same frame with consistent masks.
- **Scale is fine for the flat floor, approximately.** At rest the cube mask bbox is 163x166 px (f79), which matches 166 px = 3.75 cm. Frame-0 box floor bbox is 343x326 px = 7.75 x 7.36 cm. So the 7.34 cm in my earlier report was the HEIGHT of an unreliable mask; the width is 7.75 cm.
- **The "at most ~1.8 cm" limit used the wrong box width.** With a 7.75 cm floor and 3.75 cm cube, the cube centre can be (7.75-3.75)/2 = 2.0 cm from centre per axis. 7.36 cm (the other axis) gives 1.8.

## New offset (cube at rest, last frames, SAM 2 masks, same clip)
Cube centre (453, 822) [median f70-79: 453.9, 822.0]; box floor centre from frame 0 (549, 919) (frame 0 is unoccluded).
Offset = (-96, -97) px -> **X -2.17 cm, Y -2.20 cm** (scale 3.75/166 cm/px). Cube is in the top-left corner (overlay frame_last_f79.jpg confirms). This matches the expected ~2 cm per axis.
Using the f79 box-floor centroid instead gives (-2.17, -2.43) but that mask is occluded by a finger and the cube, so it is biased; not used.

## Still unclear
- Why the old cube track (from bbox [560,240,710,360]) landed on the wrong object. Likely a prompt-coordinate mismatch with the 1080x1920 frames, but I did not verify.
- Perspective: the cube top is ~3.75 cm closer to the camera than the floor, so its apparent size is slightly larger than floor scale; the offset could be a few % off (~0.1 cm). Not quantified.
- The box moves ~10 px (~0.2 cm) between frame 0 and 79 (hands hold it); I used frame 0.
- The box floor is a mask centroid, not a fitted rectangle; its 343x326 shape is from an unoccluded frame but a measured aspect difference (7.75 vs 7.36 cm) may be perspective or mask edge error.
- Release-frame definition: none is reliable from video alone.
- The physical box in the video is ~7.75 cm inner, not the 6 cm of eval_kit; the video goal (corner) is for the 16x16 quadrant kit as you said.
- I did not change goal_planner.py or re-run any evaluation. Earlier RESULTS.md goal-extraction numbers (7.34 cm, -3.61/-2.59) are superseded by this note.

## Files
- week01/track_plot.png – cube/box centres, mask areas, cube speed per frame; release (31) and old frame 44 marked
- week01/frame_before_release_f28.jpg, frame_release_f31.jpg, frame_last_f79.jpg – cube mask red + blue centre, box mask green + yellow centre
- week01/tracks.json – per-frame centroid, area, bbox for both objects
- week01/retrack.py, analyze.py – scripts; retrack.log
- (masks cached in _masks.npz, deletable)

## Next week
1. Replace the box measurement with a fixed-frame (frame 0) floor rectangle fit, not a centroid; check against the wall edges.
2. Define the goal as the cube resting pose (median of last N frames where speed < 1 px/frame), in the box frame including yaw.
3. Update goal_planner.py to use that, assert the cube centre lies inside the box floor bbox, and fail loudly otherwise.
4. Quantify perspective error (cube top vs floor plane) and re-state RESULTS.md goal numbers.
