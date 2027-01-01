# Goal Provenance and Named Corner: Independent review (Starscream, 2027-01-01)

**Verdict:** The work holds up. Every count, McNemar p, hash, diff and provenance citation I checked matches the files. Part B was skipped and Part C was read according to PLAN.md's pre-stated rules. There are two small accuracy items:
- The "end of evidence" file misses `partC_stats.json`, which was written last.
- The centre-based v3 scores for the kit-v2 runs are upper bounds, not exact v3 scores.

One conclusion is worded more strongly than the evidence supports (see Overreach).

**Reviewer's own side effect (please read):** the brief allowed re-running `kit_v3_checks.py` and `rescore_v3.py` with output to a temporary folder. I sent their stdout there, but both scripts also wrote their result files into this folder unconditionally (`kit_v3_checks.py:36`, `rescore_v3.py:38`). My run therefore rewrote `kit_v3_checks.txt` and `rescore_v3.json`. Both are deterministic, file-only outputs:
- Sizes are unchanged (7183 and 26367 bytes).
- stdout is identical to `rescore_v3.txt`.
- The counts in the rewritten JSON are identical to PROGRESS.

I did not hash the originals first, so byte-identity is not proven. That is my error, not the author's. Because of it, the modify time PROGRESS gave for `rescore_v3.json` no longer matches `stat`. Its birth time does still match.

Method: I read the files; recomputed counts and McNemar tests (exact two-sided) from the JSON rows; opened every cited file:line; ran `stat`, `shasum -a 256`, `diff` and `grep`; parsed the session log; and re-ran the four quick scripts. I ran no 50-seed simulations.

## 1. Numbers and times

| Item | Claimed | My check |
|---|---|---|
| Text + named corner 49 / 0 / 1 / 0 / 0 / 0 / 0, failures 1 | PROGRESS, NOTES, partC_stats | text_corner_300.json: 50 rows, seeds 300-349, 49 passes and 1 "Dropped in transport" (seed 337). Log says "49/50" OK |
| Goal per trial (0.03, 0.03); phrase "top-left" | NOTES | goal_local (0.03, 0.03) on 50/50 seeds; stdout says "parsed corner phrase: top-left" OK |
| Clean (kit v2) 46 / 2 / 1 / 1 | | ../2026-12-23-kit-v2-goal-and-lift-first/clean_300.json OK |
| Clean vs text_corner: 45 / 1 / 4 / 0, p = 0.375 | | 45 / 1 / 4 / 0, p = 0.375 OK. Clean-only seed 337; text-only seeds 307, 319, 336, 339 OK |
| Centre-based v3: clean 43 vs text_corner 49; 7 vs 1, p = 0.070 | NOTES, partC_stats | both 42, 1 / 7, p = 0.0703 OK |
| Part D table (none / 2 mm / v3) | PROGRESS and NOTES | Recomputed from `final`: 46/46/43, 31/31/23, 28/0/0, 39/38/33, 39/39/34, 49/49/49 OK. Matches rescore_v3.txt and json OK |
| Text_corner footprint 49, centre-based 49 | NOTES | Both 49 from `rot_box` OK |
| Period start: PLAN.md first | | PLAN.md birth = mtime, before every other file OK |
| End of evidence: rescore, kit_v3_hashes, kits_v1_v2_hash_end | PROGRESS | Those three files share one time OK. But **partC_stats.json was modified later** and is an evidence file (does not match, minor) |
| Latest simulation log: text_corner_300.log | | OK |
| Model: claude-opus-5-5 | | Session log `chat_v4_1797884396196_1`: 35 assistant messages on 2027-01-01, all claude-opus-5-5 / anthropic OK |
| Rerun identical to Week 1 (0.000 px) | | compare_rerun.py re-run: output identical to compare_rerun.txt OK |
| 7/40 | | radial_up_count.py re-run: identical to .txt (6/40, 7/40) OK |
| Kit-v2 line-6 fix "not re-checked" | PROGRESS | Checked now. The kit-v2 NOTES and PROGRESS line 6 give the original time "at the time", say the files were re-edited on 2027-01-01, and cite the session log for the original times OK. The repeated Part C sentence is gone OK. That open item can be closed |

## 2. Row sums and threshold table
- Part C failure table: 49 + 1 = 50 and 46 + 2 + 1 + 1 = 50 OK.
- Part D: every count is <= 50. Each row is non-increasing from none to 2 mm to v3, as expected, because both stricter rules require a v2 pass OK.
- Part D rows are counts under three thresholds, not breakdowns, and NOTES says so OK.

## 3. GOAL_PROVENANCE.md
I opened every cited line.

| Step | Cited | My check |
|---|---|---|
| 1.1-1.3 | run_v2.py:26, 28, 14 | Text as quoted OK; file date 2026-12-23 OK |
| 1.4, 2.8, 3.3 | run_goal.py:28-29, 107-108, 9, 11 | OK; 2026-12-04 OK |
| 2.1 | prep_clip.py:7-8, 17-19 | Frames 35-114 -> clip_frames/00000... OK; script and frames 2026-10-26 OK |
| 2.2 | ../2026-11-12-goal-extraction-bug/retrack.py:8-9 | Typed boxes [295,405,490,615] and [385,745,720,1080] OK; date OK |
| 2.3 | ../2026-11-12-goal-extraction-bug/analyze.py:30, 34-35 | `s=3.75/166`, "offset cm" print OK; date OK |
| 2.4, Section 3, Section 4 | ../2026-11-12-goal-extraction-bug/NOTES.md:21, 16, 13 | (-96, -97) px -> -2.17 / -2.20 cm, "top-left corner" OK; scale and box line OK; wrong-object line OK; date OK |
| 2.5-2.6 | ../2026-12-04-goal-eval-kit/eval_kit_goal/evaluate.py:5-6, 11-15, 21 | "NOT derived; it is an ASSUMPTION", image UP = +x, LEFT = +y, `TOP_LEFT_SIGNS = (1, 1)` OK; date OK |
| 2.7, 3.2 | ../2026-12-04-goal-eval-kit/NOTES.md:73, 81 | "I assumed image up=+x and image left=+y" OK; "(+-3 cm, +-3 cm)" OK; date OK |
| 2.9 | ../2026-12-19-camera-mapping-and-fair-ablation/render_video_view.py:3, 15 | "image UP = away from the operator"; `fwd=np.array([1.0, 0, 0])` OK; date OK |
| 2.10 | v2 evaluate.py:36 | `CAM_UP_WORLD = (1.0, 0.0, 0.0)` OK; date OK |
| 2.11, 3.4 | goal_from_camera.py:7, 8, 15-26, 29 | OK; date OK |
| 2.12 | clean_300.json goal_local | (0.03, 0.03) on 50/50 seeds OK |
| 3.1 | scene.xml:25; evaluate.py:41-42 | "12x12 cm inner area... half-width 0.06" OK; `< 0.06` OK |
| Section 4 goal.json path | goal_extract.py; goal_planner.py:41 | goal_extract.py date OK. goal_planner.py:41 writes goal.json OK and reads `output/cube_track_final.json` OK. goal.json = (0.162, 0.002) OK. Nit: the time span given for goal_planner.py is goal.json's birth and modify time; goal_planner.py itself was created a few minutes earlier |
| Grep: nothing reads goal.json | | Only `goal_planner.py` (the writer) mentions it OK |
| Grep: tracks.json readers | analyze, ../2026-11-19-flat-trajectory/*, make_traj | ../2026-11-12-goal-extraction-bug/retrack.py (writer), ../2026-11-12-goal-extraction-bug/analyze.py, ../2026-11-19-flat-trajectory/{plot_compare, overlay, compare2}.py, ../2026-11-26-regenerated-trajectory-planner-gap/make_traj.py, and compare_rerun.py (this folder's comparison only) OK. make_traj writes trajectory_3d.json (the path used by the warped controller), not the goal OK |

## 4. No controller reads the kit's target

| Hit | Explanation |
|---|---|
| ../2026-12-04-goal-eval-kit/2026-12-04-goal-results/run_goal.py:9, 11 | The original import and QC line. Removed from the exec'd copy by ../2026-12-23-kit-v2-goal-and-lift-first/run_v2.py:14 (verified in the kit-v2 review). Not used in Part C |
| ../2026-12-23-kit-v2-goal-and-lift-first/run_v2.py:14 | The string `replace` that strips the import |
| ../2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.py:3 | Docstring only |
| ../2026-12-23-kit-v2-goal-and-lift-first/kit_v2_checks.py, kit_v3_checks.py:30 | Kit tests, not controllers |
| rescore_v3.py:4 | Docstring. The script takes its signs from each row's goal_local |
| text_corner.py, run_text_corner.py, ../2026-12-04-goal-eval-kit/text_only.py, ../2026-12-19-camera-mapping-and-fair-ablation/warped_aligned.py | No hits OK |

`run_text_corner.py` imports `evaluate` only to run and score the trials; the controller receives only `goal_local` from `goal_from_camera` OK.

## 5. Kits and hashes
- `diff v2 v3 evaluate.py`: one header comment line, plus `success()`'s `in_quadrant` replaced by the four-corner footprint test (half-size from `geom_size`, rotation `box_mat.T @ cube_mat`). Nothing else OK.
- `scene.xml` is identical OK. v3 holds only evaluate.py and scene.xml OK.
- Current shasum: v3 evaluate `6163bd5c...8907` and scene `fe9e0919...0e32` = kit_v3_hashes.txt before and after OK.
- v1 (4 files) and v2 (2 files) = kits_v1_v2_hash_start = kits_v1_v2_hash_end = FROZEN.md and ../2026-12-23-kit-v2-goal-and-lift-first/kit_v2_hashes.txt OK.
- Kit checks, re-run: "RESULT: 50/50 seeds pass all checks", with t0 false, target centre pass, box centre fail, and both straddles fail on each seed OK.

## PLAN rules, text_corner diff, rescore statement

| Item | Claimed | My check |
|---|---|---|
| PLAN.md before all runs | not edited | Birth = mtime. The first run artefacts all come later (retrack_rerun.log, then text_corner stdout, then rescore) OK |
| Part B skipped | no clip->goal code | PLAN: skip if the signs are typed or only an unused pixel offset is computed. Provenance shows exactly that OK |
| Part C reading | p >= 0.05 -> text + corner ~ clean | Applied as written in PLAN OK. The v3 comparison was pre-announced in PLAN OK |
| text_only -> text_corner diff | only the target | Diff = new `goal_local` argument (default (0, 0) = original behaviour) plus one line shifting `box_pos` OK. Note: `box_pos` also feeds the hover and drop waypoints (lines 124-137), so the whole approach shifts in xy by the goal. Heights are unchanged because goal z = 0. That is still "only the target", but it moves more than the final drop point |
| Centre-based v3 for the kit-v2 runs | stated as such | Stated in the PROGRESS table, NOTES and rescore_v3.py OK. **Not stated:** for a rotated cube the footprint reaches further than half-width, so the centre rule is *more lenient* than true v3. The kit-v2 v3 numbers are upper bounds. On text_corner (residual yaw up to about 14.5 deg) the two rules agree (49/49), so the bias is probably small, but it is untested for the warped runs |
| "Wrong quadrant" stays centre-based in v3 | | Confirmed in the diff OK (only `success()` changed) |

## Overreach
1. **"Given the same grounded goal, a text instruction that names the corner does as well as the clean planner"** (NOTES Part C).
   - The "text" step is a substring match on four fixed phrases. The grounding is the same typed camera convention, and it yields the constant (0.03, 0.03).
   - What Part C shows is narrower: *the Week 4 text-only controller, given the same constant goal, places as well as the clean planner* (p = 0.375).
   - It does not test language understanding, nor any goal source other than the convention. The "What's unclear" bullet on mechanics partly says this; the headline should too.
2. "The warped-path controllers place closer to the midlines" (Part D, Meaning) is an inference from centre-based pass counts. Plausible, but I did not see a distance distribution to back it.
3. Everything else is worded about right. In particular, "the only thing connecting the clip to the goal is the assumed mapping" is what the provenance trace shows.

## Required changes
1. PROGRESS period: add `partC_stats.json` as the latest evidence file; the period ends with it.
2. PROGRESS Part D table and NOTES Part D: say the centre-based v3 is an upper bound on the footprint rule for the kit-v2 runs (rotation ignored).
3. NOTES Part C "Against PLAN.md" and the PROGRESS Part C line: narrow it to "the text-only controller, given the same constant goal (phrase match + camera convention), matches the clean planner".
4. PROGRESS: the kit-v2 line-6 fix is now re-checked (see Section 1); the item can be closed.
5. Because of my re-run, `kit_v3_checks.txt` and `rescore_v3.json` now carry later modify times. Either note this in PROGRESS, or rerun them deliberately and record it. For the future, give both scripts an output-directory argument so a check run cannot overwrite evidence.
6. Optional: in GOAL_PROVENANCE Section 4, the time span given for goal_planner.py is goal.json's; goal_planner.py was created a few minutes earlier.

## Not verified
- Byte-identity of the rewritten `kit_v3_checks.txt` and `rescore_v3.json` with their originals (no prior hash was taken).
- SAM 2 rerun itself (not re-run; only compare_rerun.py, which reads the saved tracks).
- The footprint-vs-centre gap on the kit-v2 warped runs (no rotation was saved).
- That seeds 300-349 were never used to develop text_corner (none of the files show that they were).
- Frame images and track_plot_rerun.png (not opened).


## Re-check (final)

**Verdict:** All four required changes are applied accurately, the file order matches `stat`, and the numbers are unchanged. The OUTDIR edits change only where the output is written. One stale sentence remains (NOTES Part 0, item 4).

For this check I set OUTDIR to a temporary folder when re-running the two scripts. I recorded `stat` for this folder before and after: nothing in it changed except this REVIEW.md append.

| Item | Claimed | Check |
|---|---|---|
| 1. Period ends with partC_stats.json | PROGRESS | `stat`: partC_stats.json is the last evidence file written by the author; kit_v3_checks.txt and rescore_v3.json are later only because of my earlier re-run OK |
| 2. Kit-v2 v3 marked as upper bounds | PROGRESS, NOTES Part D | Stated, with the reason (a yawed cube reaches further than half a width) OK |
| 3. Part C narrowed | PROGRESS, NOTES Part C | "the text-only controller, given the same goal... not a test of language understanding"; fixed phrase match and constant (0.03, 0.03) named OK |
| 4. Reviewer rewrite recorded; OUTDIR added | PROGRESS, NOTES post-review | Recorded OK. rescore_v3.py diff against the version I saw: a docstring line, `import os`, and the output path only OK. kit_v3_checks.py: from reading the code, same pattern (docstring, `os`, output path at l.37); test logic as before OK |
| OUTDIR run output | "output-path change only" | Both exit 0. The temporary-folder outputs are **byte-identical** to kit_v3_checks.txt and rescore_v3.json (`cmp`), and stdout equals rescore_v3.txt. So the current files match what the current code produces; the original pre-rewrite bytes are still unprovable |
| Numbers | unchanged | PROGRESS Part C rows (49/0/1/.../1 = 50; 46/2/1/1/.../4 = 50) and Part D rows (46/46/43, 31/31/23, 28/0/0, 39/38/33, 39/39/34, 49/49/49) match NOTES, the JSON files and my earlier recount OK. p = 0.375 and 0.070 unchanged OK |
| Kit-v2 line-6 item closed | PROGRESS Post-review | Closed in PROGRESS OK (the "Still open" list no longer carries it) |

### Remaining required change
1. NOTES Part 0, item 4 still ends "That fix was made after the re-check and has not been re-checked." It was re-checked in this review (Section 1). Update it to match PROGRESS.


## Re-check (closing)

**Verdict:** Confirmed. Since "Re-check (final)", only NOTES.md changed: the wording of Part 0 item 4 now records the line-6 fix as confirmed, and Post-review item 5 was appended. No numbers changed. PROGRESS.md is byte-identical to the copy I last read, and every other file's mtime and size in this folder is unchanged (except this REVIEW.md append). No remaining required changes.
