# Goal provenance: where does the clean planner's (0.03, 0.03) come from? (Part A)

**Answer: no code turns clip data into the goal.** Both parts of the goal were typed in by an agent. The quadrant signs (+1, +1) are a stated assumption about the camera. The 0.03 is half the kit's quadrant width, a design number from the sim kit. The only computation on clip frames (Week 1, SAM 2) produces a pixel offset in image coordinates that no later code reads. It reached the goal only as a comment and a human/agent judgment.

Dates are file birth/modify dates (`stat`). "Typed" = a literal in source, written by an agent; "computed" = produced by code from inputs.

## 1. The value actually used in the kit-v2 runs (v2, seeds 300-349)

| # | Step | File:line | Computed from clip? | First appeared (date) |
|---|---|---|---|---|
| 1.1 | Runner asks for the goal per trial: `qc = G.target_local("top-left", model, data)` | `../2026-12-23-kit-v2-goal-and-lift-first/run_v2.py:26` | No. The phrase "top-left" is a string literal | 2026-12-23 |
| 1.2 | Passed to the clean planner: `ns["QC"] = qc` | `../2026-12-23-kit-v2-goal-and-lift-first/run_v2.py:28` | No | 2026-12-23 |
| 1.3 | Runner strips the kit's `TOP_LEFT_SIGNS` import and sets `QC=None` in the exec'd copy | `../2026-12-23-kit-v2-goal-and-lift-first/run_v2.py:14` | No (isolation step) | 2026-12-23 |
| 1.4 | Clean planner uses it: `dx_local = QC[0]`, `dy_local = QC[1]` -> `local_target` -> `target_xy` | `../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py:28-29, 107-108` | No | 2026-12-04 |

## 2. The quadrant (the signs)

| # | Step | File:line | Computed from clip? | First appeared (date) |
|---|---|---|---|---|
| 2.1 | Clip frames extracted: source.mp4 frames 35-114 -> `clip_frames/00000-00079.jpg` | `prep_clip.py:7-8, 17-19` (original project root, not in this repo) | Yes (data) | 2026-10-26 (script and frames) |
| 2.2 | SAM 2 track of cube and box floor; prompts are **hand-typed pixel boxes** `[295,405,490,615]`, `[385,745,720,1080]` | `../2026-11-12-goal-extraction-bug/retrack.py:8-9` | Computed from clip, with typed prompts | 2026-12-04 |
| 2.3 | Offset cube - box in pixels, printed (`offset cm`); scale 3.75/166 typed | `../2026-11-12-goal-extraction-bug/analyze.py:30, 34-35` | Computed from clip | 2026-12-04 |
| 2.4 | Result written by hand into notes: "Offset = (-96, -97) px ... Cube is in the top-left corner" | `../2026-11-12-goal-extraction-bug/NOTES.md:21` | Judgment from a computed number; output is an **image** direction, not a box-frame sign | 2026-12-04 |
| 2.5 | Kit comment cites 2.4, then states the image->box mapping is "NOT derived; it is an ASSUMPTION": image UP = +x_box, image LEFT = +y_box => (+1,+1) | `../2026-12-04-goal-eval-kit/eval_kit_goal/evaluate.py:5-6, 11-15` | **No. Typed assumption** | 2026-12-04 (created) |
| 2.6 | `TOP_LEFT_SIGNS = (1, 1)` | `../2026-12-04-goal-eval-kit/eval_kit_goal/evaluate.py:21` | **No. Typed literal** | 2026-12-04 |
| 2.7 | Week 4 notes confirm: "I assumed image up=+x and image left=+y" | `../2026-12-04-goal-eval-kit/NOTES.md:73` | No | 2026-12-04 |
| 2.8 | Week 5 reads it: `from evaluate import TOP_LEFT_SIGNS`; `QC=(0.03*TOP_LEFT_SIGNS[0], ...)` | `../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py:9, 11` | No | 2026-12-04 |
| 2.9 | Camera-mapping camera: image up = box axis closest to `fwd=[1,0,0]` (typed default); docstring justifies "up = away from operator" from hand positions in frames f0/f20/f31/f79, judged by eye | `../2026-12-19-camera-mapping-and-fair-ablation/render_video_view.py:3, 15` | No. Typed; the clip evidence was visual inspection, not code | 2026-12-23 |
| 2.10 | v2 kit: `CAM_UP_WORLD = (1.0, 0.0, 0.0)` | `../2026-12-23-kit-v2-goal-and-lift-first/eval_kit_goal_v2/evaluate.py:36` | No. Typed | 2026-12-23 (v2 evaluate.py modified that day) |
| 2.11 | Kit-v2 shared function: `UP = np.array([1.0, 0, 0])`, `WORDS = {"top-left": (-1, -1), ...}` (pixel-side table), `corner_for` projects box corners and picks the one on the "top-left" pixel side | `../2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.py:7, 8, 15-26` | No. The projection is computed, but from the **sim** box pose and the typed up vector; no clip input | 2026-12-23 |
| 2.12 | Result on seeds 300-349: (+1,+1) on all 50 (yaw <= 30 deg < 45 deg) | `../2026-12-23-kit-v2-goal-and-lift-first/clean_300.json` (`goal_local`) | - | 2026-12-23 |

**Break in the chain:** step 2.4 gives an image-space direction; steps 2.5-2.11 map image to box frame by a typed assumption. No file reads `../2026-11-12-goal-extraction-bug/tracks.json` or the offset to set any sign (grep: only `../2026-11-12-goal-extraction-bug/analyze.py`, `../2026-11-19-flat-trajectory/*`, `../2026-11-26-regenerated-trajectory-planner-gap/make_traj.py` read `../2026-11-12-goal-extraction-bug/tracks.json`; `../2026-11-26-regenerated-trajectory-planner-gap/make_traj.py` builds the transport trajectory, not the goal).

## 3. The distance (0.03)

| # | Step | File:line | Computed from clip? | First appeared (date) |
|---|---|---|---|---|
| 3.1 | Kit geometry: inner half-width 0.06, "quadrants are 6x6 cm ... split at local x=0, y=0" | `../2026-12-04-goal-eval-kit/eval_kit_goal/scene.xml:25`; `../2026-12-04-goal-eval-kit/eval_kit_goal/evaluate.py:41-42` (`< 0.06`) | No. Typed sim design (12 cm box chosen in Week 4) | 2026-12-04 |
| 3.2 | Week 4 suggests "offsets the drop point by about (+-3 cm, +-3 cm) ... toward the target quadrant centre" | `../2026-12-04-goal-eval-kit/NOTES.md:81` | No | 2026-12-04 |
| 3.3 | `0.03*TOP_LEFT_SIGNS[...]`, comment "top-left quadrant centre ... (6x6 quadrants of a 12x12 box)" | `../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py:11` | No. Typed | 2026-12-04 |
| 3.4 | `return (0.03 * sx, 0.03 * sy)   # quadrant centre toward that corner` | `../2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.py:29` | No. Typed | 2026-12-23 |

The clip measurement is not used for the distance either: Week 1 measured -2.17 / -2.20 cm from the centre of a **7.75 cm** real box (`../2026-11-12-goal-extraction-bug/NOTES.md:21`, inner size at line 16). 0.03 is the centre of a 6 cm quadrant of the 12 cm sim box; the two are not related by any code or scaling step.

## 4. An older clip->goal path that is NOT in use
- `goal_extract.py` and `goal_planner.py` (original project root, not in this repo): `goal_extract.py` (created 2026-10-27) and `goal_planner.py:41` (same day) wrote `goal.json` = `dx_local 0.162, dy_local 0.002` from `output/cube_track_final.json`, a track Week 1 showed followed the wrong object (`../2026-11-12-goal-extraction-bug/NOTES.md:13`).
- No file in the earlier work folders or any kit reads `goal.json` (grep). This is the only code that ever turned clip tracks into a box-frame goal, and its output is not the goal used.

## 5. Consequence for Part B
Part B (mirror test) requires code that turns clip frames into the goal. There is none in the current pipeline, so, as `PLAN.md` stated in advance, Part B is skipped. Flipping the frames cannot change (0.03, 0.03): no step reads frames.

## 6. Rerun of the clip computation from scratch
`retrack_rerun.py` and `analyze_rerun.py` are verbatim copies of `../2026-11-12-goal-extraction-bug/retrack.py` and `../2026-11-12-goal-extraction-bug/analyze.py`; only the output paths changed (diffs in NOTES.md). Run on the same `clip_frames/` with the same SAM 2 tiny checkpoint, CPU.
- Logs: [retrack_rerun.log](retrack_rerun.log) (80/80 frames, "done"), [analyze_rerun.log](analyze_rerun.log).
- Result: cube at rest (453, 822), box floor f0 centre (549, 919) -> **offset (-2.17, -2.20) cm = image top-left**, the same as `../2026-11-12-goal-extraction-bug/NOTES.md:21`. Release frame 31.
- Against Week 1's `tracks.json`: max centroid difference 0.000 px for both objects over all 80 frames ([compare_rerun.txt](compare_rerun.txt), script `compare_rerun.py`).
- This output is an image-space offset. As in sections 2 and 3, nothing reads it into the goal.
