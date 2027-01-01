# Goal Provenance and Named Corner: Progress

**Period covered:** 2027-01-01. `PLAN.md` was written first, before any run. The last evidence file is `partC_stats.json`. `kit_v3_checks.txt` and `rescore_v3.json` were rewritten later by the reviewer's check run, with contents unchanged (see NOTES, post-review). NOTES.md, PROGRESS.md and REVIEW.md were written after the runs.

**Model / provider:** claude-opus-5-5 (anthropic), per the session log `chat_v4_1797884396196_1`.

## What was done
- **Part 0:**
  - 7/40 reproduced by a script and linked everywhere it is stated.
  - Iteration-vs-calendar notes with real times added to the camera-mapping and kit-v2 PROGRESS files.
  - 46/50 vs 40/50 marked as not comparable.
  - Starscream re-checked the kit-v2 write-ups; its one remaining fix was applied.
- **Part A:** traced the goal to its sources. Both the signs and the 0.03 were typed in; no code turns clip data into the goal. The Week 1 SAM 2 computation, rerun from scratch, is identical (0.000 px) and still unused. See [GOAL_PROVENANCE.md](GOAL_PROVENANCE.md).
- **Part B:** skipped, because there is no clip->goal code (pre-stated in PLAN.md).
- **Part C:** text-only with the corner named and grounded through `../2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.py`. Only the target changed in a copy of the controller.
- **Part D:** built `eval_kit_goal_v3/` (footprint-in-quadrant success rule) and checked it (50/50). Froze it and re-scored all kit-v2 runs and this work's run at three thresholds.

## Results (v2 seeds 300-349)

Part C:

| Controller | Goal source | Success | Missed | Dropped | Hit wall | Outside | Wrong quad | Other | Failures | Sum |
|---|---|---|---|---|---|---|---|---|---|---|
| Text-only + named corner | text -> "top-left" -> goal_from_camera | 49 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 50 |
| Clean (kit v2) | goal_from_camera | 46 | 2 | 1 | 1 | 0 | 0 | 0 | 4 | 50 |

Head-to-head: both 45, clean only 1, text-corner only 4, neither 0; exact McNemar p = 0.375. The text-only controller, given the same typed goal (via a fixed phrase match), matches the clean planner; this is not a test of language understanding.

Part D (successes out of 50 at each threshold; kit-v2 v3 values are centre-based upper bounds):

| Controller | No margin | 2 mm | v3 | v3 rule |
|---|---|---|---|---|
| Clean (kit v2) | 46 | 46 | 43 | centre-based (no rotation saved) |
| Warped aligned (kit v2) | 31 | 31 | 23 | centre-based (no rotation saved) |
| Text-only, no corner (kit v2) | 28 | 0 | 0 | centre-based (no rotation saved) |
| Warped lift-first (kit v2) | 39 | 38 | 33 | centre-based (no rotation saved) |
| Warped lift-first, rotate after (kit v2) | 39 | 39 | 34 | centre-based (no rotation saved) |
| Text-only + named corner (this work) | 49 | 49 | 49 | footprint (saved rotation) |

## Still open
- The clip->goal link is a typed camera convention. To make the goal come from the video, code would have to map the clip's image axes to the box frame; the clip alone cannot fix that (symmetric box, possible mirroring).
- The kit-v2 runs lack the cube's orientation, so their v3 scores are centre-based.
- v3 keeps the centre-based "Wrong quadrant" label.

## Next steps
1. Decide what "the video's goal" should mean, since it is currently a convention. Options: accept the convention explicitly, or add a camera-calibration step (a marked box side in the clip) that code can read. This needs your decision.
2. Re-run the kit-v2 controllers on v3 directly (saving orientation), if v3 becomes the benchmark.
3. Optionally, a mirror test once any clip->goal code exists.

## Evidence files
- [GOAL_PROVENANCE.md](GOAL_PROVENANCE.md)
- [NOTES.md](NOTES.md)
- [PLAN.md](PLAN.md)
- [PROGRESS.md](PROGRESS.md)
- [REVIEW.md](REVIEW.md)
- [analyze_rerun.log](analyze_rerun.log)
- [analyze_rerun.py](analyze_rerun.py)
- [compare_rerun.py](compare_rerun.py)
- [compare_rerun.txt](compare_rerun.txt)
- frame_before_release_f28_rerun.jpg, frame_last_f79_rerun.jpg, frame_release_f31_rerun.jpg (local only, gitignored: frames of the source clip)
- [kit_v3_checks.py](kit_v3_checks.py)
- [kit_v3_checks.txt](kit_v3_checks.txt)
- [kit_v3_hashes.txt](kit_v3_hashes.txt)
- [kits_v1_v2_hash_end.txt](kits_v1_v2_hash_end.txt)
- [kits_v1_v2_hash_start.txt](kits_v1_v2_hash_start.txt)
- [partC_stats.json](partC_stats.json)
- [radial_up_count.py](radial_up_count.py)
- [radial_up_count.txt](radial_up_count.txt)
- [rescore_v3.json](rescore_v3.json)
- [rescore_v3.py](rescore_v3.py)
- [rescore_v3.txt](rescore_v3.txt)
- [retrack_rerun.log](retrack_rerun.log)
- [retrack_rerun.py](retrack_rerun.py)
- [run_text_corner.py](run_text_corner.py)
- [text_corner.py](text_corner.py)
- [text_corner_300.json](text_corner_300.json)
- [text_corner_300.log](text_corner_300.log)
- [text_corner_300.stdout](text_corner_300.stdout)
- [track_plot_rerun.png](track_plot_rerun.png)
- [tracks_rerun.json](tracks_rerun.json)
- `_masks_rerun.npz`: SAM 2 mask cache from the rerun (large, not included; `analyze_rerun.py` needs it, and `retrack_rerun.py` regenerates it).
- Kit: [eval_kit_goal_v3/](eval_kit_goal_v3/)

## Post-review changes
Applied Starscream's four required changes (end-of-evidence file corrected to `partC_stats.json`; kit-v2 v3 scores labelled as upper bounds; Part C narrowed; reviewer rewrite recorded and `OUTDIR` added to the two check scripts). Starscream also confirmed the kit-v2 line-6 fix, so that open item is closed. Final re-check: see "Re-check (final)" in REVIEW.md.
