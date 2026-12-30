# Kit v2 Goal and Lift-First Warp: Notes

Plan written first: [PLAN.md](PLAN.md) (written before any run; not edited afterwards). No code was changed after seeing any result; every run below is the only run of its configuration.

## Part 0 - camera-mapping record
Edits are in `../2026-12-19-camera-mapping-and-fair-ablation/NOTES.md` and `../2026-12-19-camera-mapping-and-fair-ablation/PROGRESS.md` and are listed under "Corrections (from the kit v2 work)" at the end of `../2026-12-19-camera-mapping-and-fair-ablation/PROGRESS.md`. Two premises did not hold:
- **"30 vs 35":** the camera-mapping PROGRESS already listed 6+4+20+5+0 = 35. The 5 are **Landed outside box** (`../2026-12-10-new-seeds-and-mapping-check/warped_200.json`: Hit wall 20, Missed 6, Outside 5, Dropped 4, Pass 15). The NOTES row's last columns (29, 13) are cube-in-box and passes-touching-wall. I added the explicit total; no numbers changed.
- **Model:** `.optimus/executions/*/metadata.json` for the camera-mapping runs (12-23 20:41:10Z-20:49:28Z) are owned by session `chat_v4_1793038861718_24`. That session's assistant messages from 20:39:31Z on are `claude-opus-5-5` / `anthropic`. `gemini-4-hydrogen` (google) appears in that log only on 12-21 ~20:49Z, the minute `hash_before.txt` was written. Key owner: unknown (not logged).
- **Period:** `hash_before.txt` was created on 12-21, about 48 h before the first camera-mapping run on 12-23. Current full v1 hashes match `FROZEN.md` and Week 6's recorded prefixes.
- **Up vectors:** "away from robot" = (1,0,0) snapped to the nearest box axis (6/40); "away from base" = (b_x,b_y,0)/norm with b = box centre, snapped (7/40).
- The Part B caveat (angled descent, hand speed) is now at the top of Part B.

## Part A - eval_kit_goal_v2
- `cp -R eval_kit_goal eval_kit_goal_v2`. v1's stale `FROZEN.md` and `test_quadrants.py` were removed from v2 (v2 is checked by `kit_v2_checks.py`). Changes, all in `evaluate.py` plus one camera line in `scene.xml`:
  1. `YAW_LIMIT_DEG = 30.0`, used in `sample_env` (`rng.uniform(+/-radians(YAW_LIMIT_DEG))`). This keeps the RNG call sequence, so box positions and cube poses per seed are generated the same way as v1.
  2. Target: `target_signs()` places camera `video_view` 0.45 m above the box centre looking straight down, **image up = world (1, 0, 0)** (away from the robot), image right = (0, -1, 0), fovy 45, 720x720. It projects the four inner corners (+/-0.06, +/-0.06, 0.01) by pinhole, picks the one with pixel x < 360 and y < 360, and asserts exactly one qualifies. `success()` and the "Wrong quadrant" label use it. No yaw formula.
  3. `<camera name="video_view" .../>` added to `scene.xml` (no physics effect).
- Checks ([kit_v2_checks.txt](kit_v2_checks.txt), script [kit_v2_checks.py](kit_v2_checks.py)): **50/50 seeds pass**. success() is False at t=0 for every seed 300-349. A cube placed by qpos flat at (+/-0.035, +/-0.035) box frame and settled 500 steps passes only at the target corner (1 of 4) for every seed. Observed yaw -29.0 deg ... +29.6 deg.
- **Target corner = box (+x, +y) on all 50 seeds.** With |yaw| <= 30 deg (< 45 deg), the camera-top-left corner is always the same box corner, i.e. v1's fixed target. v2 fixes the meaning (the target is now camera top-left by construction), but on these seeds it scores the same corner v1 would.
- Renders with the target corner marked (red): [300](kit_v2_render_seed300.png), [301](kit_v2_render_seed301.png), [302](kit_v2_render_seed302.png), [303](kit_v2_render_seed303.png), [304](kit_v2_render_seed304.png).
- Hashes ([kit_v2_hashes.txt](kit_v2_hashes.txt)): evaluate.py `0475050a...c473`, scene.xml `fe9e0919...0e32`, before and after all controller runs: identical. v1 ([kit_v1_hash_before.txt](kit_v1_hash_before.txt), [kit_v1_hash_after.txt](kit_v1_hash_after.txt)): identical, and matching `FROZEN.md`.

## Part B - controllers on v2, seeds 300-349
- **Shared goal function:** [goal_from_camera.py](goal_from_camera.py) `target_local("top-left", model, data)` projects the box's inner corners into the same camera definition (written independently of the kit; it imports nothing from `evaluate`) and returns the quadrant centre (0.03*sx, 0.03*sy) toward the top-left corner. It uses only the box body pose.
- **Runner:** [run_v2.py](run_v2.py) execs the head of `../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py` read-only (as Weeks 6-7 did), pointed at v2. In that in-memory copy it deletes `from evaluate import TOP_LEFT_SIGNS` and sets `QC=None`, so no controller sees the kit's target. Per trial it sets the target from `goal_from_camera`: clean via `ns["QC"]`, aligned via `warped_aligned.make_controller(QC)`. **No controller file was copied or edited for Part B**, because both already take a target argument. Seeds via the `range(50)` override inside `evaluate`, as before.
- **Text-only:** `../2026-12-04-goal-eval-kit/text_only.py` unedited, run like `../2026-12-10-new-seeds-and-mapping-check/run_text_200.py`. Text: **"put the cube in the box."** It names no corner, so nothing is grounded and it gets no goal (the text is not an input to `controller_fn`, as in Week 6).
- Goal per trial: (0.03, 0.03) on all 50 seeds (`goal_local` in the JSON rows).

| Controller | Goal source | Success | Missed grasp | Dropped | Hit wall | Landed outside | Wrong quadrant | Perched/tilted, not at rest, box moved, crash | Failures | Row sum |
|---|---|---|---|---|---|---|---|---|---|---|
| Clean planner | goal_from_camera("top-left") | 46 | 2 | 1 | 1 | 0 | 0 | 0 | 4 | 50 |
| Warped aligned (camera-mapping folder, xy rotation) | goal_from_camera("top-left") | 31 | 5 | 1 | 13 | 0 | 0 | 0 | 19 | 50 |
| Text-only | none ("put the cube in the box.") | 28 | 0 | 1 | 0 | 0 | 21 | 0 | 22 | 50 |

Head-to-head (same seeds; [partB_stats.json](partB_stats.json)), exact two-sided McNemar:
- Clean vs text-only: both pass 25, clean only 21, text only 3, neither 1 -> **p = 0.00028**.
- Clean vs aligned: both 31, clean only 15, aligned only 0, neither 4 -> **p = 0.000061**.

**Against PLAN.md:** clean - text = 18 >= 15 and p < 0.05 -> the pre-registered numeric criterion for "the video adds the goal" is met (Starscream review, applied after: the more accurate name is **"a quadrant goal from the assumed camera convention beats no goal"**). The goal is the constant (0.03, 0.03) on every seed and no clip data enters it; the clip only motivated the camera-mapping camera convention. Clean vs aligned: the video path is worse (p < 0.05), so the video motion adds nothing beyond the goal.

Caveats:
- Text-only scored 28/50, above the 25% stated in PLAN.md. **This is a scoring artifact, not a bias (corrected after review):** every placed text-only cube ends within 1.4 mm of the box centre, and the kit counts any positive offset as in-quadrant. With a 2 mm margin inside the quadrant, successes are text-only 0, clean 46, aligned 31 (my recount from `final` in the JSON rows). So the clean-vs-text gap is understated, not inflated.
- "Video adds the goal" rests on the camera-mapping convention (image up = away from robot, no mirroring), which is an assumption, not derived from the clip. With yaw <= 30 deg the kit target and the controllers' goal are the same corner, so this run confirms that a goal is needed and is used; it does not test whether the clip's top-left is really box (+x, +y).
- One seed set (300-349); not used in development of any controller, as far as the files show.

## Part C - lift-first ablation (run after A and B were done)
Copies of `../2026-12-19-camera-mapping-and-fair-ablation/warped_aligned.py` (target still from `goal_from_camera`, same runner):
- [warped_liftfirst.py](warped_liftfirst.py): straight vertical lift (500 steps) to the clean clearance (cube-centre z 0.07875) before any sideways move, then the warped path over the remaining 1500 steps; the wrist rotates uniformly by step index over lift + path (so it twists while lifting).
- [warped_liftfirst_rotafter.py](warped_liftfirst_rotafter.py): same lift, grasp orientation held during the lift; rotation only along the path (xy schedule).
- In both, the cube-minus-hand aim is measured after the lift (as the clean planner does), not before. That is a second change besides the lift.

| Controller | Success | Missed grasp | Dropped | Hit wall | Other | Failures | Row sum | Missed-grasp seeds |
|---|---|---|---|---|---|---|---|---|
| Warped aligned (Part B) | 31 | 5 | 1 | 13 | 0 | 19 | 50 | 307, 324, 332, 339, 349 |
| Warped lift-first | 39 | 2 | 2 | 7 | 0 | 11 | 50 | 307, 339 |
| Warped lift-first, rotate after | 39 | 2 | 2 | 7 | 0 | 11 | 50 | 307, 339 |
| Clean (Part B, reference) | 46 | 2 | 1 | 1 | 0 | 4 | 50 | 307, 339 |

McNemar ([partC_stats.json](partC_stats.json)): lift-first vs aligned 8/0, p = 0.0078; rotate-after vs aligned 8/0, p = 0.0078; clean vs lift-first 7/0, p = 0.016; clean vs rotate-after 7/0, p = 0.016. The two lift-first runs agree on 48 of 50 labels (seed 301: pass vs hit wall; 342: hit wall vs pass).

Meaning:
- **Lifting first removes 3 extra missed grasps; holding the wrist during the lift (vs a <= 25% twist during the lift plus an index rotation schedule) made no further difference.** The lift is confounded with moving the aim measurement to after the lift. Lifting first removes 3 of the 5 missed grasps (324, 332, 349). Holding the wrist during the lift changes nothing further. The remaining 2 (307, 339) are also missed by the clean planner, so they fail at the grasp, not in transport.
- Lift-first still trails clean by 7 (all hit wall/dropped). What remains is the warped path's angled descent and speed (and path shape). The aim-measurement change is confounded with the lift.

### Diffs (controller copies vs `../2026-12-19-camera-mapping-and-fair-ablation/warped_aligned.py`)
`warped_liftfirst.py`:
```diff
0a1,6
> """Part C: warped_liftfirst.py = copy of ../2026-12-19-camera-mapping-and-fair-ablation/warped_aligned.py; ONLY the transport block changed (see "PART C CHANGE").
> - Straight vertical lift (500 steps) of the hand to the clean planner's clearance (cube-centre z 0.07875) before any sideways move;
>   then the warped video path from the lifted pose to the same descend pose over the remaining 1500 steps (total 2000, as before).
> - Cube-minus-hand aim measured after the lift (as the clean planner does) instead of before.
> - Rotation: grasp->place slerp runs uniformly over lift + path (by step index), i.e. the wrist twists while lifting; no sideways drag during the lift.
> """
123a130,142
>         # ---- PART C CHANGE: vertical lift first ----
>         LIFT_STEPS = 500
>         lift_pos = data.xpos[hand_id].copy(); lift_pos[2] = 0.07875 + offset_h
>         grasp_r = R.from_matrix(data.xmat[hand_id].reshape(3, 3))
>         box_yaw0 = R.from_matrix(box_mat).as_euler('zyx')[0]
>         place_r0 = R.from_euler('z', box_yaw0 + relative_yaw) * base_rot
>         slerp_all = Slerp([0, 1], R.from_quat(np.vstack([grasp_r.as_quat(), place_r0.as_quat()])))
>         lift_start = data.xpos[hand_id].copy()
>         for i in range(LIFT_STEPS):
>             a = i / (LIFT_STEPS - 1)
>             rq = grasp_r if False else slerp_all([a * LIFT_STEPS / TRANSPORT_STEPS])[0]
>             ik_step(lift_start + a * (lift_pos - lift_start), to_mj(rq))
>         # ---- end PART C CHANGE (lift) ----
139,140c158,159
<         for i in range(TRANSPORT_STEPS):
<             a = i / (TRANSPORT_STEPS - 1)
---
>         for i in range(TRANSPORT_STEPS - LIFT_STEPS):  # PART C: remaining steps; rotation continues uniformly by index
>             a = i / (TRANSPORT_STEPS - LIFT_STEPS - 1)
142,143c161
<             ra = a if ROT_SCHEDULE == "index" else float(np.interp(a, s, sxy))
<             ik_step(pos, to_mj(slerp([ra])[0]))
---
>             ik_step(pos, to_mj(slerp_all([(LIFT_STEPS + i) / (TRANSPORT_STEPS - 1)])[0]))
```
`warped_liftfirst_rotafter.py`:
```diff
0a1,6
> """Part C: warped_liftfirst_rotafter.py = copy of ../2026-12-19-camera-mapping-and-fair-ablation/warped_aligned.py; ONLY the transport block changed (see "PART C CHANGE").
> - Straight vertical lift (500 steps) of the hand to the clean planner's clearance (cube-centre z 0.07875) before any sideways move;
>   then the warped video path from the lifted pose to the same descend pose over the remaining 1500 steps (total 2000, as before).
> - Cube-minus-hand aim measured after the lift (as the clean planner does) instead of before.
> - Rotation: grasp orientation HELD during the lift; grasp->place rotation only during the path (xy schedule as aligned v2).
> """
123a130,142
>         # ---- PART C CHANGE: vertical lift first ----
>         LIFT_STEPS = 500
>         lift_pos = data.xpos[hand_id].copy(); lift_pos[2] = 0.07875 + offset_h
>         grasp_r = R.from_matrix(data.xmat[hand_id].reshape(3, 3))
>         box_yaw0 = R.from_matrix(box_mat).as_euler('zyx')[0]
>         place_r0 = R.from_euler('z', box_yaw0 + relative_yaw) * base_rot
>         slerp_all = Slerp([0, 1], R.from_quat(np.vstack([grasp_r.as_quat(), place_r0.as_quat()])))
>         lift_start = data.xpos[hand_id].copy()
>         for i in range(LIFT_STEPS):
>             a = i / (LIFT_STEPS - 1)
>             rq = grasp_r if True else slerp_all([a * LIFT_STEPS / TRANSPORT_STEPS])[0]
>             ik_step(lift_start + a * (lift_pos - lift_start), to_mj(rq))
>         # ---- end PART C CHANGE (lift) ----
139,140c158,159
<         for i in range(TRANSPORT_STEPS):
<             a = i / (TRANSPORT_STEPS - 1)
---
>         for i in range((TRANSPORT_STEPS - LIFT_STEPS)):
>             a = i / ((TRANSPORT_STEPS - LIFT_STEPS) - 1)
142c161
<             ra = a if ROT_SCHEDULE == "index" else float(np.interp(a, s, sxy))
---
>             ra = float(np.interp(a, s, sxy))  # PART C: xy schedule, starts after lift
```
Note: in both copies the unused `ROT_SCHEDULE` env switch is bypassed in the path loop; nothing else differs.

## What's unclear
- The kit has no margin: a cube a fraction of a mm past the quadrant line passes. A margin rule needs a new kit version (v1, v2 stay frozen).
- Whether the camera-mapping convention (up = away from robot, unmirrored) is right; v2 inherits it.
- Part C changes lift and aim-measurement point together.
- kit-v2 model: see PROGRESS.md.

## Files
PLAN.md, kit_v1_hash_before.txt, kit_v1_hash_after.txt, kit_v2_checks.py, kit_v2_checks.txt, kit_v2_render_seed300-304.png, kit_v2_hashes.txt, goal_from_camera.py, run_v2.py, warped_liftfirst.py, warped_liftfirst_rotafter.py, {clean,aligned,text,liftfirst,liftfirst_rotafter}_300.{json,log,stdout}, partB_stats.json, partC_stats.json, NOTES.md, PROGRESS.md, REVIEW.md. Kit: eval_kit_goal_v2/.
