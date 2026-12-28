# Camera Mapping and Fair Ablation

**Period covered (corrected later):** 2026-12-21 to 2026-12-23.
- `hash_before.txt` was written on 2026-12-21, about 48 h before everything else in the folder, so it predates the runs (see the Kit integrity note in NOTES.md).
- All the actual camera-mapping work (runs, logs and write-up) was done on 2026-12-23. The "exactly 48 hours" figure came from the stale hash file.
- Model/provider (from `.optimus` execution logs and the owning session log): **claude-opus-5-5, anthropic**. Details are in NOTES.md, "Execution model".

## What was done
- **Part A:** built an overhead camera matched to the clip (`render_video_view.py`), oriented using clip frames f0, f20, f31 and f79 and source frames 0-3000. Rendered passing clean seeds 201, 202 and 203, and counted image quadrants for all 40 passes on seeds 200-249.
- **Part B:** wrote `warped_aligned.py`. It is the clean planner with the transport (lift, move-over and descent) replaced by the warped video path; grasp, aim, final pose, release and step budget are the same as clean. Ran clean and aligned on seeds 200-249 with the frozen kit. The kit hashes MATCH before and after.

## Results

**Part A: where the cube lands in the image (robot-anchored camera, image up = away from robot = world (1, 0, 0) snapped to the nearest box axis; the radial alternative (b_x, b_y, 0)/norm gives 7/40)**
- Renders: seeds 201 and 203 are in the image **top-left**; seed 202 is in the **bottom-right** (box yaw 171.9 deg).
- All 40 clean passes on seeds 200-249: top-left 6, top-right 9, bottom-left 12, bottom-right 13.
- Under a camera-frame definition, clean would score 6/50 on seeds 200-249 and 14/50 on 100-149 (6/40 passes top-left; p = 0.20 vs 25%). A radial anchor gives 7/40; same conclusion.
- Meaning: the kit's target is a fixed corner of the box, and the box's yaw is random. Weeks 4-6 therefore measure "box corner (+x, +y)", not "the video's top-left as seen by the camera". The box in the clip is symmetric, so the clip cannot fix which box side is "up". The mapping question has no single answer without a definition change.

**Part B: fair ablation (seeds 200-249)**

> **Caveat: this is not a transport-only ablation.** The descent is not shared (clean descends vertically; aligned arrives at an angle along the warped path), and hand speed differs (same 2000 steps over a longer path).

| Controller | Success | Missed grasp | Dropped | Hit wall | Landed outside | Wrong quadrant | Failures total |
|---|---|---|---|---|---|---|---|
| Clean (straight up/over/down) | 40/50 | 1 | 5 | 4 | 0 | 0 | 10 |
| Warped aligned v2 (video path) | 27/50 | 10 | 4 | 8 | 0 | 1 | 23 |
| Warped aligned v1 (earlier orientation schedule) | 25/50 | 10 | 4 | 10 | 0 | 1 | 25 |
| Week 6 warped, hand-aimed (reference) | 15/50 | 6 | 4 | 20 | 5 | 0 | 35 |

- **Paired, clean vs v2:** 16 seeds pass only with clean and 3 only with aligned (McNemar p = 0.0044). This warped implementation of the video path (linear end-correction) is worse than clean; path shape vs warp vs wrist twist are not separated.
- v1 gives the same conclusion (17 clean-only, 2 aligned-only, p = 0.0007), so the post-hoc v1->v2 choice does not drive it.
- **Why:** 10 missed grasps. Each cube was lost 290-471 steps into the transport, after the hand had risen only 0.5-1.8 cm but moved 4.7-8.6 cm sideways. The warp's linear end-correction drags the cube sideways before it is lifted, while the wrist is already 0.15-0.24 of the way through its rotation; drag and twist are confounded.

## Still open
- The image-up anchor (away from robot) and the no-mirroring assumption are my choices; the clip cannot confirm them.
- It is not yet separated whether the warp, the wrist twist or the human path shape causes the missed grasps.
- Week 5's "the video's contribution is the goal" does not hold under the kit's box-corner definition; that clean would follow a camera-frame target is expected, not tested.
- v2 was chosen after seeing v1.
- It is unknown whether seeds 200-249 were seen during development.

## Next week
1. Lift-first / rotate-after-lift warp ablation.
2. Benchmark definition decision (box corner vs camera top-left vs restricted yaw). This changes the frozen kit and needs your approval.
3. Re-score Weeks 4-7 from saved poses under the camera definition.

## Evidence files
Write-up: [NOTES.md](NOTES.md), [REVIEW.md](REVIEW.md)

Kit integrity: [hash_before.txt](hash_before.txt), [hash_after.txt](hash_after.txt)

Part A:
- [render_video_view.py](render_video_view.py), [scene_video_cam.xml](scene_video_cam.xml)
- [video_view_seed201.png](video_view_seed201.png), [video_view_seed202.png](video_view_seed202.png), [video_view_seed203.png](video_view_seed203.png)
- [video_view_renders.json](video_view_renders.json), [render.log](render.log)
- [box_mats.py](box_mats.py), [box_mats.json](box_mats.json), [quadrant_by_yaw.py](quadrant_by_yaw.py), [quadrant_by_yaw.json](quadrant_by_yaw.json)
- `_clip_montage.jpg`, `_source_montage.jpg`, `clip_f0_box.jpg`, `clip_f0_box_corners.jpg`, `_box_crop_f0_f79.jpg`, `_clip_f0_full.jpg` (local only, gitignored: frames of the source clip)
- [_montage.py](_montage.py), [_source_montage.py](_source_montage.py), [_corners.py](_corners.py), [_boxcrop.py](_boxcrop.py)

Part B:
- [warped_aligned.py](warped_aligned.py), [_worker.py](_worker.py)
- [clean_200.json](clean_200.json), [clean_200.log](clean_200.log)
- [aligned_200.json](aligned_200.json), [aligned_200.log](aligned_200.log)
- [aligned_v1_index_200.json](aligned_v1_index_200.json), [aligned_v1_index_200.log](aligned_v1_index_200.log)
- [diag_grasp.py](diag_grasp.py), [aligned_missed_diag.py](aligned_missed_diag.py), [aligned_missed_diag.json](aligned_missed_diag.json), [aligned_missed_diag.log](aligned_missed_diag.log)


## Corrections (from the kit v2 work)
1. **Week 6 reference row, "30 vs 35 failures".** The tables did not actually contain 30. `PROGRESS.md` already listed 6 + 4 + 20 + 5 + 0 = 35. The 5 are **Landed outside box** (`../2026-12-10-new-seeds-and-mapping-check/warped_200.json`: Hit wall 20, Missed grasp 6, Landed outside box 5, Dropped 4, Pass 15). In `NOTES.md` the Week 6 row ends in 29 / 13, which are the cube-in-box and passes-touching-wall columns, not totals. Change: added an explicit Week 6 failure total (35, with breakdown) and a column note to the NOTES failure-totals sentence. No numbers changed.
2. **Period covered.** Replaced the old period with the real file dates: `hash_before.txt` on 2026-12-21; the runs, logs, `NOTES.md` and `PROGRESS.md` on 2026-12-23. `hash_before.txt` was created about 48 h before the first run, so it does not bracket the runs. I compared the current full kit hashes with `FROZEN.md` and the Week 6 `hash_after.txt` prefixes: all three match. Added to NOTES (Kit integrity) and here.
3. **Up conventions as world vectors.** "Away from the robot" = (1, 0, 0), snapped to the nearest box axis -> 6/40 top-left. "Away from the robot base" = (b_x, b_y, 0)/|(b_x, b_y)|, where b is the box centre, snapped -> 7/40 (this count is backed only by Starscream's statement in `REVIEW.md`; no script or data file in  computes it). Added to NOTES (Part A) and to the Part A heading here.
4. **Part B caveat** (angled descent, different hand speed) moved to the top of the Part B section in NOTES (removed from the residual-differences list there) and added at the top of Part B here.
5. **Model/provider.** Per the `.optimus/executions/*/metadata.json` owner field and that session's log: claude-opus-5-5 (anthropic) for all camera-mapping runs. `hash_before.txt` (on 12-21) was written during the gemini-4-hydrogen (google) turn. gemini-4-hydrogen was tried briefly, but its context length was too short for this work, so the session switched to claude-opus-5-5. The previous instruction to note "Gemini 4 Hydrogen with Arav's personal key" was not supported by the logs for the camera-mapping runs: gemini-4-hydrogen appears only on 2026-12-21, when `hash_before.txt` was written. The key owner is not recorded (unknown). Added to NOTES ("Execution model") and to the period block here.
