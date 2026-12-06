# Timesheet Redesign – Week 2: My Hours, the Daily Limit and PR #16

Put the rule in the database, so no screen can get around it.

| | |
|---|---|
| **Runtime** | 2:23.55 (143.55 s) |
| **Format** | 24 fps · 16:9 (1920×1080) and 9:16 (1080×1920) |
| **Voice** | Kokoro `am_michael` — AI narration of my script, disclosed in the first beat |
| **Beats** | 9 · `ai-explainer` spine |
| **Brand** | `claude-hai` · `@HumanitariansAI` |
| **Presenter** | Mohan T. |
| **Project** | Project Ledger — timesheet redesign |
| **Project manager** | Nina Harris |
| **Slides** | [slides.pdf](slides.pdf) — weekly summary slides prepared on 6 Dec 2026 from this report |
| **Status** | Built · frame QC and type gate passed · fact-checked · **not published** |
| **Video** | [16:9 (1920×1080)](https://drive.google.com/file/d/1XGb2iWipvH2BDnRQEsNCIKmgUr-9zd7l/view) · [9:16 (1080×1920)](https://drive.google.com/file/d/1OQyFayChkKZE4F0GZU3CCRHR5LdMViYD/view) — `TimesheetRedesignWeek2_MohanT.mp4`, anyone with the link can view |

## Evidence of the work

- [PR #16](https://github.com/nikbearbrown/humanitarians_html/pull/16), opened 13 Nov
- Commits `e27e1f7`, `3021006`, `961c7e2`, `6d38d80`, `4a84552`, `4cdb2b0`
- CI run [43520866134](https://github.com/nikbearbrown/humanitarians_html/actions/runs/43520866134): success

## Beats

| Beat | Act | Opens with | Measured |
|---|---|---|---:|
| B00 | INTRO | Hi, I am Mohan and this video is about week two of the timesheet redesign: my first featur | 12.95 s |
| B01 | BLUF | In week two, I added my first features to the timesheet system, opened pull request sixtee | 8.32 s |
| B02 | BODY | First, a My hours summary: each fellow sees their approved, waiting, returned and draft ho | 19.11 s |
| B03 | BODY | Then I merged the latest website code into my branch | 14.17 s |
| B04 | BODY | After the first review, four improvements | 23.23 s |
| B05 | LIMITS | The result: seventy of seventy timesheet tests and twenty-five of twenty-five developer ac | 14.78 s |
| BVDT | VERDICT | To recap week two | 18.39 s |
| BHTF | YOUR_TURN | Your turn | 25.86 s |
| BOUT | OUTRO | Timesheet redesign, week two | 6.74 s |

## Fact-check

6 claims verified against code or GitHub; 2 from my own notes with no public record to
check. See [`FACTCHECK.md`](FACTCHECK.md).

## What is in this folder

```
README.md                  this file
FRICTIONAL.md              the process log for this work
beat_sheet.json            every beat: narration, shot, measured duration (16:9)
vertical/beat_sheet.json   the 9:16 cut
FACTCHECK.md               each on-screen claim and its evidence
SOURCES.md · SHOTLIST.md · PROMPTS.md · TYPECHECK.md
```

Videos and audio are not committed; the rendered masters are on Drive.
