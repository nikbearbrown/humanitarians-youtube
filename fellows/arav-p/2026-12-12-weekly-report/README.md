# Weekly Report: Arav Pandey (Iacon / Video-to-Franka)

**Period covered:** Dec 5 - Dec 11, 2026
**Report written:** Dec 12, 2026
**Previous report:** Dec 4, 2026 (`2026-12-04-goal-eval-kit/`)


## What I did

**Packaging and submission (Dec 5-9)**
- The PR adding `fellows/arav-p/` (code, eval kits, results, JOURNEY, SKILL.md) was merged as PR #499 on Dec 7.

**Week 6 research: new seeds + mapping check (Dec 9-10)**
- Reran all three controllers, unchanged, on fresh seeds 200-249 with the frozen `eval_kit_goal`.

  | Controller | Seeds 200-249 | Previous (seeds 100-149) |
  |---|---|---|
  | Clean planner (video goal) | 40/50 | 39/50 |
  | Warped replay | 15/50 | 17/50 |
  | Text-only | 6/50 | 11/50 |

- The result holds on new seeds; the ordering is unchanged and the differences are within noise.
- Text-only drops every cube at the box center (the corner all four quadrants share), so its score is placement noise, not skill (binomial test vs. 25%: p = 0.033).
- Flipped-mapping check: the clean planner scores 0/50 when the target quadrant is flipped, and 45/50 of its cubes land in the (+,+) quadrant in the original run, so it aims at its target.
- Frozen-kit hashes matched before and after all runs.
- Independent agent review (Starscream): verdict "supported with changes"; changes applied.

## Still open
- Whether box (+x, +y) truly corresponds to the video's top-left is still an assumption.
- Warped vs. clean planner is not yet a clean ablation of the video path.

## Next week
- Settle the mapping with a sim camera matching the video's overhead view.
- Fair ablation: give warped replay the same cube-over-target alignment and rerun on seeds 200-249.

## Evidence
- Week 6 notes: [`2026-12-10-new-seeds-and-mapping-check/NOTES.md`](../2026-12-10-new-seeds-and-mapping-check/NOTES.md)
- Week 6 review: [`2026-12-10-new-seeds-and-mapping-check/REVIEW.md`](../2026-12-10-new-seeds-and-mapping-check/REVIEW.md)
- Per-trial results: `clean_200.json`, `warped_200.json`, `local_text_200.json`, `flipped_clean_200.json` (in `2026-12-10-new-seeds-and-mapping-check/`)
- Frozen-kit check: `hash_before.txt`, `hash_after.txt` (in `2026-12-10-new-seeds-and-mapping-check/`)