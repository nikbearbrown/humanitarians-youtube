# Near-Identical Isn't Identical

Choose the right test for "is this a copy?" (exact hash, near-duplicate distance, or a person looking) and say which test backs a claim of "identical".

| | |
|---|---|
| **Runtime** | 2:48 (168.78 s) |
| **Format** | 30 fps · 16:9 · 3840×2160 |
| **Voice** | Kokoro `af_bella` — the series voice |
| **Beats** | 13 (B00–B12) · `ai-explainer` spine intact |
| **Brand** | `claude` · `@HumanitariansAI` |
| **Presenter** | Rithwik B. |
| **Series** | AI Fluency × Brutalist (film 9) |
| **Audience** | Humanitarians AI fellows who use Claude daily but have never built with the Brutalist toolkit |
| **Built** | 2026-12-14 — scripted, narrated, rendered and checked the same day |
| **GATE V** | 26 frames · 0 BLOCKER · 0 MAJOR (after one frame-review fix) |
| **Status** | Built · QC'd · fact-check drafted, **not signed** · review cut · **not published** |
| **Renders** | local review cut `ai-fluency/youtube/hai-near-identical/hai-near-identical-slate.mp4`; goes to the shared Drive with the final master |

## Through-line

Near identical isn't identical. Before you write either word, run the test, and say which one you ran.

## Evidence

Every count on screen comes from the full-library duplicate audit, in
[`2026-12-04-bio-art-duplicate-audit/`](../2026-12-04-bio-art-duplicate-audit/) — the detector
script, its outputs and the contact sheets each cluster was checked against.

## Beats

| Beat | Act | Scene | Opens with | Measured |
|---|---|---|---|---:|
| B00 | cold open | ClaudeComposerAsk | Hallo, I'm Bella, for Humanitarians A I | 15.15 s |
| B01 | overview | BrutalistHesitantWriter | Here's the whole idea | 15.00 s |
| B02 | body | ShowTellCard | Our own reel made this mistake | 10.67 s |
| B03 | body | ShowTellCard | Test one is a hash | 11.43 s |
| B04 | body | ShowTellCard | Test two is a distance | 15.36 s |
| B05 | body | ShowTellCard | But a distance needs a line | 13.74 s |
| B06 | body | ShowTellCard | Test three is a person looking | 15.36 s |
| B07 | worked example | ClaudeComposerAsk | Here's the real check | 14.70 s |
| B08 | worked example | ClaudeCodeBeat | Both tests fit on one card | 13.53 s |
| B09 | when not to | ShowTellCard | Where this bites | 15.15 s |
| B10 | verdict | ShowTellCard | So, the verdict | 7.38 s |
| B11 | your turn | ClaudeComposerAsk | Your turn | 17.56 s |
| B12 | outro | ShowTellCard | Near-Identical Isn't Identical | 3.75 s |

## Fact-check

Drafted, not signed — see [`FACTCHECK-DRAFT.md`](FACTCHECK-DRAFT.md). The final master
compiles only after a person checks every row and renames it `FACTCHECK.md` (GATE F).

## What is in this folder

```
beat_sheet.json      every beat: narration, show events, scene, measured duration
timings.json         the measured clock, per beat
FACTCHECK-DRAFT.md   every claim, its source, its verdict — awaiting sign-off
SOURCES.md           provenance and toolchain
SHOTLIST.md          scene per beat
PROMPTS.md           the viewer handoff prompt read aloud in the film
QC-REPORT.md         gate result + the defects found by frame review
qc-contact-sheet.png GATE V contact sheet
BUILD-PROMPT.md      paste-ready rebuild
FRICTIONAL.md        the process log for this piece of work
description.txt      YouTube description + chapters
.gitignore           renders out, build inputs in
```

**Not here** — the renders: review cut, narration `mp3/`, beat `clips/`, `media/`.

## Open before publication

1. Sign [`FACTCHECK-DRAFT.md`](FACTCHECK-DRAFT.md), then `./art final` for the clean master.
2. Watch and listen to the whole cut once, end to end — frame QC so far was on stills.
3. PM pre-approval, then upload to `@HumanitariansAI`.
