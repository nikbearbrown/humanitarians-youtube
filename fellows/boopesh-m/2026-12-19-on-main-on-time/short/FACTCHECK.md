# FACTCHECK — On Main, On Time (Short, 9:16)

- **Week covered:** 13–19 Dec 2026
- **Built:** 18–19 Dec 2026; corrected render 28 Dec 2026

Status: checked 2026-12-19 (UTC; evening of Fri 18 Dec, New York) by Claude (Claude Code) for Boopesh M.

Same evidence as the 16:9 film: `../code/results.json` from `../code/week_stats.py` (run twice, identical), GitHub's
saved PR records, and Boopesh's own account (labelled). Full sources and method: `../FACTCHECK.md`.

## Claims

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00, B10 | PR #605 merged into main Thu 17 Dec, 3:47 pm New York | PASS | `../code/pr605.json` merged_at 2026-12-17T20:47:10Z; merge commit on main | — |
| 2 | B10 | The week 9 report sat in an open pull request for almost five days (4.8 days) | PASS | pr605.json created 2026-12-13T01:51:47Z → merged: 4.79 days | — |
| 3 | B10 | The weekly check reads main | PASS | `../../2026-12-12-weekly-report/FRICTIONAL.md` on main ("not on main, where the weekly check reads") | — |
| 4 | B10 | Marked backfill | PASS | report title on main "# Weekly report — 6–12 Dec 2026 (backfill)" | — |
| 5 | B00, B20 | This week's report reached main Fri 18 Dec, 9:22 pm (#650), inside the week | PASS | `../code/pr650.json` merged_at 2026-12-19T02:22:36Z = 21:22 EST; merge commit = main @ ef1e7c91 | — |
| 6 | B20 | 47 pull requests merged into main so far this week | PASS | `../code/github_prs.json`, results.json `merged_prs`, as of Fri 18 Dec 21:23 New York | — |
| 7 | B30 | Video and code reviews; my week ten slides are ready, but I have not presented them yet (card: "Slides ready / not presented yet"); no meeting with my new PM | EXEMPT | my own account (labelled on screen); listed in the 13–19 Dec weekly report as stated by me ("Presentation: not yet … The slides below are ready"); still not presented as of 28 Dec (correction relayed by the coordinator) | Corrected 28 Dec: the first render said "I presented my work" (false) |
| 8 | B00, B90 | AI voice, Kokoro am_onyx | PASS | beat sheet; approval recorded by the coordinator from Boopesh's chat answer on 18 Dec | — |
