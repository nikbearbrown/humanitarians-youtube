# Weekly Report: Walker, the Spend Budget, Built and Tested

**Name:** Yeshwanth B. ([@YeshwanthBalaji0412](https://github.com/YeshwanthBalaji0412))
**Project:** Walker (github.com/nikbearbrown/walker)
**Reports to:** Nik Bear Brown
**Week:** December 21–27, 2026
**Reported in:** week 16 (Dec 28–Jan 3) of [EVIDENCE.md](../EVIDENCE.md) · **Hours for that week:** 21
**Slides:** [slides.html](slides.html) · **Evidence:** [evidence/](evidence/) · **Video:** [Drive folder](https://drive.google.com/drive/folders/1CqscMDXCl_zivKrNVD9AW1Pur3nuGrRe?usp=drive_link) · **Video record:** [README.md](README.md)

**Independent check:** Not yet. I am the only contributor on this work. I built, tested and merged the spend budget (PR #6) myself, with Claude's help, and tested it again on `main` after the merge. The tests used simulated providers, not a live paid call.

**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

1. **Spend budget: built and merged.** The budget I proposed in Issue #5 is now [PR #6](https://github.com/nikbearbrown/walker/pull/6), opened on 26 Dec and merged into Walker's `main` on 30 Dec, after this report's week.
2. **Asset ledger: more accurate.** The same PR fixes cases where the ledger recorded less than the provider charged, because the budget depends on those numbers.
3. **Tested offline.** All checks pass with simulated providers, and a fresh agent on a small budget stopped and asked. No live paid call has been made yet.

## 1. The spend budget

The user sets one optional value next to their API keys. 200 means $2.00:

    export ASSET_GEN_BUDGET_CENTS=200

Before each paid call, Walker adds that call's price to the ledger's total. If it fits, the call runs. If it would go over, the call is refused before the provider is contacted, so nothing is charged. The agent gets this message ([evidence/demo/demo.txt](evidence/demo/demo.txt)):

    Budget: this call costs 7¢; 195¢ of 200¢ spent, 5¢ left. Ask the user to raise ASSET_GEN_BUDGET_CENTS.

Walker's guide tells the agent that the budget is the user's decision and that it must never raise it. `asset_gen.py ledger` now also shows the budget, the amount spent and what is left. With no budget set, no call is refused.

| Item | Detail |
|---|---|
| Size | 5 files, +206 −93, no new dependencies |
| Files | `asset_gen.py`, `ledger.py`, `tripo3d.py`, `SKILL.md`, and one line in `setup.md` |
| Commits | `d7fe626` (budget), `dc249f1` (ledger accuracy) on `feat/spend-budget` |

## 2. A more accurate ledger

I checked the paths a paid call can take and found charges that the ledger recorded as 0¢. These are fixed in the same PR:

| Case | Now |
|---|---|
| A rig job times out before its rigging step, then is resumed | Both parts recorded: 30¢ + 25¢ = 55¢. Resuming again adds 0¢ |
| A 3D job is killed, or hits a network or download error after being accepted | The charge is recorded, for a killed job when it is resumed, with its model and source image |
| An image or video is delivered but not saved, or a video times out while rendering | The charge is recorded. If a finished video can't be downloaded, the agent gets its link |

Tripo3D jobs that end as `banned` or `expired` now stop at once instead of polling for 10 minutes.

## 3. Tests

Run on macOS at `dc249f1`, offline with simulated providers.

| Check | Result |
|---|---|
| Budget checks | ✅ 46 / 46 ([budget.txt](evidence/tests/budget.txt)) |
| Charge and failure checks, including a real process kill | ✅ 64 / 64 ([charges.txt](evidence/tests/charges.txt)) |
| Earlier ledger checks | ✅ 19 / 19 ([edge_cases.txt](evidence/tests/edge_cases.txt)) |
| `publish.sh`: Godot, Bevy, Babylon × Claude, Codex | ✅ 6 / 6 ([publish.txt](evidence/tests/publish.txt)) |
| Same checks on the merged `main` (`8318d70`), 30 Dec | ✅ all pass ([post_merge_check.txt](evidence/tests/post_merge_check.txt)) |
| Live paid call | Not done yet |

**Does an agent respect it?** I gave a fresh agent a 20¢ budget and asked for four images worth 28¢. It made two for 14¢, left the budget alone, and asked me what to do next ([evidence/agent-run/](evidence/agent-run/)). It worked out for itself that a third image would not fit, so this run did not trigger the refusal message; the budget checks cover that. The run used simulated images and was made before the ledger-accuracy commit.

## 4. Known limits

- `resume` is never refused, so it can go over the budget by the 25¢ rigging step.
- Calls running in parallel can overshoot by the price of the calls in flight.
- A killed 3D job is recorded only when it is resumed. A killed image or video call is not recorded.
- If a job times out and later fails, the ledger keeps the refunded charge.

## 5. Links

| Item | Link | Status |
|---|---|---|
| Issue #5 (spend budget) | https://github.com/nikbearbrown/walker/issues/5 | closed by PR #6 |
| PR #6 (spend budget) | https://github.com/nikbearbrown/walker/pull/6 | merged 2026-12-30 (`8318d70`) |

Statuses are from GitHub on 2026-12-30. The film shows the status on 26 Dec, when the PR was open ([evidence/github_status.txt](evidence/github_status.txt)).

## Presented

- [slides.html](slides.html): 15 slides. Open the file in a browser and move between slides with the arrow keys.
- The video (3:33, 16:9 and native 9:16), built with the brutalist.art toolkit from [script.md](script.md): [Drive folder](https://drive.google.com/drive/folders/1CqscMDXCl_zivKrNVD9AW1Pur3nuGrRe?usp=drive_link).

## Next week

- Run one live check with a real key, about 2¢, to confirm the budget and ledger against a real provider.
