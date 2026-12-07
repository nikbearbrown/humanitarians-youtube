# Project Ledger – Week 4: Sign-in, History and Testing

The simplest sign-in that works beat the fancier one.

| | |
|---|---|
| **Runtime** | 2:09.24 (129.24 s) |
| **Format** | 24 fps · 16:9 (1920×1080) and 9:16 (1080×1920) |
| **Voice** | Kokoro `am_michael` — AI narration of my script, disclosed in the first beat |
| **Beats** | 9 · `ai-explainer` spine |
| **Brand** | `claude-hai` · `@HumanitariansAI` |
| **Presenter** | Mohan T. |
| **Project** | Project Ledger (humanitarians.ai) |
| **Project manager** | Nina Harris |
| **Slides** | [slides.pdf](slides.pdf) — weekly summary slides prepared on 6 Dec 2026 from this report |
| **Status** | Built · frame QC and type gate passed · fact-checked · **not published** |
| **Video** | [16:9 (1920×1080)](https://drive.google.com/file/d/1DakNO8R2xfte0T2mrrrCOudYdJ4xcZzr/view) · [9:16 (1080×1920)](https://drive.google.com/file/d/1R5XqZDfapJjaU1M6LCJQeiU-gPiyBC3L/view) — `ProjectLedgerWeek4_MohanT.mp4`, anyone with the link can view |

## Evidence of the work

- `hai-ledger-demo/lib/reset.ts` (60-minute one-time link)
- `docs/Project-Ledger-PM-Guide.pptx`

## Beats

| Beat | Act | Opens with | Measured |
|---|---|---|---:|
| B00 | INTRO | Hi, I am Mohan and this video is about week four of the Project Ledger: password reset, th | 12.71 s |
| B01 | BLUF | In week four, I first built Google sign-in, then replaced it with an email password reset, | 13.10 s |
| B02 | BODY | If someone forgets their password, they click Forgot password, enter their email and recei | 11.80 s |
| B03 | BODY | The History screen filters by year, month, week, project and project manager | 17.47 s |
| B04 | BODY | Finally, I tested every feature end to end on sample data instead of real records: saving  | 15.51 s |
| B05 | LIMITS | One thing I built and then removed: Google sign-in | 10.52 s |
| BVDT | VERDICT | To recap week four | 17.71 s |
| BHTF | YOUR_TURN | Your turn | 24.02 s |
| BOUT | OUTRO | Project Ledger, week four | 6.40 s |

## Fact-check

4 claims verified against code or GitHub; 2 from my own notes with no public record to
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
