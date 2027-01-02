# Weekly Report: Walker Asset Ledger, Built and Tested

**Name:** Yeshwanth B. ([@YeshwanthBalaji0412](https://github.com/YeshwanthBalaji0412))
**Project:** Walker (github.com/nikbearbrown/walker)
**Reports to:** Nik Bear Brown
**Week:** December 7–13, 2026
**Reported in:** week 14 (Dec 14–20) of [EVIDENCE.md](../EVIDENCE.md) · **Hours for that week:** 29
**Slides:** [slides.html](slides.html) · **Full record:** [RECORD.md](RECORD.md) · **Evidence:** [evidence/](evidence/) · **Video:** [Drive folder](https://drive.google.com/drive/folders/1Vdo0DjYjFp8l5egp1oh2kdwgkQV5vnf8?usp=drive_link)

**Independent check:** Not yet. I am the only contributor on this work. I built, tested and merged the asset ledger (PR #4) myself, with Claude's help, and tested it again on `main` after the merge.

**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

1. Built the asset ledger proposed in Issue #3. Every generated asset now leaves a record, and one command produces the GDD sources table and the total spend.
2. Tested it on a combined branch with last week's Mac fix (PR #2): 19/19 edge cases, 60/60 parallel writes, 6/6 publish targets, the Mac install, and an end-to-end `/gdd w4` run.
3. One improvement came out of testing: a timed-out rig job now reports the cost already charged, so the ledger records it with its model and cost.

## 1. What was built

| Item | Detail |
|---|---|
| Ledger file | `design/asset-ledger.jsonl`, one JSON line per call that saves a file or spends money: time, command, path, provider, model, prompt, references, parameters, cost |
| New command | `asset_gen.py ledger`: the sources table (one row per file on disk, with its cost) and the total spend; free |
| GDD | `/gdd w4` takes its generated-asset rows from the ledger; `/gdd g1` checks that every ledger file has a row and adds the total spend to the version block; `/gdd reverse` reads the ledger as evidence |
| License | Stays `UNKNOWN` until a person confirms the provider's terms; Walker's licensing rule is unchanged |
| Size | 1 new file (`ledger.py`, 106 lines), 6 files edited (+80 −9), 0 new dependencies |
| Compatibility | Every existing command prints the same output as before; the patch applies cleanly to `upstream/main` `a596b23` |

## 2. Test results

Apple Silicon Mac, Python 3.14.4, combined branch (Mac fix `687356c` plus the ledger). Provider calls were simulated offline, so no paid credits were used. Every result has a saved output in [`evidence/tests/`](evidence/tests/).

| Test | Result |
|---|---|
| Edge cases | ✅ 19 / 19 |
| Parallel writes (60 at once) | ✅ 60 / 60 valid JSON lines |
| `publish.sh`: Godot, Bevy, Babylon × Claude, Codex | ✅ 6 / 6 |
| Mac install, imports, CoreML, background removal | ✅ exit 0 |
| End to end: a fresh agent ran `/gdd w4` in a published test game | ✅ found the ledger through Walker's instructions; 4 rows and the 51¢ total copied unchanged; 3 license decisions logged ([`evidence/e2e-gdd/`](evidence/e2e-gdd/)) |
| Rig timeout | ✅ now recorded at 55¢ with its model ([`rig_timeout_before_after.txt`](evidence/tests/rig_timeout_before_after.txt)) |

## 3. Links

| Item | Link | Status |
|---|---|---|
| Issue #3 (ledger) | https://github.com/nikbearbrown/walker/issues/3 | open |
| PR #4 (ledger) | https://github.com/nikbearbrown/walker/pull/4 | merged 2026-12-18 (`1468f11`); commit `2c7ee8b` |
| PR #2 (Mac fix) | https://github.com/nikbearbrown/walker/pull/2 | merged 2026-12-17 (`1f12c5c`) |
| Full record and patch | [RECORD.md](RECORD.md) · [evidence/asset-ledger.patch](evidence/asset-ledger.patch) | — |

## Presented

- [slides.html](slides.html): 16 slides. Open the file in a browser and move between slides with the arrow keys.
- The video, built with the brutalist.art toolkit from [script.md](script.md) and [BRUTALIST-PROMPT.md](BRUTALIST-PROMPT.md): [Drive folder](https://drive.google.com/drive/folders/1Vdo0DjYjFp8l5egp1oh2kdwgkQV5vnf8?usp=drive_link).

## Next week

- Run the 2¢ live check (steps in [RECORD.md](RECORD.md) §6) and add its output to `evidence/`.
- Done: PR #2 and PR #4 merged into `main`, re-checked after the merge ([post_merge_check.txt](evidence/tests/post_merge_check.txt)).
