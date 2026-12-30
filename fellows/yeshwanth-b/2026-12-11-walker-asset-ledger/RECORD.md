# Walker Asset Ledger: complete record of the update

**Contributor:** Yeshwanth B. ([@YeshwanthBalaji0412](https://github.com/YeshwanthBalaji0412))
**Project:** Walker (github.com/nikbearbrown/walker) · **Reports to:** Nik Bear Brown
**Issue:** [#3](https://github.com/nikbearbrown/walker/issues/3) · **Branch:** `feat/asset-ledger` on the fork, based on `upstream/main` `a596b23`
**Status (2026-12-11):** built and tested; committed as `2c7ee8b` on `feat/asset-ledger`; PR [#4](https://github.com/nikbearbrown/walker/pull/4) merged into `main` on 2026-12-18 (`1468f11`)
**Related:** Mac install fix, Issue [#1](https://github.com/nikbearbrown/walker/issues/1) → PR [#2](https://github.com/nikbearbrown/walker/pull/2) (merged 2026-12-17)

This file records what the update is, every decision behind it, every test with its saved output, and the next step. The evidence is in [`evidence/`](evidence/).

---

## 1. Background

Walker's asset tool (`asset-gen/tools/asset_gen.py`) makes game art through paid AI services: Grok (xAI) and Gemini (Google) for images, Grok for video, and Tripo3D for 3D models, rigs and animations. Each call costs 2¢ to 60¢.

The GDD skill requires a **sources-and-licenses row for every asset**: source, model, provider, license and credit. An asset with an unknown license does not ship (`gdd/commands/w4.md`, `w5.md`, `g1.md`).

The asset tool has the model, prompt, reference images and cost at the moment it makes an asset. Before this update, the file it saved for each asset was a resume sidecar for 3D jobs. This update saves the full details, so:

- **Memory:** the sources table is now read from a saved record instead of the agent's working memory, so it stays complete across long runs and context compaction.
- **Spend:** each paid call is still confirmed with the user beforehand, and the ledger now adds every call into a **running total**.

## 2. The update

Every `asset_gen.py` call that saves a file or spends money now **appends one JSON line** to `design/asset-ledger.jsonl`. A new free command, `asset_gen.py ledger`, prints the sources table that `/gdd w4` needs, plus the total spend.

### Flow

1. **Approve:** the user approves a paid generation. This step is unchanged; Walker already asks.
2. **Generate:** `asset_gen.py` makes the asset.
3. **Record:** it appends one record (time, command, path, provider, model, prompt, reference inputs, parameters, cost) to the ledger. A failed call that was still charged is recorded with its error.
4. **Report:** `asset_gen.py ledger` prints one table row per file still on disk, with its cost including retries, and the total spend across all paid calls, including files later deleted.
5. **Use in the GDD:**
   - `/gdd w4` (art) takes its generated-asset rows from that command, not from memory.
   - `/gdd g1` checks that every ledger file has a row in the GDD and puts the total spend in the version block.
   - `/gdd reverse` uses the ledger as evidence.
6. **License check:** the license stays `UNKNOWN` until a person confirms the provider's terms. Walker's existing rule still applies: an asset with an unknown license does not ship.

### Example record

Line 2 of [`evidence/e2e-gdd/asset-ledger.jsonl`](evidence/e2e-gdd/asset-ledger.jsonl):

```json
{"time": "2026-12-11T23:15:41+00:00", "command": "image", "ok": true, "path": "assets/img/robot.png", "cost_cents": 7, "provider": "Google", "model": "gemini-3.1-flash-image-preview", "prompt": "small robot hero, 3/4 view, solid white background", "refs": [], "params": {"size": "1K", "aspect_ratio": "1:1"}}
```

### Example `asset_gen.py ledger` output

From the end-to-end test, saved in [`evidence/e2e-gdd/ledger_command_output.md`](evidence/e2e-gdd/ledger_command_output.md):

```
| Asset | Source | Tool or model | Provider | License | Credit line | Hand edits | Cost |
|---|---|---|---|---|---|---|---|
| assets/img/crate.png | generated | grok-imagine-image | xAI | UNKNOWN | Generated with grok-imagine-image (xAI) | none recorded | 2¢ |
| assets/img/robot.png | generated | gemini-3.1-flash-image-preview | Google | UNKNOWN | Generated with gemini-3.1-flash-image-preview (Google) | none recorded | 7¢ |
| assets/glb/robot.glb | generated | tripo3d v3.1-20260211 | Tripo3D | UNKNOWN | Generated with tripo3d v3.1-20260211 (Tripo3D) | none recorded | 30¢ |
| assets/img/bg.png | generated | gemini-3.1-flash-image-preview | Google | UNKNOWN | Generated with gemini-3.1-flash-image-preview (Google) | none recorded | 10¢ |

Total spend: 51¢ across 5 paid calls
1 recorded file is no longer on disk and left out of the table; its cost is in the total.
```

## 3. Files changed

The full diff is [`evidence/asset-ledger.patch`](evidence/asset-ledger.patch) and the line counts are in [`evidence/diffstat.txt`](evidence/diffstat.txt). The patch applies cleanly to `upstream/main` `a596b23`.

| File | Change |
|---|---|
| `asset-gen/tools/ledger.py` | **New, 106 lines.** Append-only writer (one `write()` per record, so parallel calls stay separate; a write error prints a warning and the asset is always kept), a reader that skips malformed lines with a warning, and the table renderer. Python standard library only. |
| `asset-gen/tools/asset_gen.py` | `result_json` (the single exit point of every command) appends a record. `_ledger_record` builds it per command. New `ledger` subcommand. **Rig timeout fix:** a `rig` timeout now reports the cost already charged (30¢ for the mesh, plus 25¢ once the rig task is submitted) instead of 0¢, matching `glb`. |
| `asset-gen/SKILL.md` | New "Ledger" section: what is recorded, the command, and that the license stays `UNKNOWN` until a person confirms it. |
| `gdd/SKILL.md` | Dispatch step 3 now creates the template files whenever `design/DESIGN-STATUS.json` is not yet present, instead of only when the `design/` folder is missing. Without this, a ledger written before any `/gdd` command would leave the GDD without its status file. |
| `gdd/commands/w4.md` | Generated-asset rows come from `asset_gen.py ledger`. With `reverse`, the ledger makes source, model and provider `[OBSERVED]`. |
| `gdd/commands/g1.md` | Every ledger file must have a row in the art or sound section (the completeness check lists any that need one). The version block includes the total spend. |
| `gdd/commands/reverse.md` | The pass 1 inventory includes the ledger when one exists. |

**Unchanged:** every existing command's stdout JSON, the `.tripo.json` resume sidecars, the README asset manifest (which keeps in-game sizes), and `requirements.txt` (no new dependencies).

## 4. Decisions

| Decision | Choice | Reason |
|---|---|---|
| Spend cap | **Record only, no cap** | Keeps the change small; Walker's CONTRIBUTING.md is wary of new configuration options. Raised as an open question on #3. |
| Calls that end in an error but were charged | **Recorded** | The money was spent. |
| Calls that end in an error at no charge | **Not recorded** | Nothing was made or spent. |
| Deleted or replaced files | **Left out of the table, counted in the total** | The table lists what exists; the total is what was spent. |
| Format | **JSON Lines (`.jsonl`)** | One record per line, append-only, so a crash can't corrupt earlier records and any tool can read it. |
| Location | **`design/asset-ledger.jsonl`** | Next to the GDD it serves. Published games git-ignore `assets/` but not `design/`, so the ledger is committed with the game. |
| Specs changed | **`w4`, `g1`, `reverse`, and `gdd/SKILL.md`** | `w5` (audio) is unchanged because asset-gen makes no audio. |
| Out of scope | A spend cap, manually adding non-generated assets, a per-provider spend breakdown, an `--all` flag | Kept the PR small. |
| Why not the existing README asset manifest? | — | The manifest is written by the agent from memory; the ledger is written by the tool at the moment it knows the facts. |

## 5. Tests and results

All tests ran on an Apple Silicon Mac with Python 3.14.4, on a combined test branch (`test/ledger-macos`) holding the Mac fix commit `687356c` plus the ledger changes. The paid provider calls were **simulated offline** (no paid credits used); everything else ran for real. Scripts and outputs are in [`evidence/tests/`](evidence/tests/).

| # | Test | Result | Evidence |
|---|---|---|---|
| 1 | **Mac install:** fresh venv, `pip install -r requirements.txt`, imports, CoreML, `rembg_matting.py` on a real image | ✅ exit 0, CPU `onnxruntime` 1.32.0, no NVIDIA packages, imports OK, CoreML available; cut-out has corner alpha 0 and centre alpha 254 | `mac_install.txt`, `rembg_in.png` → `rembg_out.png` |
| 2 | **Basic flow:** Grok image, Gemini image with a reference, charged 3D timeout, free resume, deleted file | ✅ all checks passed; total 44¢ across 4 paid calls | `test_basic_flow.py`, `basic_flow.txt` |
| 3 | **Edge cases, 19 checks** | ✅ 19/19 passed | `test_edge_cases.py`, `edge_cases.txt` |
| 4 | **Parallel writes:** 60 simultaneous appends of ~3 KB each | ✅ 60 lines, all valid JSON | `parallel_writes.txt` |
| 5 | **Publishing:** `publish.sh` for Godot, Bevy and Babylon × Claude and Codex | ✅ 6/6 published, 0 unfilled path tokens, 4 files reference the ledger, `ledger.py` arrives unchanged | `publish_matrix.txt` |
| 6 | **Rig timeout,** before and after the fix | ✅ Before: 0¢ and model `unknown`. After: 55¢ with model `tripo3d v3.1-20260211 + animate_rig biped` | `test_rig_timeout.py`, `rig_timeout_before_after.txt` |
| 7 | **End-to-end GDD:** a published Godot test game whose ledger was filled by simulated generations, then `/gdd w4 silent` run by a fresh agent that knew only the game's own files and wasn't told about the ledger | ✅ The agent found `asset_gen.py ledger` through Walker's instructions, copied the 4 rows and the 51¢ total unchanged, logged the 3 `UNKNOWN` licenses as decisions with deadlines, created `DESIGN-STATUS.json` and `decisions.md` from templates (the `gdd/SKILL.md` fix working), and left the ledger untouched. It also compared the ledger with the files on disk: the simulated generations had saved plain 64×64 test squares, and the agent logged this as decision D-05 | `e2e-gdd/` |
| 8 | **Repository hygiene:** ledger and test branches identical, `git diff --check` clean, patch applies to `upstream/main` | ✅ | `diffstat.txt`, `asset-ledger.patch` |

**The 19 edge-case checks:**
- **Output and records:**
  - stdout result unchanged
  - a regenerated file gives one row with the summed cost
  - `./assets/x` and `assets/x` are one file
  - a `|` in a file name is escaped in the table
  - video, rig and retarget records are correct
- **Error handling:**
  - charged calls that end in an error are recorded with the error and left out of the table
  - errors at no charge are not recorded
  - the `ledger` command itself is not recorded
  - the total equals the sum of all records
- **Robustness:**
  - a malformed line is skipped with a warning
  - a read-only ledger prints a warning and the asset is still saved
  - a fresh project's `design/` holds only the ledger
  - cents format correctly (5¢, $1.50)
- **Rig timeouts:**
  - after the rig task is submitted, the timeout reports 55¢
  - after the resume, the model is kept and the 55¢ shows in both the row and the total
  - a timeout during the mesh stage reports 30¢

### Improvement found during testing

The final code review looked at how each command reports cost when a Tripo3D job times out. `glb` reports the cost already charged; `rig` now does the same: 30¢ for the mesh, plus 25¢ once the rig task is submitted. The ledger then records a timed-out rigged character with its model and its cost, and the free `resume` links back to it. Tripo3D jobs often take a long time (Walker's notes say they "routinely sit at 99%"), and rigged characters are the most valuable assets to track. It's a one-line change in `cmd_rig`, shown before and after in `evidence/tests/rig_timeout_before_after.txt`.

### Next step: live check

- **A live paid generation (2¢).** The tests used simulated provider responses, so no paid credits were spent. The ledger builds each record from the command's own arguments and Walker's model constants, so the same code runs with a live key, and the network code is Walker's own, unchanged. The steps are in section 6.
- **Linux and Windows** (for the Mac fix): the platform markers resolve the original GPU packages there, checked for PR #2.

### Suggestions from the end-to-end agent

- **Ledger wording, optional:**
  - spell out that a person confirms the license, and that hand edits list what was done to a file after generation
  - show the hand-edits column blank instead of "none recorded"
- **Wider GDD skill, for a future update:**
  - how silent mode works with the "run `v1` first" rule
  - a label for raw generated files
  - a date format for deadlines in `decisions.md`

## 6. How to reproduce

```bash
# combined branch: Mac fix + ledger
python3 -m venv venv && venv/bin/pip install -r asset-gen/tools/requirements.txt
venv/bin/python evidence/tests/test_edge_cases.py  <walker>/asset-gen/tools  "$(mktemp -d)"
venv/bin/python evidence/tests/test_basic_flow.py  <walker>/asset-gen/tools
venv/bin/python evidence/tests/test_rig_timeout.py <walker>/asset-gen/tools
# real paid check (2¢, needs XAI_API_KEY), run from a game project root:
python3 <walker>/asset-gen/tools/asset_gen.py image --prompt "a red wooden crate, solid white background" -o assets/crate.png
python3 <walker>/asset-gen/tools/asset_gen.py ledger
```

## 7. Process log (for FRICTIONAL.md)

- **2026-12-07:** proposed the ledger after the Mac fix and filed it as Issue #3, with a walkthrough video made with the brutalist.art toolkit and a `slides.html` deck (see `../2026-12-07-walker-weekly/`).
- **2026-12-08:** presented at the weekly meeting. Nik described the ledger as "memory for the game." I set the approach: finalise the full flow, results and scope first, then build.
- **2026-12-11:**
  - **Rules check:** checked the proposal against Walker's CONTRIBUTING.md and CLAUDE.md.
  - **Decisions:** settled the scope (section 4).
  - **Compatibility:** made sure a ledger written before any `/gdd` command works with the GDD's template setup, with one line in `gdd/SKILL.md`.
  - **Test branch:** built a combined test branch with the Mac fix and ran the tests in section 5.
  - **Improvement:** the final code review identified the rig-timeout cost reporting, confirmed it with a test, and updated it.
  - **Commits:** I make the commits, push and open the PR myself.
- **Claude's contribution:** Claude wrote the code, tests and this record. I decided the scope, which recommendations to accept, the timing, and the review points.
