# FACTCHECK — claude-hai-walker-weekly

Every on-screen excerpt and spoken claim, mapped to its evidence. Evidence is re-run by
`evidence/run_evidence.sh <scratch>`. It clones `nikbearbrown/walker` main (`a596b23`) and the fork branch
`YeshwanthBalaji0412:fix/macos-requirements` (PR #2 head `687356c`). The run used an arm64 Mac (macOS 26.6.2)
with Homebrew Python 3.14.4. Nothing was pushed, and no paid API was called: `asset_gen.py` is read, never run.

| Beat | Claim | Tag | Evidence |
|---|---|---|---|
| B02 | `requirements.txt` on main lists `onnxruntime-gpu` (line 8) and `nvidia-cudnn-cu12==9.*` (line 9) | OBSERVED | `fix.txt` "main: requirements.txt" |
| B02 | `pip install -r` on main fails on a Mac: the two ERROR lines shown, exit 1 | OBSERVED | `main-install.txt` |
| B03 | PR #2 adds `platform_system` markers: NVIDIA packages on non-Darwin, `onnxruntime` on Darwin; plus a `setup.md` note | PROPOSED | `fix.txt` diff (2 files, +5 −2: 3 requirement lines, 1 note line + 1 blank) |
| B03 | Linux and Windows install what they did before | PROPOSED | `fix.txt` marker check: Linux / Windows → `onnxruntime-gpu, nvidia-cudnn-cu12==9.*`; Darwin → `onnxruntime` |
| B04 | PR head installs on the Mac: exit 0; only `onnxruntime 1.32.0`, no NVIDIA package | OBSERVED | `mac-test.txt` |
| B04 | imports OK; providers include `CoreMLExecutionProvider` | OBSERVED | `mac-test.txt` |
| B04 | `rembg_matting.py` on a generated red-circle test image: exit 0; RGBA output, corner alpha 0, centre alpha 254 | OBSERVED | `mac-test.txt`, `test-in.png`, `test-out.png` (shown as-is) |
| B05 | Branch `fix/macos-requirements`; Issue #1 open; PR #2 open, "Fixes #1"; nothing merged | OBSERVED / PENDING | `ledger.txt` GitHub API listing (2026-12-08 UTC); PR #2 `merged: false` |
| B06 | w4 asks for one row per asset (source / model / provider / license / credit); UNKNOWN license does not ship; w5 the same for audio; g1 lists gaps | OBSERVED | `ledger.txt`: `w4.md:27-31`, `w5.md:25-29`, `g1.md:12` |
| B07 | `asset_gen.py` holds the model IDs, the prompt, the reference image and the costs at call time | OBSERVED | `ledger.txt`: lines 39, 72, 74, 80, 81, 118, 123 |
| B07 | It prints `{ok, cost_cents, path}` only; 3D jobs write a `.tripo.json` resume sidecar (kind, preset, pbr, status, task IDs) | OBSERVED | `ledger.txt` `result_json`, sidecar fields; `SKILL.md:96` |
| B07 | The skill's README manifest is kept by hand: Name / Description / Size / Path / Cost | OBSERVED | `SKILL.md:116-124` |
| B07 | "after the context is compacted, that memory is gone" | reasoning | Follows from the two rows above: nothing on disk holds model, prompt or license. Not a measured failure. |
| B08 | `SKILL.md:92`: confirm with the user before generating; nothing totals spend; asset-gen/ has 0 hits for ledger, budget, total spend, license | OBSERVED | `ledger.txt` |
| B09–B11 | The ledger record, the `ledger` command, the w4 / w5 / g1 wiring, "1 tool, 3 spec files, 0 new dependencies" | PROPOSED | Design from the brief. Not built, and no issue filed yet. |
| B12 | Record only vs record + spend cap | PENDING | A maintainer decision. |

The brief's slide 06 reads "ISSUE #1 · PR waits for approval". On GitHub the PR is #2 (issues and PRs share
numbers), and the film says so.

Brief wording adjusted for accuracy:
- "Nothing is written down" becomes "apart from a resume file for 3D jobs".
- "4 lines" becomes "3 requirement lines + 1 setup note". The PR diff is +5 −2, including one blank line.
- "Spend: confirmed once" becomes "confirmed before generating" (`SKILL.md:92`).

The `main-install.txt` run also printed an unrelated first `ERROR: Ignored the following versions…` line: a
Requires-Python notice for another package. The film shows only the two `onnxruntime-gpu` lines.
