# Why Generators Recycle

Spot template reuse in AI-generated figures by comparing outputs with each other, not only judging each one by eye.

| | |
|---|---|
| **Runtime** | 2:44 (164.21 s) |
| **Format** | 30 fps · 16:9 · 3840×2160 |
| **Voice** | Kokoro `af_bella` — the series voice |
| **Beats** | 13 (B00–B12) · `ai-explainer` spine intact |
| **Brand** | `claude` · `@HumanitariansAI` |
| **Presenter** | Rithwik B. |
| **Series** | AI Fluency × Brutalist (film 7) |
| **Audience** | Humanitarians AI fellows who use Claude daily but have never built with the Brutalist toolkit |
| **Built** | 2026-12-04 — scripted, narrated, rendered and checked the same day |
| **GATE V** | 26 frames sampled · 0 BLOCKER · 0 MAJOR (1 → 0 BLOCKER) |
| **Status** | Built · QC'd · fact-check drafted, **not signed** · review cut · **not published** |
| **Renders** | local review cut `ai-fluency/youtube/hai-why-generators-recycle/hai-why-generators-recycle-slate.mp4`; goes to the shared Drive with the final master |

## Through-line

An image for every prompt is not proof the prompt was followed. Compare the outputs with each other, and look hard at whatever repeats.

## Evidence

Every count on screen comes from the full-library duplicate audit, in
[`2026-12-04-bio-art-duplicate-audit/`](../2026-12-04-bio-art-duplicate-audit/) — the detector
script, its outputs and the contact sheets each cluster was checked against.

## Beats

| Beat | Act | Scene | Opens with | Measured |
|---|---|---|---|---:|
| B00 | cold open | ClaudeComposerAsk | Namaste, I'm Bella, for Humanitarians A I | 15.06 s |
| B01 | overview | BrutalistHesitantWriter | Here's the whole idea | 13.99 s |
| B02 | body | ShowTellCard | Generators recycle | 11.09 s |
| B03 | body | ShowTellCard | And it isn't one bad category | 12.50 s |
| B04 | body | ShowTellCard | Here's the biggest group | 14.25 s |
| B05 | body | ShowTellCard | Checked one at a time, each figure passes | 13.42 s |
| B06 | body | ShowTellCard | Catching it is a short loop | 10.26 s |
| B07 | worked example | ClaudeComposerAsk | Here's how it was measured | 13.40 s |
| B08 | worked example | ClaudeCodeBeat | The core of the detector is a few lines | 12.35 s |
| B09 | when not to | ShowTellCard | Where this bites | 15.21 s |
| B10 | verdict | ShowTellCard | So, the verdict | 9.32 s |
| B11 | your turn | ClaudeComposerAsk | Your turn | 19.95 s |
| B12 | outro | ShowTellCard | Why Generators Recycle | 3.41 s |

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
