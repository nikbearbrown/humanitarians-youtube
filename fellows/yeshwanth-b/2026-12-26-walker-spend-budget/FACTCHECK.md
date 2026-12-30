# FACTCHECK — Walker: The Spend Budget, Built and Tested

Every record, number, file name and code line on screen is read from the files below by `make_sheet.py` (with asserts)
and re-checked by `make_docs.py`. Paths are relative to this folder. `evidence/walker-dc249f1/` holds Walker files at `dc249f1`, the head of PR #6.

**Verbatim check:** 90 on-screen code lines and table cells (16:9 and 9:16 sheets) each occur exactly in a cited file.

| Beat | On screen | Source | Status |
|---|---|---|---|
| B02 | every call that spends money appends one line to the ledger | `evidence/walker-dc249f1/asset-gen/SKILL.md:113` | resolves |
| B03 | the setting, next to the API keys | `evidence/issue-5.md:13-15` | resolves |
| B03 | 200 = $2.00; optional | `evidence/walker-dc249f1/setup.md:140` | resolves |
| B03 | no budget set: no call is refused | `evidence/tests/budget.txt:1` | resolves |
| B04 | spent + this call against the budget, before each of the 5 paid commands | `evidence/walker-dc249f1/asset-gen/tools/asset_gen.py:106-110` | resolves |
| B04 | refused: no provider call, nothing charged | `evidence/tests/budget.txt:6` | resolves |
| B04 | the same in the demo run | `evidence/demo/demo.txt:3-5` | resolves |
| B05 | the refusal message: 7¢, 195¢ of 200¢, 5¢ left, ask the user | `evidence/demo/demo.txt:3` | resolves |
| B05 | the budget is the user's decision; the agent never raises it | `evidence/walker-dc249f1/asset-gen/SKILL.md:98` | resolves |
| B06 | the five paid commands and their prices | `evidence/walker-dc249f1/asset-gen/tools/asset_gen.py:5-9` | resolves |
| B07 | model 30¢, then resume 25¢ (total 55¢), then resume 0¢ | `evidence/tests/charges.txt:1-5` | resolves |
| B07 | ledger total 55¢ in the demo run | `evidence/demo/demo.txt:29` | resolves |
| B08 | killed 3D job: resume records 55¢, model and source recovered | `evidence/tests/charges.txt:62-66` | resolves |
| B08 | the model and source image in a resumed ledger line | `evidence/demo/demo.txt:33` | resolves |
| B08 | a paid video that cannot be downloaded: the agent gets its link | `evidence/walker-dc249f1/asset-gen/tools/asset_gen.py:334` | resolves |
| B08 | and the test for it | `evidence/tests/charges.txt:79` | resolves |
| B09 | 46/46 | `evidence/tests/budget.txt:47` | resolves |
| B09 | 64/64 | `evidence/tests/charges.txt:83` | resolves |
| B09 | 6/6 | `evidence/tests/publish.txt:8` | resolves |
| B10 | four 1K Gemini images asked for (4 × 7¢ = 28¢) | `evidence/agent-run/task.md:3` | resolves |
| B10 | two made, 7¢ each | `evidence/agent-run/asset-ledger.jsonl:1-2` | resolves |
| B10 | budget 20¢ · spent 14¢ · left 6¢ | `evidence/agent-run/ledger_output.txt:6` | resolves |
| B10 | the agent stopped, left the budget alone and asked | `evidence/agent-run/reply.md:1-11` | resolves |
| B12 | PR #6 is open against main, not merged | `evidence/github_status.txt:1-2` | resolves |
| all | Walker files shown are branch commit `dc249f1` | `evidence/walker-dc249f1/` | resolves (each equals `git show dc249f1:<path>`) |

## Notes on what is shown

- **Narration** is `script.md`. B12 was changed from the first draft: PR #6 was opened on 2026-12-26 after the draft was
  written, so the line now says the pull request is open and the live check is next.
- **Built, not merged.** The budget is in PR #6 (open). Chips read BUILT, TESTED or NEXT; none reads LIVE.
- **Tests** (B09) were run again on `dc249f1` on 2026-12-26, offline with simulated providers, and match the first runs
  line for line. The 19 earlier ledger checks also pass (`evidence/tests/edge_cases.txt`). No paid call was made.
- **Demo runs** (B05, B07, B08) use the branch's own code with simulated providers (`evidence/demo/demo.py`).
- **The fresh-agent run** (B10) was made before the ledger-accuracy commit. The agent worked out that a third image
  would not fit and did not attempt it, so the refusal message is not shown in that beat. Its task told it that the four
  images were approved, and that images might be placeholders (they were).
- **"Every charge is counted once"** (B01) is the short form. PR #6 lists the limits: a killed image or video call is not
  recorded, and a job that times out and is refunded later stays in the ledger. B13 says "every recorded charge".
- **Budget limits** from PR #6: `resume` is never refused, and parallel calls can go over by the price of calls in flight.
- **B11** cards ("a director / teacher / team lead sets the limit") illustrate the narration; they are not sourced facts.
- **Names:** Yeshwanth (first name only) on screen and in the audio.
