# Review of NOTES.md (Starscream, independent)

**Verdict: supported with changes.** Every number in NOTES.md reproduces. The flipped-kit hit-wall question can be resolved from the existing JSONs. Two interpretive claims need rewording: the text-only chance level and the "depends on the goal" framing.

## Checked and confirmed

I recomputed the counts from `clean_200.json`, `warped_200.json`, `flipped_clean_200.json` and `text_200.log`. I used the JSON `rows`, because `clean_200.log`, `warped_200.log` and `flipped_200.log` hold only a "done ..." line.

| Item | NOTES.md | Recount |
|---|---|---|
| Clean | 40 pass; missed 1, dropped 5, hit wall 4, outside 0, wrong quadrant 0 | same |
| Warped | 15 pass; missed 6, dropped 4, hit wall 20, outside 5, wrong quadrant 0 | same |
| Text-only (`text_200.log`) | 6 pass; dropped 2, hit wall 1, wrong quadrant 41 | same |
| Flipped-kit clean | 0 pass; missed 1, dropped 5, hit wall 11, wrong quadrant 33 | same |
| Cube centre inside box (\|x\|,\|y\| < 6 cm) | clean 42, warped 29, flipped 42 | same |
| Passes that touched a wall | clean 7, warped 13 | same |
| Flipped kit: cubes flat in (+,+) | 40 | 40, using \|z - 0.02875\| < 5 mm. 45 cubes ended in (+,+) at any height. |
| Week 5 comparison (39/50, 17/50, 11/50) | | matches `week05/RESULTS.md` |

- **Seeds:** the JSON rows for clean, warped and flipped are seeds 200-249 in order, each with 50 rows. `text_200.log` has 50 rows and `local_text_200.json` has keys 200-249. All 50 `text_200.log` rows are 200-249 (checked with the same parser as week 5).
- **Frozen kit:**
  - I computed shasum -a 256 of `evaluate.py`, `scene.xml` and `test_quadrants.py` in `eval_kit_goal/`.
  - They match `FROZEN.md` in full (b4c8d124..., f7c7a2d9..., 96aafe85...).
  - `hash_before.txt` and `hash_after.txt` both show MATCH for all three files, but they print only 12-character prefixes.
  - The hashes were checked before and after the runs; the timestamps are consistent with the run finish time (00:23:12).
- **Flipped kit:** `diff -r eval_kit_goal eval_kit_goal_flipped` shows exactly one changed line, line 21 of `evaluate.py`: `TOP_LEFT_SIGNS = (1, 1)` -> `(-1, -1)`. `scene.xml` and `test_quadrants.py` are identical.

## Flipped-kit hit-wall question (4 vs 11): resolved

- Final poses in `clean_200.json` and `flipped_clean_200.json` are identical (max difference 0.0), and the wall-contact flags are identical for all 50 seeds. The simulations behaved the same; only the scoring differs.
- Labels differ for 40 seeds, which are exactly the 40 clean passes.
  - 33 became "Wrong quadrant". They have no wall contact and sit in (+,+), which is not the flipped target.
  - 7 became "Hit wall on entry". These are the 7 passes with wall contact: seeds 202, 206, 209, 221, 224, 237, 241.
- So 11 = 4 original hit-wall failures + 7 relabelled passes. The evaluator checks hit-wall before wrong-quadrant, which confirms the hypothesis in NOTES.md. Next-week item 1 can be closed.
- This also means the 11 "wall hits" on the flipped kit are not additional wall hits. They are the same 11 wall-contact trials as on the original kit (4 failed plus 7 passed).

## Assessment of "What it means"

1. **"Week 5 replicates."** Supported. The ordering clean > warped > text-only holds. The +/-11 point interval claim is fine for 39 vs 40 and 17 vs 15.
2. **Chance level for text-only (6/50).** Needs rewording.
   - NOTES says "near the 25% chance level ... I did not test whether it differs from 25%." I tested it: exact binomial p = 0.033 (two-sided), Clopper-Pearson 95% CI 4.5%-24.3%.
   - 6/50 is nominally below 25%, and the pooled week 4/6 figure is 17/100.
   - The "25% chance" argument is also loose. Text-only places 47 of 50 cubes within 5 mm of the box centre, which is the corner shared by all four quadrants. Pass or fail then depends on the sub-millimetre sign of x and y, and 3 trials never placed (2 dropped, 1 hit wall).
   - A fair statement is: "text-only success is determined by sub-millimetre noise at the quadrant corner and is consistent with, or slightly below, chance; it carries no skill information."
   - The sentence "41 text-only cubes were placed at the box centre" mixes up two counts. 41 is the wrong-quadrant label count; 47 are within 5 mm.
3. **"Part B: the result depends on the goal."** True, but it is mostly a statement about the scorer. The poses are identical to the original run, so the flipped run adds no new controller behaviour; it shows only that the kit label follows `TOP_LEFT_SIGNS`.
   - The real evidence that the controller aims at its target is the pose distribution in the original run: 45 of 50 finals in (+,+), none in (-,-).
   - Reword to say that the flipped run is a relabelling check of the scorer. The sentence "so the 39-40/50 is placement into the quadrant the kit defines, not generic 'cube in box'" is supported only by the pose distribution, not by the flipped run.
   - I cannot tell from the files whether the flipped run was a separate simulation or a re-score of the same trajectories. The identical poses (max difference 0.0) fit a deterministic re-run. `flipped_200.log` ("done clean 200 250 0") says only that the run finished.
4. **"Does NOT show that (+x,+y) is the correct reading."** Correct and well stated.

## "What's unclear": honest, with two additions

The section is honest. The hit-wall item is now answered (see above). Add two points:
- Warped has 7 final poses in (-,-), and 5 are "Landed outside box". The hand-aimed warped controller can miss the target quadrant by a full quadrant. This is more than the earlier "hit wall" story.
- "Inside the box" (centre within 6 cm) includes cubes on the wall. It is not a placement check.

## Required changes

1. Replace the chance-level sentence for text-only: report the binomial test (p ~ 0.03, CI 4.5-24.3%), the pooled 17/100, and the reason (corner placement, sub-mm noise). Drop "I did not test".
2. Correct "41 text-only cubes were placed at the box centre" to "47 of 50 within 5 mm of the box centre" (41 is the wrong-quadrant count).
3. Reword Part B as a scorer/relabelling check. State that the poses are identical to the original run. Say explicitly whether the flipped run re-simulated or re-scored.
4. Replace the "not explained" hit-wall text with the resolution: 11 = 4 failures + 7 passes that touched a wall, relabelled by the evaluator's priority order. Close next-week item 1.
5. Note that the `.log` files for clean, warped and flipped contain only "done" lines, so the per-label counts come from the JSON rows.
6. Add the warped (-,-) / "Landed outside box" observation.
7. Keep the existing caveats about the warped vs clean comparison, the mapping assumption and seed freshness.

## Not verified

- That seeds 200-249 were never used during controller development.
- That the flipped run was a fresh simulation.
- Whether (+x,+y) is the true top-left.
- Hash files print only 12-character prefixes; I verified full hashes myself against `FROZEN.md`, not the flipped kit's stale `FROZEN.md`.
- Trial outcomes themselves; I did not re-run any simulation.
