# FACTCHECK — Walker: The Asset Ledger, Built and Tested

Every record, number, file name and code line on screen is read from the files below by `make_sheet.py` (with asserts)
and re-checked by `make_docs.py` against the file on disk. Paths starting `walker/` are in the Walker working tree
(branch `feat/asset-ledger`, base `upstream/main` `a596b23`, uncommitted); every other path is in this folder.

**Verbatim check:** 510 on-screen code lines and table cells (both the 16:9 and 9:16 sheets) each occur exactly in
a cited source file; 4 folder listings match the folder on disk.

| Beat | On screen | Source | Status |
|---|---|---|---|
| B02 | per-call prices, 2¢ to ≈ 92¢ | `walker/asset-gen/SKILL.md:92` | resolves |
| B02 | the GDD sources-and-licenses columns | `walker/gdd/commands/w4.md:27-29` | resolves |
| B03 | every call that saves a file or spends money appends one record | `walker/asset-gen/tools/asset_gen.py:75-76` | resolves |
| B03 | the ledger file is design/asset-ledger.jsonl | `walker/asset-gen/tools/ledger.py:14` | resolves |
| B03 | line 1 keys: time, path, provider, model, prompt, refs, params, cost_cents | `evidence/e2e-gdd/asset-ledger.jsonl:1` | resolves |
| B03 | six ledger lines; costs 2, 7, 30, 0, 2, 10 | `evidence/e2e-gdd/asset-ledger.jsonl:1-6` | resolves |
| B04 | the command `$ python3 asset_gen.py ledger` (RECORD.md:160 runs it) | `RECORD.md:160` | resolves |
| B04 | the 4 table rows: crate 2¢, robot.png 7¢, robot.glb 30¢, bg.png 10¢ | `evidence/e2e-gdd/ledger_command_output.md:3-6` | resolves |
| B04 | "Total spend: 51¢ across 5 paid calls" | `evidence/e2e-gdd/ledger_command_output.md:8` | resolves |
| B04 | the file no longer on disk stays in the total | `evidence/e2e-gdd/ledger_command_output.md:9` | resolves |
| B05 | W4 fills generated rows from `asset_gen.py ledger` | `walker/gdd/commands/w4.md:31-34` | resolves |
| B05 | G1: a ledger file with no row is listed; total spend in the version block | `walker/gdd/commands/g1.md:12-16` | resolves |
| B05 | License reads UNKNOWN until a person confirms | `walker/asset-gen/SKILL.md:113` | resolves |
| B06 | 1 new file · ledger.py · 106 lines | `evidence/diffstat.txt:9` | resolves |
| B06 | 6 files edited · +80 −9 | `evidence/diffstat.txt:8` | resolves |
| B06 | base upstream/main a596b23 (footer) | `evidence/diffstat.txt:1` | resolves |
| B06 | 0 new dependencies; every existing command prints the same | `RECORD.md:78` | resolves |
| B07 | named cases: regenerated file, pipe in path, malformed line, unwritable ledger | `evidence/tests/edge_cases.txt:3-15` | resolves |
| B07 | 19 checks passed (with rig-timeout cases) | `evidence/tests/edge_cases.txt:24` | resolves |
| B07 | 60 lines, all valid JSON | `evidence/tests/parallel_writes.txt:2` | resolves |
| B08 | 6 / 6 published (godot, bevy, babylon × claude, codex) | `evidence/tests/publish_matrix.txt:2-7` | resolves |
| B08 | each line continues: unrendered-tokens=0, files-referencing-ledger=4, ledger.py-intact=yes | `evidence/tests/publish_matrix.txt:2-7` | resolves |
| B08 | pip install exit: 0 | `evidence/tests/mac_install.txt:3` | resolves |
| B08 | imports: OK · CoreMLExecutionProvider available: True · rembg_matting.py exit: 0 | `evidence/tests/mac_install.txt:9-11` | resolves |
| B08 | cut-out caption: corner alpha 0 centre alpha 254 | `evidence/tests/mac_install.txt:12` | resolves |
| B09 | the agent ran /gdd w4 silent with only the game's own files | `RECORD.md:106` | resolves |
| B09 | the 4 rows the agent wrote (Asset · Tool or model · Provider · License · Cost) | `evidence/e2e-gdd/11b-art.md:101-104` | resolves |
| B09 | the agent copied the 51¢ total | `evidence/e2e-gdd/11b-art.md:106` | resolves |
| B09 | three license decisions D-02, D-03, D-04 | `evidence/e2e-gdd/decisions.md:9-11` | resolves |
| B10 | the one-line change: charged = total_cost if a rig task exists | `walker/asset-gen/tools/asset_gen.py:417` | resolves |
| B10 | AFTER: "cost_cents": 55 on the timeout | `evidence/tests/rig_timeout_before_after.txt:11` | resolves |
| B10 | AFTER: the row records tripo3d v3.1-20260211 + animate_rig biped at 55¢ | `evidence/tests/rig_timeout_before_after.txt:15` | resolves |
| B10 | AFTER: Total spend: 55¢ across 1 paid call | `evidence/tests/rig_timeout_before_after.txt:17` | resolves |
| B10 | a timed-out GLB job already reported its cost (the "same as glb" card) | `evidence/e2e-gdd/asset-ledger.jsonl:3` | resolves |
| B11 | Tests ran offline (simulated provider calls) | `RECORD.md:96` | resolves |
| B11 | 0 paid credits used | `RECORD.md:137` | resolves |
| B11 | the live check costs 2¢ | `RECORD.md:158` | resolves |
| B11 | the two live-check commands | `RECORD.md:159-160` | resolves |
| B12 | Issue #3 on nikbearbrown/walker | `RECORD.md:5` | resolves |
| B09 | card "4 rows · 51¢ · 3 license decisions logged" | `e2e-gdd/11b-art.md:101-104,106` · `e2e-gdd/decisions.md:9-11` | resolves (4 rows counted, 51¢ on line 106, 3 decision rows) |
| B07 / B13 | 19/19 | `evidence/tests/edge_cases.txt` | resolves (19 PASS lines counted; line 24 states 19) |
| B13 | 6/6 | `evidence/tests/publish_matrix.txt:2-7` | resolves (6 lines, each "published") |
| B13 | end-to-end ✓ | `e2e-gdd/11b-art.md:101-106` | resolves (rows and total match `ledger_command_output.md` cell for cell) |
| B13 | 1 improvement (rig cost) | `walker/asset-gen/tools/asset_gen.py:417` · `tests/rig_timeout_before_after.txt:10-17` | resolves |
| B12 | evidence folder tree | `fellows/yeshwanth-b/2026-12-11-walker-asset-ledger/` | resolves (every listed path exists on disk) |
| B08 | rembg_in.png → rembg_out.png on a checkerboard | `evidence/tests/rembg_in.png`, `rembg_out.png` | resolves (the files themselves, embedded unchanged) |

## Notes on what is shown

- **Narration** is `script.md`, word for word (B00–B15).
- **Excerpts** are whole lines or one contiguous piece of a line. B03 shows line 1 of `asset-ledger.jsonl` split at its
  field boundaries, one field per row (the pieces rejoin to the exact line), then lines 1–6 from `"command"` (16:9) or
  `"path"` (9:16) through each line's `"cost_cents"` value.
- **Tables** in B04 and B09 show 5 of the 8 columns (Asset · Tool or model · Provider · License · Cost); the frame says so
  in 16:9. Source, Credit line and Hand edits are in the cited files.
- **`edge_cases.txt` line 10** is a PASS line whose wording falls under rule 2's word list, so B07 shows lines 2–9 and
  11–24 with their real line numbers; the count of 19 PASS lines includes it.
- **`g1.md`**: the prompt cites line 16; B05 shows lines 15–16 together because line 16 completes line 15's sentence
  (`total spend from the ledger`). Lines 12–14 are Walker's own spec text, shown verbatim as rule 2 allows.
- **`decisions.md`** lines 9–11 (D-02, D-03, D-04) are shown as ID + first clause; line 12 is outside the cited range.
- **9:16**: long excerpts sit in a fixed viewport that scrolls while the narration covers them; the whole text passes
  through the frame, verbatim.
- **B01 in 9:16:** the toolkit's type gate caps the portrait writer at 12 words and its arrow and middot glyphs fall
  under the portrait size floor, so 9:16 types the same three claims as "Every asset: a receipt. / 1 command: credits,
  spend. / 0 paid credits used." The 16:9 master types the brief's exact lines.
- **Paid calls:** none. The tests simulated provider calls offline; 0 paid credits used (`RECORD.md:96`, `:137`).
- **Names:** Yeshwanth (first name only) on screen and in the audio; @HumanitariansAI as serif text.
