# week06 - new seeds (200-249) and flipped-mapping check

## Goal
A: rerun the three Week 5 controllers unchanged on fresh seeds 200-249 on the frozen eval_kit_goal; compare with Week 5 (39/50, 17/50, 11/50). Hashes checked before and after.
B: make a flipped copy of the kit (target quadrant (-x,-y)), run the clean planner unchanged (still aiming at +x,+y) on seeds 200-249. If the result depends on the goal it should fall to ~0/50.

## What I did
- `check_hash.py` vs FROZEN.md before (hash_before.txt) and after (hash_after.txt) the runs; also a shasum of every eval_kit_goal file before/after: identical.
- Reused controller code from week05/run_goal.py (untouched) via `_worker.py` (a copy of experiments/_worker.py with a kit-path argument); text-only via `run_text_200.py` (copy of week04/run_text_only.py with seeds 200-249; text_only.py unchanged).
- Flipped kit: `cp -R eval_kit_goal eval_kit_goal_flipped`; the ONLY difference is `TOP_LEFT_SIGNS = (-1, -1)` in evaluate.py (diff checked; scene.xml identical). Its FROZEN.md/hashes are stale by design.
- All four runs ran in parallel as background jobs, seeds 200-249. No controller or eval_kit_goal/ file edited.

## Results (seeds 200-249, kit label)
| Controller | Success | Missed grasp | Dropped | Hit wall | Landed outside | Wrong quadrant | Week 5 (seeds 100-149) |
|---|---|---|---|---|---|---|---|
| Clean planner | 40/50 | 1 | 5 | 4 | 0 | 0 | 39/50 |
| Warped replay | 15/50 | 6 | 4 | 20 | 5 | 0 | 17/50 |
| Text-only | 6/50 | 0 | 2 | 1 | 0 | 41 | 11/50 |
| Clean planner on FLIPPED kit (still aims +,+) | 0/50 | 1 | 5 | 11 | 0 | 33 | n/a |

Extra counts (from *_200.json): cubes with centre inside the box at the end (|x|,|y| < 6 cm): clean 42, warped 29, flipped-kit clean 42. Passes that touched a wall: clean 7, warped 13. On the flipped kit, 40 of the 50 cubes ended flat in the (+x,+y) quadrant, the same count as the clean passes on the original kit.

## What it means
- **Part A: Week 5 replicates.** Clean 40 vs 39, warped 15 vs 17, text-only 6 vs 11. The ordering clean > warped > text-only holds on fresh seeds. With 50 trials each the interval is about +/-11 points, so 39 vs 40 and 17 vs 15 are the same within noise.
- **Text-only is chance-level noise, not skill.** 6/50 vs a 25% chance rate: exact binomial p = 0.033 (two-sided), Clopper-Pearson 95% CI 4.5-24.3% (Starscream's test); pooled with week 4 it is 17/100. It is consistent with or slightly below chance. The reason: 47 of 50 text-only cubes ended within 5 mm of the box centre, the corner shared by all four quadrants, so pass/fail is decided by sub-millimetre noise (41 is the wrong-quadrant label count; 3 trials never placed: 2 dropped, 1 hit wall). It carries no skill information.
- **Part B is a scorer/relabelling check.** The flipped-kit run's final poses and wall-contact flags are identical to the original run (max difference 0.0, all 50 seeds); only the labels change (40 seeds: the 40 original passes). Whether it was re-simulated or a re-score is not recorded in the logs, but identical poses fit a deterministic re-run. So 0/50 shows that the kit label follows TOP_LEFT_SIGNS; it adds no new controller behaviour. The evidence that the controller aims at its target is the original run's pose distribution: 45 of 50 finals in (+,+), none in (-,-) (40 flat). It does NOT show that (+x,+y) is the correct reading of the video's top-left.
- **Hit-wall 4 vs 11 on the flipped kit: resolved.** 11 = 4 original hit-wall failures + 7 passes that touched a wall (seeds 202, 206, 209, 221, 224, 237, 241), relabelled because the evaluator checks hit-wall before wrong-quadrant. 33 other passes became "Wrong quadrant". These are the same 11 wall-contact trials, not extra wall hits.

## What's unclear
- Whether (+x,+y) is the true top-left in the video (assumption stated in evaluate.py).
- Whether the flipped run was a fresh simulation or a re-score.
- Warped vs clean is still not an ablation of the video (clean has the cube-over-target fix, warped aims the hand; descent/release differ). Warped can miss by a full quadrant: 7 warped finals are in (-,-), 5 labelled "Landed outside box".
- "Cube centre inside the box" (|x|,|y| < 6 cm) includes cubes lying on a wall; it is not a placement check.
- Whether seeds 200-249 were ever used during controller development.
- Per-label counts come from the JSON rows (and text_200.log); the clean/warped/flipped .log files contain only a "done" line.

## Files
NOTES.md, check_hash.py, hash_before.txt, hash_after.txt, _worker.py, run_text_200.py, clean_200.json/.log, warped_200.json/.log, text_200.log, local_text_200.json, flipped_clean_200.json, flipped_200.log, eval_kit_goal_flipped/.

## Next week
1. Apply the cube-over-target offset to the warped controller and rerun on 200-249 (the missing ablation).
2. Try to settle the top-left mapping from the video (camera orientation vs robot frame) or make the benchmark mapping-neutral.

Review: REVIEW.md (Starscream, verdict supported with changes; changes applied above).
