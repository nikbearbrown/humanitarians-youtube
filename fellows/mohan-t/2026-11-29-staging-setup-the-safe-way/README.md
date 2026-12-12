# Timesheet Redesign – Staging, Part 1: Setting Up the Safe Way

When a secret shows up somewhere it shouldn't, change it — don't just hide it.

| | |
|---|---|
| **Runtime** | 2:03.20 (123.20 s) |
| **Format** | 24 fps · 16:9 (1920×1080) and 9:16 (1080×1920) |
| **Voice** | Kokoro `am_michael` — AI narration of my script, disclosed in the first beat |
| **Beats** | 9 · `ai-explainer` spine |
| **Brand** | `claude-hai` · `@HumanitariansAI` |
| **Presenter** | Mohan T. |
| **Project** | Project Ledger — timesheet redesign |
| **Project manager** | Durga Sai Tanmay Sangam |
| **Slides** | [slides.pdf](slides.pdf) — weekly summary slides prepared on 6 Dec 2026 from this report |
| **Status** | Built · frame QC and type gate passed · fact-checked · **not published** |
| **Video** | [16:9 (1920×1080)](https://drive.google.com/file/d/1xU5Bo7NF08BCPR8lOtPZnj8ruuBvMCAm/view) · [9:16 (1080×1920)](https://drive.google.com/file/d/1CHW1WwfFw3B1CtbZBR3ICJbcqmM2QyFX/view) — `TimesheetRedesignStaging1Week5_MohanT.mp4`, anyone with the link can view |

## Evidence of the work

- Staging guide followed: [sql/staging/README.md](https://github.com/nikbearbrown/humanitarians_html/blob/4fa5909e81ed8670678840a8937b2eea57ad15a4/sql/staging/README.md) (commit `4fa5909`, PR #16)
- Results: from my run of the guide in the Neon console (staging database `humanitarians-ledger-staging`). Not committed as `STAGING-REPORT.md` before PR #16 was paused by Professor Nik on 4 Dec 2026

## Beats

| Beat | Act | Opens with | Measured |
|---|---|---|---:|
| B00 | INTRO | Hi, I am Mohan and this video is about setting up the staging database for the timesheet r | 11.54 s |
| B01 | BLUF | This week, I set up the staging database for the timesheet redesign, step by step, with th | 10.75 s |
| B02 | BODY | First, the base schema and the four migrations, with a safety check before and after | 11.99 s |
| B03 | BODY | Next, the website's own login, staging app, created with S Q L so it gets no admin powers | 14.51 s |
| B04 | BODY | Then the fake data: seven example accounts and two projects | 13.59 s |
| B05 | LIMITS | Two things went wrong | 12.46 s |
| BVDT | VERDICT | To recap | 14.89 s |
| BHTF | YOUR_TURN | Your turn | 25.96 s |
| BOUT | OUTRO | Timesheet redesign, staging, part one | 7.51 s |

## Fact-check

1 claims verified against code or GitHub; 5 from my own notes with no public record to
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
