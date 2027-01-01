# Goal Provenance and Named Corner: Notes

Plan first: [PLAN.md](PLAN.md) (written before any run; not edited afterwards). No code was changed after seeing any result; each configuration ran once. This work ran on 2027-01-01.

## Part 0 - cleanup of the camera-mapping and kit-v2 work
1. **7/40 reproduced, not removed.** [radial_up_count.py](radial_up_count.py) recomputes the image quadrant of the 40 camera-mapping clean passes (final poses in `../2026-12-19-camera-mapping-and-fair-ablation/clean_200.json`, box pose from v1 `sample_env`). Output [radial_up_count.txt](radial_up_count.txt): "away from robot" = world (1,0,0) snapped -> TL 6/40; "away from base" = (b_x,b_y,0)/norm snapped -> **TL 7/40**; differing seeds 223, 239, 245. Linked from every camera-mapping and kit-v2 file that states 7/40 (`../2026-12-19-camera-mapping-and-fair-ablation/NOTES.md`, `../2026-12-19-camera-mapping-and-fair-ablation/PROGRESS.md` x2, `../2026-12-23-kit-v2-goal-and-lift-first/NOTES.md`, `../2026-12-23-kit-v2-goal-and-lift-first/PROGRESS.md`). REVIEW files were left as written.
2. **Iteration vs calendar week:** notes with real dates added at the top of `../2026-12-19-camera-mapping-and-fair-ablation/PROGRESS.md` and `../2026-12-23-kit-v2-goal-and-lift-first/PROGRESS.md`: both ran on 2026-12-23, the camera-mapping work first. The times are backed by the session log `chat_v4_1797884396196_1`, not by current mtimes (this work re-edited those files).
3. **46 vs 40:** `../2026-12-23-kit-v2-goal-and-lift-first/PROGRESS.md` now says that clean's 46/50 on v2 (yaw +/-30 deg, seeds 300-349) is not comparable to, and not an improvement over, its 40/50 on v1 (yaw +/-180 deg, seeds 200-249).
4. **Starscream re-check:** appended as "Re-check (goal provenance)" to `../2026-12-23-kit-v2-goal-and-lift-first/REVIEW.md`. All six wording changes were confirmed; one remaining item was the mtime note on line 6 of the kit-v2 NOTES and PROGRESS. I applied it, and also dropped an unqualified repeated sentence (optional). That fix was made after the re-check; Starscream confirmed it in this folder's review (REVIEW.md).
Each touched PROGRESS.md has a "Corrections (from the goal-provenance work)" section.

## Part A - goal provenance
Full trace with file:line and timestamps: [GOAL_PROVENANCE.md](GOAL_PROVENANCE.md).
- **No code turns clip data into the goal.**
- **Quadrant (+1,+1):** typed. `../2026-12-04-goal-eval-kit/eval_kit_goal/evaluate.py:21` `TOP_LEFT_SIGNS = (1, 1)`, labelled "NOT derived; it is an ASSUMPTION" (lines 11-15); re-typed as the camera up vector `../2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.py:7` and `../2026-12-23-kit-v2-goal-and-lift-first/eval_kit_goal_v2/evaluate.py:36`.
- **Distance 0.03:** typed. It is half the 6 cm quadrant of the 12 cm sim box (`../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py:11`, `../2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.py:29`). It is not scaled from the clip's -2.17/-2.20 cm offset in a 7.75 cm real box.
- **The only clip computation** (Week 1 SAM 2 track) outputs an image-space offset that nothing reads. I reran it from scratch ([retrack_rerun.py](retrack_rerun.py), [analyze_rerun.py](analyze_rerun.py)): offset (-2.17, -2.20) cm, image top-left, release frame 31. It is identical to Week 1 (max centroid difference 0.000 px over 80 frames, [compare_rerun.txt](compare_rerun.txt)). Logs: [retrack_rerun.log](retrack_rerun.log), [analyze_rerun.log](analyze_rerun.log).
- The old `goal_extract.py`/`goal_planner.py` -> `goal.json` path (0.162, 0.002) used a wrong-object track, and no code reads it.

Rerun diffs (only paths changed):
```diff
0a1
> # Verbatim copy of 2026-11-12-goal-extraction-bug/retrack.py; only the two output paths changed to 2027-01-01-goal-provenance-and-named-corner/.
19,20c20,21
< json.dump(out,open("week01/tracks.json","w"))
< np.savez_compressed("week01/_masks.npz",**masks)
---
> json.dump(out,open("2027-01-01-goal-provenance-and-named-corner/tracks_rerun.json","w"))
> np.savez_compressed("2027-01-01-goal-provenance-and-named-corner/_masks_rerun.npz",**masks)
```
```diff
0a1
> # Verbatim copy of 2026-11-12-goal-extraction-bug/analyze.py; only input/output paths changed to 2027-01-01-goal-provenance-and-named-corner/.
4c5
< t=json.load(open("week01/tracks.json")); M=np.load("week01/_masks.npz")
---
> t=json.load(open("2027-01-01-goal-provenance-and-named-corner/tracks_rerun.json")); M=np.load("2027-01-01-goal-provenance-and-named-corner/_masks_rerun.npz")
20c21
< plt.savefig("week01/track_plot.png",dpi=100)
---
> plt.savefig("2027-01-01-goal-provenance-and-named-corner/track_plot_rerun.png",dpi=100)
29c30
<     cv2.imwrite("week01/frame_%s_f%d.jpg"%(name,f),im[300:1400])
---
>     cv2.imwrite("2027-01-01-goal-provenance-and-named-corner/frame_%s_f%d_rerun.jpg"%(name,f),im[300:1400])
```

## Part B - mirror test: not run
Part A found no code that turns clip frames into the goal, so, as PLAN.md stated beforehand, Part B was skipped. Flipping the frames cannot change (0.03, 0.03) because no step of the goal reads frames.

## Part C - text-only with the corner named (v2, seeds 300-349)
**Text:** `"put the cube in the top-left corner of the box."`

**Code path text -> goal** ([run_text_corner.py](run_text_corner.py)):
1. `PHRASES = sorted(G.WORDS, key=len, reverse=True)`; the first phrase contained in `TEXT.lower()` -> `"top-left"` (logged in [text_corner_300.stdout](text_corner_300.stdout)).
2. Per trial: `g = G.target_local(PHRASE, model, data)`, the kit-v2 shared camera function (`../2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.py`, unchanged). It uses only the box pose and gave (0.03, 0.03) on all 50 seeds.
3. `text_corner.controller_fn(model, data, goal_local=g)`.

`../2026-12-04-goal-eval-kit/text_only.py` takes no goal, so I copied it to [text_corner.py](text_corner.py) and changed only the drop target (box centre -> box centre + box_mat @ goal):
```diff
5c5
< def controller_fn(model, data):
---
> def controller_fn(model, data, goal_local=(0.0, 0.0)):  # CHANGE: goal_local = box-frame (x, y) drop target; (0,0) = original behaviour
122a123
>     box_pos = box_pos + data.xmat[box_id].reshape(3, 3) @ np.array([goal_local[0], goal_local[1], 0.0])  # CHANGE: the only change
```
The target shift also moves the hover and drop points sideways (both are computed from the shifted `box_pos`); the lower heights and timings are unchanged. No controller reads the kit's target: a grep of the controllers and `goal_from_camera.py` for `TOP_LEFT_SIGNS`, `target_signs` and `in_top_left_quadrant` finds only a docstring. `kit_v3_checks.py` calls `target_signs`, but it is a kit test, not a controller.

| Controller | Goal source | Success | Missed | Dropped | Hit wall | Outside | Wrong quad | Perched/tilted, not at rest, box moved, crash | Failures | Row sum |
|---|---|---|---|---|---|---|---|---|---|---|
| Text-only + named corner (this work) | text -> "top-left" -> goal_from_camera | 49 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 50 |
| Clean planner (kit v2, reference) | goal_from_camera("top-left") | 46 | 2 | 1 | 1 | 0 | 0 | 0 | 4 | 50 |

Head-to-head (same seeds, [partC_stats.json](partC_stats.json)): both pass 45, clean only 1 (seed 337, a text drop), text-corner only 4 (307, 319, 336, 339), neither 0. Exact McNemar **p = 0.375**.

**Against PLAN.md:** p >= 0.05, so text + named corner ~ clean. Narrowed after review: the "text" step is a match against four fixed phrases, and the goal still comes from the same typed camera convention (constant (0.03, 0.03)). So this shows that **the text-only controller, given the same goal, matches the clean planner**; it does not test language understanding. The kit-v2 clean-vs-text-only gap came from the missing goal, not from anything the video contributes. Under the centre-based v3 rule (Part D) text-corner is 49 vs clean 43 (7 vs 1, p = 0.070): still not significant at 0.05, and it points toward text.

## Part D - eval_kit_goal_v3 (scoring margin)
`cp -R eval_kit_goal_v2 eval_kit_goal_v3` (v2 contains only `evaluate.py` and `scene.xml`). The only change is in `success()`: all four footprint corners of the cube must be in the target quadrant. The half-size comes from `model.geom_size[cube0_geom]` (0.01875 m, from the kit's scene.xml), and the orientation from the cube rotation in the box frame. `scene.xml` is identical. Full diff:
```diff
22a23
> # eval_kit_goal_v3 (Week 9) = v2 with ONLY success() changed: all 4 footprint corners of the cube in the target quadrant.
111c112,118
<     in_quadrant = in_top_left_quadrant(local_pos, target_signs(model, data))
---
>     # v3 (Week 9): all four corners of the cube's footprint must be inside the target quadrant.
>     # Half-size from the cube geom in the model; footprint orientation from the cube's rotation in the box frame.
>     signs = target_signs(model, data)
>     half = model.geom_size[cube_geom_id][:2]
>     rel_rot = box_mat.T @ cube_mat
>     corners = [local_pos + rel_rot @ np.array([cx * half[0], cy * half[1], 0.0]) for cx in (1, -1) for cy in (1, -1)]
>     in_quadrant = all(in_top_left_quadrant(c, signs) for c in corners)
```
One comment line was also added to the header. Note: the "Wrong quadrant" label path (`evaluate_controller`) still uses the centre-based `in_top_left_quadrant`, as instructed ("change only the success check"). In v3, a cube that fails only the footprint rule therefore gets a failure label other than "Wrong quadrant".

Checks ([kit_v3_checks.txt](kit_v3_checks.txt), [kit_v3_checks.py](kit_v3_checks.py)): **50/50 seeds** pass. On each seed, success is False at t=0; a cube placed flat at the target-quadrant centre passes; at the box centre it fails; straddling the x-midline fails; straddling the y-midline fails.

Hashes ([kit_v3_hashes.txt](kit_v3_hashes.txt)): evaluate.py `6163bd5c...8907`, scene.xml `fe9e0919...0e32`. They were taken before and after scoring, and are identical (the re-score is file-only and took under a second). v1 and v2 were hashed at the start and end of this work ([kits_v1_v2_hash_start.txt](kits_v1_v2_hash_start.txt), [kits_v1_v2_hash_end.txt](kits_v1_v2_hash_end.txt)): identical. v1 matches `FROZEN.md`, and v2 matches `../2026-12-23-kit-v2-goal-and-lift-first/kit_v2_hashes.txt`.

**Re-score of saved final poses, no re-simulation** ([rescore_v3.py](rescore_v3.py), [rescore_v3.txt](rescore_v3.txt), [rescore_v3.json](rescore_v3.json)):
- Only trials that passed under v2 are candidates. v3 leaves the z, tilt, rest and box-moved checks and all labels unchanged, so every v2 failure is also a v3 failure.
- **The kit-v2 runs saved only the cube centre, not its orientation.** For them the v3 column uses the centre-based version: the centre must be >= 18.75 mm (half the cube width) past both midlines on the target side. This is necessary but not sufficient for the footprint rule (a yawed cube reaches further than half a width), so **kit-v2 v3 numbers are upper bounds**.
- This work's text-corner run saved the rotation, so the full footprint rule applies. Its centre-based count is also 49.

| Controller | No margin (v2) | 2 mm | v3 | v3 rule used |
|---|---|---|---|---|
| Clean (kit v2) | 46 | 46 | 43 | centre-based (no rotation saved) |
| Warped aligned (kit v2) | 31 | 31 | 23 | centre-based (no rotation saved) |
| Text-only, no corner (kit v2) | 28 | 0 | 0 | centre-based (no rotation saved) |
| Warped lift-first (kit v2) | 39 | 38 | 33 | centre-based (no rotation saved) |
| Warped lift-first, rotate after (kit v2) | 39 | 39 | 34 | centre-based (no rotation saved) |
| Text-only + named corner (this work) | 49 | 49 | 49 | footprint (saved rotation) |

Per controller, all out of 50. Rows are counts under three thresholds, not failure breakdowns; the failure breakdowns (summing to 50) are in the kit-v2 tables and the Part C table above.

Meaning:
- Text-only without a corner drops from 28 to 0 with any margin. The kit-v2 28/50 was entirely the no-margin artifact, as Starscream found.
- Clean loses 3 (46 -> 43) under v3, aligned warped 8, lift-first 6 and 5. The warped-path controllers place closer to the midlines.
- Text + named corner loses none (49/49/49).

## What's unclear
- The image->box mapping (up = away from robot, unmirrored) is still an assumption, and now it is shown to be the *only* thing connecting the clip to the goal.
- Text-corner and clean differ in mechanics (settle waits, release height), not only in how the goal arrives; Part C shows they reach about the same outcome with the same goal.
- v3's "Wrong quadrant" label stays centre-based (see Part D).
- The kit-v2 v3 numbers are centre-based, not footprint, because no orientation was saved.

## Post-review changes (after Starscream's review in REVIEW.md; no results changed)
1. End-of-evidence file corrected to `partC_stats.json`.
2. Kit-v2 centre-based v3 scores labelled as upper bounds.
3. Part C conclusion narrowed (fixed phrase match, same typed goal; not a language test). Side-shift of hover/drop noted.
4. Starscream's check re-ran `kit_v3_checks.py` and `rescore_v3.py`, which rewrote `kit_v3_checks.txt` and `rescore_v3.json`. I verified `rescore_v3.json` is content-identical to my pre-review copy (parsed JSON equal); `kit_v3_checks.txt` still reads 50/50 OK (byte identity not provable; no prior hash). Both scripts now take an `OUTDIR` env var (default: this folder) so check runs can write elsewhere; this is an output-path change only, tested with OUTDIR set to a temporary folder.
5. NOTES Part 0 item 4: the kit-v2 line-6 fix is now recorded as confirmed by Starscream (the one required change from "Re-check (final)").
