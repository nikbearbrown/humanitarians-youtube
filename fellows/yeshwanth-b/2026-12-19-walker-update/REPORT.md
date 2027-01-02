# Weekly Report: Walker Update, Two Updates Live, a Third Proposed

**Name:** Yeshwanth B. ([@YeshwanthBalaji0412](https://github.com/YeshwanthBalaji0412))
**Project:** Walker (github.com/nikbearbrown/walker)
**Reports to:** Nik Bear Brown
**Week:** December 14–20, 2026
**Reported in:** week 15 (Dec 21–27) of [EVIDENCE.md](../EVIDENCE.md) · **Hours for that week:** 28
**Slides:** [slides.html](slides.html) · **Evidence:** [evidence/](evidence/) · **Video:** [Drive folder](https://drive.google.com/drive/folders/1HLJWkEFdX0suD5-XxCEiDx0ZEvXZ-reI?usp=drive_link) · **Video record:** [README.md](README.md)

**Independent check:** Not yet. I am the only contributor on this work. I built, tested and merged the Mac install fix (PR #2) and the asset ledger (PR #4) myself, with Claude's help, and tested both again on `main` after the merges.

**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

1. **Mac install fix: live.** PR #2 was merged into Walker's `main` on 17 Dec, closing Issue #1.
2. **Asset ledger: live.** PR #4 was merged on 18 Dec, closing Issue #3. After both merges I checked `main` again: 19/19 edge cases, 6/6 publish targets and a clean Mac install.
3. **Spend budget: proposed.** I opened Issue #5 on 18 Dec for an optional budget that stops paid generation before it goes over. Nothing in it is built yet.

## 1. Live: Mac install fix (PR #2)

The asset generator's `requirements.txt` listed `onnxruntime-gpu` and `nvidia-cudnn-cu12`, which have no macOS builds, so `pip install` failed on every Mac. The requirements now choose by platform: macOS installs the standard `onnxruntime`, which runs on Apple's Core ML, and other systems keep the GPU packages ([evidence/macfix_diff.txt](evidence/macfix_diff.txt)).

| Item | Detail |
|---|---|
| Change | `asset-gen/tools/requirements.txt` (3 lines) and a 1-line note in `setup.md`; 2 files, +5 −2 |
| Merged | 2026-12-17, merge commit `1f12c5c` |
| Check on `main` | Fresh install exit 0; `onnxruntime` 1.32.0 with `CoreMLExecutionProvider` available |

## 2. Live: asset ledger (PR #4)

Every call that saves a file or spends money now appends one line to `design/asset-ledger.jsonl`: time, command, file, provider, model, prompt, references, parameters and cost. One free command, `asset_gen.py ledger`, turns that file into the GDD sources table and the total spend. `/gdd w4` fills its asset rows from the ledger instead of from memory, and every license stays `UNKNOWN` until a person confirms it.

| Item | Detail |
|---|---|
| Size | 7 files changed, 1 of them new (`ledger.py`), +186 −9, no new dependencies ([evidence/pr4_files.txt](evidence/pr4_files.txt)) |
| Merged | 2026-12-18, merge commit `1468f11` |
| Ledger output on `main` | `main`'s own ledger code re-run on the saved 2026-12-11 test ledger: 4 rows, 51¢ across 5 paid calls, byte-identical to the original test ([evidence/ledger-run/](evidence/ledger-run/)) |

### Post-merge check of `main` (`1468f11`)

Apple Silicon Mac, Python 3.14.4, fresh virtual environment. Provider calls were simulated offline, as in the original tests, so no paid credits were used ([evidence/post_merge_check.txt](evidence/post_merge_check.txt)).

| Check | Result |
|---|---|
| Fresh install of `asset-gen/tools/requirements.txt` | ✅ exit 0; imports OK |
| `py_compile` of `asset_gen.py` and `ledger.py` | ✅ OK |
| `publish.sh`: Godot, Bevy, Babylon × Claude, Codex | ✅ 6 / 6 |
| Edge cases (with the rig-timeout cases) | ✅ 19 / 19 |
| Basic flow | ✅ all checks passed |

## 3. Proposed: spend budget (Issue #5)

Walker's own guide says "These are paid APIs — every call costs real money" (`asset-gen/SKILL.md:13`), and the agent decides how many calls to make and how often to retry. Since PR #4 every charge is recorded, but nothing limits it. Issue #5 proposes an optional budget that the person sets next to their API keys ([evidence/issue-5.md](evidence/issue-5.md)):

    export ASSET_GEN_BUDGET_CENTS=200

Before each paid call, asset-gen checks the money already spent (the ledger's total) plus this call's price against the budget. If the call fits, it runs. If not, it is refused before any network call, so nothing is charged or recorded, and the agent stops and asks the person. `asset_gen.py ledger` adds a line showing the budget, the spend and what is left.

| Case | Proposed behaviour |
|---|---|
| No budget set | Unchanged |
| `resume` | Always allowed (free; completes work already paid for) |
| `rig` | Checked at its full 55¢ |
| `video` | Checked at 5¢ × requested seconds |
| Exactly at the limit | Allowed; refused only if the call would go over |
| Invalid value | Clear error, no call made |

Scope: `asset_gen.py`, `ledger.py` and `asset-gen/SKILL.md`; no new dependencies and no GDD changes.

## 4. Links

| Item | Link | Status |
|---|---|---|
| Issue #1 (Mac install) | https://github.com/nikbearbrown/walker/issues/1 | closed 2026-12-17 |
| PR #2 (Mac fix) | https://github.com/nikbearbrown/walker/pull/2 | merged 2026-12-17 (`1f12c5c`) |
| Issue #3 (ledger) | https://github.com/nikbearbrown/walker/issues/3 | closed 2026-12-18 |
| PR #4 (ledger) | https://github.com/nikbearbrown/walker/pull/4 | merged 2026-12-18 (`1468f11`) |
| Issue #5 (spend budget) | https://github.com/nikbearbrown/walker/issues/5 | open; maintainer response pending |

Statuses are from the GitHub API on 2026-12-18 ([evidence/github_status.txt](evidence/github_status.txt)); `main`'s log is in [evidence/main_log.txt](evidence/main_log.txt).

## Presented

- [slides.html](slides.html): 17 slides. Open the file in a browser and move between slides with the arrow keys.
- The video, built with the brutalist.art toolkit from [script.md](script.md): [Drive folder](https://drive.google.com/drive/folders/1HLJWkEFdX0suD5-XxCEiDx0ZEvXZ-reI?usp=drive_link).

## Next week

- Build the spend budget on a new branch and test it offline, the same way as the ledger: under, at and over the limit; refused calls never reach the provider and are not recorded; `resume` with nothing left; rig and video pricing; invalid values; a missing ledger; the parallel-overshoot bound; and `publish.sh` for all 6 targets.
- End-to-end test: a fresh agent with a small budget is asked for more than it allows. It passes if the agent stops and asks.
- Then open the PR for Issue #5.
