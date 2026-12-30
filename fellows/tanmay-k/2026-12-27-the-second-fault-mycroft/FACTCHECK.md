# Week 37 work video: fact check for "The Second Fault"

Figures come from running the workflow's own JavaScript in Node on files in the Mycroft repository at `a2fb3f6`
(the merge of pull request 124). n8n was not run. The repair exists only in memory: in the node `Calculate Daily Return`,
`daily_return` and `daily_return_pct` are taken from the incoming record instead of the node's own recalculation. The
saved file is `data/mycroft-main/n8n_Workflows/Portfolio_Intelligence_Agent/data/daily_summaries.csv`; the sample inputs
and the parity check are under `data/raw/` and `data/verified/portfolio-intelligence-agent-complete-with-rag/`. The names
in the Evidence column (such as `clean_week_original`) label the cases of the measurement run.

| # | Claim in the script | Evidence |
|---|---|---|
| F1 | Pull request 124, merged; 110 files added, none changed | `gh pr view 124`; merge `a2fb3f6`; `git diff --name-status` shows 110 A |
| F2 | All six steps in sample mode; thirteen invented sample sets | merged scripts and `sample/manifest.json` |
| F3 | Python version of the ten code nodes; 4,976 node outputs compared, 0 differ | `parity-check.json` |
| F4 | Sample week: earlier step gets 0.80%, email shows 0.00% | `clean_week_original` (yesterday 16,895.29; today 17,030.45) |
| F5 | Why: the last step recalculates and receives no file | export connections; `run-approved-tools.py` wiring notes |
| F6 | Repair (last step takes the earlier step's number): 0.80% | `clean_week_repaired` |
| F7 | Same repair on the saved summaries file: still 0.00%, no yesterday | `saved_file_repaired` (yesterday null) |
| F8 | The saved file: 7 earlier days, then 8 appended runs; the reader counts 49 days | `saved_file`, `days_read` |
| F9 | Its last line is the end of a model reply, followed by two values | `last_line_of_saved_file` |
| F10 | The reader takes the second comma part of the last line as yesterday's total | `Parse Summaries CSV` code |
| F11 | The workflow appends that file itself | nodes `Convert Summary to CSV` and `Append Daily Summary` (`append: true`); appended fields match `Extract AI Summary`'s output |
| F12 | With the appended runs cut off, the repaired version finds yesterday (15,774.20) | `saved_file_without_the_appended_block_repaired` |
| F13 | The first appended run follows a day of 15,774.20, has a total of 17,902.41 and records 0.0000 | `first_appended_run` |
| F14 | All 8 appended runs record that no saved notes were used | `appended_runs_recording_rag_used_false` = 8 (supporting only; not in the script) |
| F15 | My step 4 check flags stray lines in a summaries file like the saved one | `quality-appended-text` flag `summaries_file_has_non_record_lines` (not run on the saved file itself) |
| F16 | The email is never sent; the script says "would send" | step 5 declined handoffs |

## Not claimed
That the live workflow is wired like the export; that n8n behaves as assumed (a code node passes on only what it
returns); why each appended run was made; anything about the author; anything about investing.
F13 agrees with the first fault but does not prove it.
