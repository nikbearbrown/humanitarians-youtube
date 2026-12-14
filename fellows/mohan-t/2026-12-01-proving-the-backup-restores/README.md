# Timesheet Redesign – Staging, Part 2: Proving the Backup Restores

A backup only counts once it has been restored and checked.

| | |
|---|---|
| **Runtime** | 2:13.17 (133.17 s) |
| **Format** | 24 fps · 16:9 (1920×1080) and 9:16 (1080×1920) |
| **Voice** | Kokoro `am_michael` — AI narration of my script, disclosed in the first beat |
| **Beats** | 9 · `ai-explainer` spine |
| **Brand** | `claude-hai` · `@HumanitariansAI` |
| **Presenter** | Mohan T. |
| **Project** | Project Ledger — timesheet redesign |
| **Project manager** | Durga Sai Tanmay Sangam |
| **Slides** | [slides.pdf](slides.pdf) — weekly summary slides prepared on 6 Dec 2026 from this report |
| **Status** | Built · frame QC and type gate passed · fact-checked · **not published** |
| **Video** | [16:9 (1920×1080)](https://drive.google.com/file/d/11ZW9yrR8weHbIB0YN-QYTH-pHEHsMSXg/view) · [9:16 (1080×1920)](https://drive.google.com/file/d/1MGhr1qx264ZW9RhIHuZZCgvmXKX-uJPV/view) — `TimesheetRedesignStaging2Week5_MohanT.mp4`, anyone with the link can view |

## Evidence of the work

- Restore procedure: step 12 of [sql/staging/README.md](https://github.com/nikbearbrown/humanitarians_html/blob/4fa5909e81ed8670678840a8937b2eea57ad15a4/sql/staging/README.md); `sql/staging/04_restore_check.sql`
- Results: from my run of the guide in the Neon console (staging database `humanitarians-ledger-staging`). Not committed as `STAGING-REPORT.md` before PR #16 was paused by Professor Nik on 4 Dec 2026

## Beats

| Beat | Act | Opens with | Measured |
|---|---|---|---:|
| B00 | INTRO | Hi, I am Mohan and this video is about proving that the staging database's backup actually | 12.22 s |
| B01 | BLUF | In the second half of the week, I proved that a backup of the staging database actually re | 10.26 s |
| B02 | BODY | The restore test starts from a known state | 15.38 s |
| B03 | BODY | One snag: the restore point and my notes used different clocks | 13.65 s |
| B04 | BODY | On November twenty-seventh, I sent Professor Nik the hosting variable names and the branch | 18.60 s |
| B05 | LIMITS | Still to do: the preview site itself | 14.70 s |
| BVDT | VERDICT | To recap | 14.91 s |
| BHTF | YOUR_TURN | Your turn | 25.98 s |
| BOUT | OUTRO | Timesheet redesign, staging, part two | 7.47 s |

## Fact-check

2 claims verified against code or GitHub; 4 from my own notes with no public record to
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
