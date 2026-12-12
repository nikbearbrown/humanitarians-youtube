# Timesheet Redesign – Week 4: Up to Date, and a Staging Kit

Make the safe way the only way the scripts will run.

| | |
|---|---|
| **Runtime** | 2:52.34 (172.34 s) |
| **Format** | 24 fps · 16:9 (1920×1080) and 9:16 (1080×1920) |
| **Voice** | Kokoro `am_michael` — AI narration of my script, disclosed in the first beat |
| **Beats** | 10 · `ai-explainer` spine |
| **Brand** | `claude-hai` · `@HumanitariansAI` |
| **Presenter** | Mohan T. |
| **Project** | Project Ledger — timesheet redesign |
| **Project manager** | Durga Sai Tanmay Sangam |
| **Slides** | [slides.pdf](slides.pdf) — weekly summary slides prepared on 6 Dec 2026 from this report |
| **Status** | Built · frame QC and type gate passed · fact-checked · **not published** |
| **Video** | [16:9 (1920×1080)](https://drive.google.com/file/d/1BqFmB3RvVBVP8hu-z4hquybpZoxNerZb/view) · [9:16 (1080×1920)](https://drive.google.com/file/d/1hg5QYTbVhhzxZTvP5LEHTVCbcbU_AqxS/view) — `TimesheetRedesignWeek4_MohanT.mp4`, anyone with the link can view |

## Evidence of the work

- [PR #16](https://github.com/nikbearbrown/humanitarians_html/pull/16) — now 14 commits, head `4fa5909`
- Commits `3393eaf` (follow main's grants revert) and `4fa5909` (staging kit)
- CI runs [45708011131](https://github.com/nikbearbrown/humanitarians_html/actions/runs/45708011131), [45708011128](https://github.com/nikbearbrown/humanitarians_html/actions/runs/45708011128), [45711558854](https://github.com/nikbearbrown/humanitarians_html/actions/runs/45711558854), [45711559293](https://github.com/nikbearbrown/humanitarians_html/actions/runs/45711559293): all success
- Staging guide: `sql/staging/README.md` at `4fa5909`

## Beats

| Beat | Act | Opens with | Measured |
|---|---|---|---:|
| B00 | INTRO | Hi, I am Mohan and this video is about week four of the timesheet redesign: bringing my pu | 13.55 s |
| B01 | BLUF | In week four, I brought pull request sixteen up to date with the main site, and built a co | 8.68 s |
| B02 | BODY | The main site removed its Grant opportunities feature, and that conflicted with my branch  | 18.07 s |
| B03 | BODY | Along the way, I found that the main site's own developer access check had been failing si | 19.69 s |
| B04 | BODY | I asked for access to the staging database only, through its S Q L editor, never productio | 15.89 s |
| B05 | BODY | Then I built the staging kit: a thirteen step guide, from the base schema and the four mig | 20.25 s |
| B06 | LIMITS | Every staging script refuses to run if it finds a single real account, so it cannot touch  | 22.34 s |
| BVDT | VERDICT | To recap week four | 19.75 s |
| BHTF | YOUR_TURN | Your turn | 27.31 s |
| BOUT | OUTRO | Timesheet redesign, week four | 6.81 s |

## Fact-check

9 claims verified against code or GitHub; 2 from my own notes with no public record to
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
