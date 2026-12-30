# Kit v2 Goal and Lift-First Warp: Independent review (Starscream)

**Verdict:** The numbers, dates, hashes, diffs and leak checks hold up. Every figure I checked reproduces from the JSON rows and logs. The pre-stated rule for "the video adds the goal" is technically met. The headline still overreaches for two reasons:
- **No video goes into the goal.** The goal is a camera convention applied to the box pose, and it comes out as the constant (0.03, 0.03) on all 50 seeds. That is v1's hard-coded target.
- **Text-only's 28/50 is a measurement artifact, not a side bias.** Its cubes stop within 1.4 mm of the box centre, and the kit's sign test counts any centre offset larger than zero as "in the quadrant".

The camera-mapping correction "claude-opus-5-5 for all camera-mapping runs **and files**" is also too broad. `hash_before.txt` was written during the gemini-4-hydrogen turn.

Method: I reran no simulations. I read the JSON, logs, stats files, `stat` output, `shasum`, `diff` and `.optimus/executions/*/metadata.json`, and parsed the two session logs. I recomputed McNemar exact two-sided p as 2*P(X <= min(b, c)) with X ~ Bin(b+c, 1/2).

## 1. PROGRESS.md numbers and dates vs NOTES and evidence

| Item | Claimed | My check |
|---|---|---|
| Clean 46 / 2 / 1 / 1 / 0 / 0 / 0, failures 4 | PROGRESS, NOTES, partB | JSON, log totals and partB_stats agree OK |
| Aligned 31 / 5 / 1 / 13, failures 19 | same | OK |
| Text 28 / 0 / 1 / 0 / 0 / 21, failures 22 | same | OK (stdout "TASK: put the cube in the box.") |
| Lift-first 39 / 2 / 2 / 7, failures 11; rotate-after the same | PROGRESS, NOTES, partC | OK. The two runs differ only on seeds 301 and 342, as stated OK |
| Missed-grasp seeds | aligned 307, 324, 332, 339, 349; others 307, 339 | OK |
| Clean vs text: 25 / 21 / 3 / 1, p = 0.00028 | | 25 / 21 / 3 / 1, p = 0.000277 OK |
| Clean vs aligned: 31 / 15 / 0 / 4, p = 0.000061 | | p = 6.10e-5 OK |
| Lift-first and rotate-after vs aligned: 8 / 0, p = 0.0078 | | OK (0.0078125) |
| Clean vs lift-first and vs rotate-after: 7 / 0, p = 0.016 | | OK (0.015625). All 7 are "Hit wall on entry" |
| goal_local (0.03, 0.03) on all 50 seeds | NOTES | OK (text-only gets None) |
| Text final-position signs: 28 (+,+), 8 (+,-), 7 (-,+), 7 (-,-); median radius 0.49 mm | NOTES | OK (0.48 mm from the rows; partB says 0.486) |
| v2 checks pass 50/50; yaw -29.0 ... +29.6 deg; target (+x, +y) on 50/50 seeds | NOTES, PROGRESS | OK (kit_v2_checks.txt: 50 "OK" lines, t0_success=False on 50) |
| v2 hashes 0475050a...c473 and fe9e0919...0e32, before and after the runs | | OK. Matches the current shasum |
| v1 hashes before and after the runs, equal to FROZEN.md | | OK. Current shasum also matches FROZEN.md |
| Period: 2026-12-23 | | OK (from the camera-mapping NOTES/PROGRESS edits to kit_v1_hash_after) |
| Latest run log: liftfirst_300.log | | OK (rotate-after log just before it) |
| PLAN.md written before any run | | OK birth = mtime |
| Model: claude-opus-5-5 for all kit-v2 work; "4 gemini-4-hydrogen messages at 21:15:07Z" | | Mostly OK. The session log has opus-5-5 from 21:15:49Z on, and the first kit-v2 file is 21:17:54Z. The 4 gemini messages run from **21:15:07Z to 21:15:23Z**, not at 21:15:07Z only. One of them launched an `.optimus` execution (`ls -la `, 21:15:07.893Z, exit 1). Harmless, but it is gemini activity in the kit-v2 work's session |

## 2. Row sums
Every row in PROGRESS, in the NOTES Part B table and in the NOTES Part C table sums to 50. Success plus failures equals 50 in each run, and every JSON file has 50 rows covering seeds 300-349 exactly once OK.

## 3. camera-mapping corrections

| Item | Claimed | My check |
|---|---|---|
| Week 6 row: 6 + 4 + 20 + 5 + 0 = 35, the 5 = Landed outside | Corrections #1 | `../2026-12-10-new-seeds-and-mapping-check/warped_200.json`: Hit wall 20, Pass 15, Missed 6, Outside 5, Dropped 4 OK |
| hash_before.txt created 12-21 15:49:47, about 48 h before the first run | #2 | birth = mtime 2026-12-21 15:49:47. First camera-mapping execution `f291369b...` started 2026-12-23T20:41:10Z (15:41:10 local), owner `chat_v4_1793038861718_24` OK |
| Latest camera-mapping log aligned_missed_diag.log | #2 | OK |
| camera-mapping runs at 20:41:10Z-20:49:21Z (start times), owned by session _24 | NOTES | OK (5 executions; the last ends 20:49:28.955Z) |
| Session _24 is claude-opus-5-5 / anthropic "from 20:39:31Z" | NOTES | First opus-5-5 entry: entry timestamp 20:39:32.5Z, message timestamp 20:39:29.5Z. Every later message is opus-5-5 OK. The exact second "20:39:31" matches neither field (cosmetic) |
| gemini-4-hydrogen only on 12-21 around 20:49Z | NOTES | OK (2 messages, 20:49:46.8Z and 20:49:48.7Z) |
| "claude-opus-5-5 ... for all camera-mapping runs **and files**" | Corrections #5 | NO for files. `hash_before.txt` (20:49:47Z) was written in the same second as the gemini-4-hydrogen message. No `.optimus` execution covers that minute, so the write most likely happened in that gemini turn. The runs themselves were opus-5-5 OK |
| Current v1 shasum matches FROZEN.md and Week 6 prefixes | #2 | OK (../2026-12-10-new-seeds-and-mapping-check/hash_after.txt: b4c8d124609f, f7c7a2d96c40, 96aafe85cdfb) |
| Key owner unknown | #5 | No key field in the log entries I read OK |
| Up vectors: (1,0,0) snapped gives 6/40; radial snapped gives 7/40 | #3 | 6/40 OK (`quadrant_by_yaw.json` w7_200_249 top-left 6). **7/40: I found no file containing it**, so it is not backed |
| Text "put the cube in the box." is the same as Week 6 | NOTES | OK (`../2026-12-10-new-seeds-and-mapping-check/run_text_200.py` line 20) |

## 4. No controller reads the kit's target
- Grep for TOP_LEFT_SIGNS, target_signs and in_top_left_quadrant:
  - `../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py` imports TOP_LEFT_SIGNS at line 9 and uses it at line 11.
  - `kit_v2_checks.py` uses `ev.target_signs`. It is the kit check, not a controller.
  - `goal_from_camera.py` mentions the names only in its docstring.
  - `warped_aligned.py`, both Part C copies and `text_only.py` have no hits. `text_only.py` imports only `evaluate_controller` OK
- `run_v2.py` strips the import and the QC line from the exec'd head. I applied the same `replace` calls to the current run_goal.py: no `TOP_LEFT_SIGNS` remains, and the only `evaluate.` use left is `evaluate.range` OK. The namespace still holds the `evaluate` module object, but no controller code calls into it.
- `goal_from_camera.py` imports only numpy and mujoco OK.
- Caveat: this file re-implements the kit's camera definition (same height, up vector, fovy and corner rule). It does not *read* the target, but it is built to the same spec. With |yaw| <= 30 deg it can only return (+x, +y). See "Overreach" below.

## 5. Diffs
| Item | Claimed | My check |
|---|---|---|
| warped_aligned -> warped_liftfirst | Diff block in NOTES | Identical to the actual `diff` OK |
| warped_aligned -> warped_liftfirst_rotafter | Diff block in NOTES | Identical OK |
| eval_kit_goal -> v2 evaluate.py | yaw +/-30 deg via YAW_LIMIT_DEG; camera-projected target; nothing else | OK Changes: header and constants; TOP_LEFT_SIGNS replaced by place_video_camera, project and target_signs; `in_top_left_quadrant(local_pos, signs)` at both call sites; yaw bound. Nothing else |
| v2 scene.xml | one camera line | OK (`<camera name="video_view" pos="0 0 1" fovy="45"/>`) |
| FROZEN.md and test_quadrants.py removed from v2 | | OK (v2 holds only evaluate.py and scene.xml) |
| "same RNG call sequence, same box/cube poses as v1" | NOTES | Not verified. The call count is unchanged by inspection, but the yaw values differ |

One thing the diffs show that NOTES does not draw out: **lift-first vs rotate-after is not a single change.** Lift-first applies 25% of the rotation during the lift *and* switches the path rotation from the xy schedule to uniform-by-index. Rotate-after holds the wrist during the lift *and* keeps the xy schedule. "Holding the wrist during the lift changes nothing further" is therefore a comparison of two changes at once, with only a partial dose of twist (<= 25%).

## PLAN.md and the decision rule
- PLAN.md (not modified since it was written) predates every kit-v2 run, including the kit check and the controller runs. The kit files were modified after PLAN, as planned OK.
- Rule check: clean - text = 18 >= 15 and p = 0.00028 < 0.05, so the rule's wording is met OK. The clean-vs-warped rule and the Part C "most missed grasps" rule (3 of 5) are also applied as written OK.
- PLAN predicted text-only would be at or below ~25%; it scored 56%. The rule does not depend on that prediction, but the prediction failing is the clue below.

## Text-only 28/50 and overreach
1. **The 28 successes are boundary artifacts.**
   - Every text-only cube stops at the box centre. The largest offset among its successes is 1.37 mm; the cube is 37.5 mm wide.
   - The kit counts any (x > 0, y > 0) as "in the top-left quadrant", even for a cube sitting across all four quadrants.
   - With a 2 mm margin on the recorded final positions, text-only scores **0/50** while clean stays at 46.
   - The "(+x, +y) side bias" is a sub-millimetre offset, not a behaviour worth a week of diagnosis.
   - Effect: the clean-vs-text gap is understated, not overstated. The verdict direction stands, but the caveat as written misdescribes the cause.
   - The same flaw exists in v1, and the Week 6 text-only number (6/50) carries it too.
2. **"The video adds the goal" names the wrong cause.**
   - Nothing from the clip enters `goal_from_camera`. It maps the word "top-left" through an assumed camera convention.
   - Under yaw <= 30 deg that always gives (0.03, 0.03), the same as v1's constant.
   - What Part B shows: a controller told the (+x, +y) quadrant beats one placing at the centre. Under the kit's sign test, centre placement is a coin flip on sub-mm offsets.
   - NOTES' second caveat says part of this. The headline in PROGRESS and NOTES does not.
3. **Fully-in-quadrant success** (cube centre more than 18.75 mm from both split lines, from recorded final positions, approximate): clean 43, aligned 23, lift-first 33, rotate-after 34, text 0. The Part B and Part C orderings hold under this stricter measure.
4. "Drag explains 3 of 5 missed grasps": the aim-measurement point changed at the same time. NOTES flags this, but PROGRESS line 26 states it as settled.

## Required changes
1. PROGRESS line 24 and NOTES Part B "Against PLAN.md": rename the verdict to something like "a quadrant goal (from the assumed camera convention) beats no goal". State that the goal is the constant (0.03, 0.03) on every seed and that no clip data is used.
2. Replace the text-only "side bias" caveat with the boundary artifact: final offsets <= 1.4 mm; 0/50 with a 2 mm margin. Drop or reword "Still open" item 2 and "Next week" item 1. Add a kit fix to next week: require the cube centre to be at least a margin (for example half the cube width) inside the quadrant, in a new kit version with v1 and v2 left frozen.
3. PROGRESS line 26 and NOTES Part C: "the wrist twist adds nothing" -> "holding the wrist during the lift (vs a <= 25% twist plus an index rotation schedule) made no difference". Mark "drag causes 3 of 5" as confounded with the aim change.
4. camera-mapping folder PROGRESS Corrections #5: "for all camera-mapping runs and files" -> "for all camera-mapping runs. hash_before.txt (12-21 20:49:47Z) was written during the gemini-4-hydrogen turn."
5. Cite a file for the 7/40 radial-up count, or mark it unbacked.
6. PROGRESS line 7: the gemini messages run from 21:15:07Z to 21:15:23Z, and one of them ran an `ls` execution.

## Not verified
- The camera-mapping "latest file" time for NOTES and PROGRESS: both files were modified again by the kit-v2 corrections.
- The Week 6 NOTES row "29 / 13" column meaning.
- The 7/40 figure (no source found).
- That v2 box and cube poses equal v1's for the same seeds.
- The fully-in-quadrant and 2 mm margin counts use `final` as recorded by `run_v2.py` after the controller returns. I assume this is the state the kit scored, but I did not confirm it.
- Whether the gemini turn's plan text shaped PLAN.md.
- Renders `kit_v2_render_seed300-304.png`: not opened.
