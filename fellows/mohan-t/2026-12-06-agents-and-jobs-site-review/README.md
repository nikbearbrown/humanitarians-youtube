# Agents and Jobs – Website Review and Testing

A page that loads is not the same as a page that works.

| | |
|---|---|
| **Runtime** | 2:20.91 (140.91 s) |
| **Format** | 24 fps · 16:9 (1920×1080) and 9:16 (1080×1920) |
| **Voice** | Kokoro `am_michael` — AI narration of my script, disclosed in the first beat |
| **Beats** | 9 · `ai-explainer` spine |
| **Brand** | `claude-hai` · `@HumanitariansAI` |
| **Presenter** | Mohan T. |
| **Project** | Agents & Jobs — website review and testing |
| **Project manager** | Durga Sai Tanmay Sangam |
| **Week** | 6–12 Dec 2026 · 20 hours |
| **Report** | [REPORT.md](REPORT.md) — results, findings F1–F6, roadmap status |
| **Slides** | [slides.html](slides.html) |
| **Status** | Built · frame QC and type gate passed · fact-checked · **not published** |
| **Video** | [16:9 (1920×1080)](https://drive.google.com/file/d/1o60e2sPDQfe850A8TPRcNu5YzgG9ovpb/view) · [9:16 (1080×1920)](https://drive.google.com/file/d/1DHM5YsRDMcPi2WfwzbpDaEC6zodhn-c6/view) — `AgentsJobsSiteReview_MohanT.mp4`, anyone with the link can view |

## Evidence of the work

- Test script: [`tests/crawl.py`](tests/crawl.py) — re-run with `python tests/crawl.py out.json`
- Every link checked, with status and the page it was found on: [`tests/link-check.csv`](tests/link-check.csv)
- Per-page results (status, time, title, headings): [`tests/crawl_results.json`](tests/crawl_results.json)
- Sites tested: <https://www.humanitarians.ai/agents>, <https://jobs.humanitarians.ai>

## Beats

| Beat | Act | Opens with | Measured |
|---|---|---|---:|
| B00 | INTRO | Hi, I am Mohan and this video is about reviewing and testing the Agents page and the Jobs  | 11.46 s |
| B01 | BLUF | This week, my P M asked me to review the website | 11.43 s |
| B02 | BODY | First, the Agents page | 15.59 s |
| B03 | BODY | Then the Jobs site | 16.68 s |
| B04 | BODY | I found three real problems | 18.45 s |
| B05 | LIMITS | Two questions I can't answer alone | 18.79 s |
| BVDT | VERDICT | To recap | 17.00 s |
| BHTF | YOUR_TURN | Your turn | 24.41 s |
| BOUT | OUTRO | Agents and Jobs, website review | 7.10 s |

## Fact-check

10 claims verified against the saved test results or a browser test on 11 Dec 2026.
See [`FACTCHECK.md`](FACTCHECK.md).

## What is in this folder

```
README.md                  this file
REPORT.md                  the weekly report: tests, findings, status, next steps
FRICTIONAL.md              the process log for this work
slides.html                weekly slides (open in a browser; arrow keys to move)
tests/                     crawl.py, link-check.csv, crawl_results.json
beat_sheet.json            every beat: narration, shot, measured duration (16:9)
vertical/beat_sheet.json   the 9:16 cut
FACTCHECK.md               each on-screen claim and its evidence
SOURCES.md · SHOTLIST.md · PROMPTS.md · TYPECHECK.md
```

Videos and audio are not committed; the rendered masters are on Drive.
