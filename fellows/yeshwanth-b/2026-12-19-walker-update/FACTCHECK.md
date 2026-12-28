# FACTCHECK — Walker Update: Two Updates Live, a Third Proposed

Every record, number, file name and code line on screen is read from the files below by `make_sheet.py` (with asserts)
and re-checked by `make_docs.py`. Paths are relative to this folder. `evidence/walker-1468f11/` holds Walker files exactly
as on `nikbearbrown/walker` `main` at `1468f11` (the merge of PR #4), taken with `git show`.

**Verbatim check:** 242 on-screen code lines and table cells (16:9 and 9:16 sheets) each occur exactly in a cited file.

| Beat | On screen | Source | Status |
|---|---|---|---|
| B02 | asset-gen makes images with Gemini or Grok and 3D models with Tripo3D | `evidence/walker-1468f11/asset-gen/SKILL.md:13` | resolves |
| B02 | paid services on the user's own keys | `evidence/issue-5.md:9` | resolves |
| B03 | before: onnxruntime-gpu and nvidia-cudnn-cu12==9.* for every platform | `evidence/macfix_diff.txt:14-15` | resolves |
| B03 | after: GPU packages only off macOS; onnxruntime on macOS | `evidence/walker-1468f11/asset-gen/tools/requirements.txt:8-10` | resolves |
| B03 | the Mac package is CoreML-capable | `evidence/walker-1468f11/setup.md:85` | resolves |
| B04 | PR #2 merged 17 Dec · 2 files · +5 −2 | `evidence/github_status.txt:6` | resolves |
| B04 | Mac install: exit 0, CoreMLExecutionProvider available (fresh venv) | `evidence/post_merge_check.txt:3-7` | resolves |
| B05 | the GDD's sources-and-licenses row: source, tool or model, provider, license | `evidence/walker-1468f11/gdd/commands/w4.md:27-29` | resolves |
| B05 | every call that saves a file or spends money appends one JSON line | `evidence/walker-1468f11/asset-gen/SKILL.md:107` | resolves |
| B05 | a ledger line holds time, path, provider, model, prompt, cost_cents | `evidence/ledger-run/asset-ledger.jsonl:1` | resolves |
| B06 | `asset_gen.py ledger` prints the ledger table (main 1468f11, re-run) | `evidence/walker-1468f11/asset-gen/tools/asset_gen.py:562-567` | resolves |
| B06 | the 4 rows: crate 2¢, robot.png 7¢, robot.glb 30¢, bg.png 10¢; License UNKNOWN | `evidence/ledger-run/ledger_output_main_1468f11.md:3-6` | resolves |
| B06 | "Total spend: 51¢ across 5 paid calls" | `evidence/ledger-run/ledger_output_main_1468f11.md:8` | resolves |
| B06 | the art step fills generated rows from the ledger, never from memory | `evidence/walker-1468f11/gdd/commands/w4.md:31-32` | resolves |
| B06 | License reads UNKNOWN until a person confirms | `evidence/walker-1468f11/asset-gen/SKILL.md:113` | resolves |
| B07 | PR #4 merged 18 Dec · 7 files · +186 −9 · merge commit 1468f11 | `evidence/github_status.txt:10` | resolves |
| B07 | 1 new file, ledger.py; requirements.txt not touched (no new dependencies) | `evidence/pr4_files.txt:3-11` | resolves |
| B07 | checked on main after the merge | `evidence/post_merge_check.txt:2` | resolves |
| B07 | 19 edge-case checks passed | `evidence/post_merge_check.txt:10` | resolves |
| B07 | 6/6 publish targets | `evidence/post_merge_check.txt:9` | resolves |
| B07 | clean Mac install | `evidence/post_merge_check.txt:5` | resolves |
| B08 | the ledger is the project's only record of source and spend | `evidence/walker-1468f11/asset-gen/SKILL.md:107` | resolves |
| B08 | an UNKNOWN license does not ship | `evidence/walker-1468f11/gdd/commands/w4.md:33-34` | resolves |
| B09 | Issue #5 is open (opened 18 Dec) | `evidence/github_status.txt:11-12` | resolves |
| B09 | Walker's guide: every call costs real money | `evidence/walker-1468f11/asset-gen/SKILL.md:13` | resolves |
| B09 | the agent decides how many calls to make | `evidence/issue-5.md:9` | resolves |
| B09 | every charge is recorded, but nothing limits it | `evidence/issue-5.md:9` | resolves |
| B10 | the person sets one optional budget next to the API keys | `evidence/issue-5.md:13-15` | resolves |
| B10 | before each paid call: spent so far (ledger) + this call vs the budget | `evidence/issue-5.md:17` | resolves |
| B10 | refused before any network call; nothing charged | `evidence/issue-5.md:18-19` | resolves |
| B10 | the agent stops and asks the person | `evidence/issue-5.md:21` | resolves |
| B11 | no budget set → unchanged; resume always allowed (free) | `evidence/issue-5.md:25-26` | resolves |
| B11 | the ledger command shows the budget left (proposed) | `evidence/issue-5.md:20` | resolves |
| B12 | tested offline with simulated providers, as for #4 | `evidence/issue-5.md:40` | resolves |
| B12 | a fresh agent with a small budget passes if it stops and asks | `evidence/issue-5.md:40` | resolves |
| B06 | ledger output on main = the 2026-12-11 test output | `evidence/ledger-run/ledger_output_main_1468f11.md` | resolves (byte-identical; asserted in make_sheet.py) |
| all | Walker files shown are main `1468f11` | `evidence/walker-1468f11/` | resolves (each file equals `git show 1468f11:<path>`; asserted in make_sheet.py) |

## Notes on what is shown

- **Narration** is `script.md`, word for word (B00–B15).
- **Live vs proposed.** Updates 1 and 2 (PR #2, PR #4) are merged into Walker's `main` (`evidence/github_status.txt`,
  `evidence/main_log.txt`). Update 3 is Issue #5, which is open: a proposal, not code. Every B09–B12 frame carries the
  PROPOSED or NEXT chip, and B10's footer says "a proposal: not built yet". The proposed command output in B11
  (`Budget: 200¢ · spent 51¢ · left 149¢`) is quoted from the issue, not from a run.
- **B06's ledger table** is a fresh run of `main`'s own ledger code on the saved 6-line test ledger from 2026-12-11
  (`evidence/ledger-run/HOW.md`). `asset_gen.py` itself imports the provider SDKs at load time, so the same function it
  calls (`ledger.render(ledger.read(path))`, `asset_gen.py:562-567`) was run directly. The output is byte-identical to the
  2026-12-11 test, which shows the merged code gives the same table. No provider was called.
- **Tables** in B06 show 5 of the 8 columns (Asset · Tool or model · Provider · License · Cost).
- **B04 / B07 "fresh Mac install"** is the post-merge check of `main` `1468f11` on 2026-12-18 (fresh venv, Apple
  Silicon, Python 3.14.4). It covers both merged updates. Provider calls in the tests were simulated offline; no paid
  credits used (`evidence/post_merge_check.txt:12`).
- **"19/19"** is the 19 edge-case checks of `test_edge_cases.py`, all passing (`post_merge_check.txt:10`).
- **B08 "Real sources"** card quotes `w4.md:31-32` with an ellipsis (`…`) where the shell variable path is left out.
- **9:16** splits each beat over more pages; the 9:16 writer and recap are re-set for the portrait frame (see
  `make_vertical.py`).
- **Paid calls:** none for this film.
- **Names:** Yeshwanth (first name only) on screen and in the audio; @HumanitariansAI as serif text.
