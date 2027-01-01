# Agents and Jobs – Final Week: Site Review and Handover

Leave the work so the next person can pick it up.

| | |
|---|---|
| **Runtime** | 2:08.35 (128.35 s) |
| **Format** | 24 fps · 16:9 (1920×1080) and 9:16 (1080×1920) |
| **Voice** | Kokoro `am_michael` — AI narration of my script, disclosed in the first beat |
| **Beats** | 9 · `ai-explainer` spine |
| **Brand** | `claude-hai` · `@HumanitariansAI` |
| **Presenter** | Mohan T. |
| **Project** | Agents & Jobs — website review and testing (continued), and handover |
| **Project manager** | Durga Sai Tanmay Sangam |
| **Period** | 13–15 Dec 2026 · 6 hours · last working day 15 Dec 2026 |
| **Report** | [REPORT.md](REPORT.md) — results, findings G1–G8, handover |
| **Slides** | [slides.html](slides.html) |
| **Status** | Built · frame QC and type gate passed · fact-checked · **not published** |
| **Video** | [16:9 (1920×1080)](https://drive.google.com/file/d/1i90D_X3fxCZMCAOeTgROFDaQNGNUbzmk/view) · [9:16 (1080×1920)](https://drive.google.com/file/d/1fFBExSdTDlcE2gh3_QoC3CJY0qO_jbBW/view) — `FinalSiteReviewHandover_MohanT.mp4`, anyone with the link can view |

## Evidence of the work

- Test script: [`tests/crawl.py`](tests/crawl.py) — re-run with `python tests/crawl.py out.json`
- Every link checked, with status and the page it was found on: [`tests/link-check.csv`](tests/link-check.csv)
- Per-page results (status, time, title, headings): [`tests/crawl_results.json`](tests/crawl_results.json)
- Sites tested: <https://www.humanitarians.ai/> (main pages, Dayhoff, Mycroft, Popper), <https://madison.humanitarians.ai/>

## Beats

| Beat | Act | Opens with | Measured |
|---|---|---|---:|
| B00 | INTRO | Hi, I am Mohan and this video is about testing the rest of the site in my last two days, a | 11.43 s |
| B01 | BLUF | In my last two days, I tested the rest of the Humanitarians A I site, and handed over my w | 10.30 s |
| B02 | BODY | I ran the same tests on the rest of the site: the main pages, Dayhoff, Mycroft, Popper and | 16.77 s |
| B03 | BODY | Eleven links are broken | 14.70 s |
| B04 | BODY | December fifteenth is my last day | 14.72 s |
| B05 | LIMITS | The crawl stopped at two hundred pages, so not every video and blog page was checked | 14.93 s |
| BVDT | VERDICT | To recap | 15.55 s |
| BHTF | YOUR_TURN | Your turn | 22.78 s |
| BOUT | OUTRO | Agents and Jobs, the final week | 7.17 s |

## Fact-check

8 claims verified against the saved test results or a browser test on 15 Dec 2026.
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
