# Prompt vs Image

Grade an AI output against its own prompt, and use a measurement to check your grading when there are many outputs.

| | |
|---|---|
| **Runtime** | 2:36 (156.24 s) |
| **Format** | 30 fps · 16:9 · 3840×2160 |
| **Voice** | Kokoro `af_bella` — the series voice |
| **Beats** | 13 (B00–B12) · `ai-explainer` spine intact |
| **Brand** | `claude` · `@HumanitariansAI` |
| **Presenter** | Rithwik B. |
| **Series** | AI Fluency × Brutalist (film 8) |
| **Audience** | Humanitarians AI fellows who use Claude daily but have never built with the Brutalist toolkit |
| **Built** | 2026-12-04 — scripted, narrated, rendered and checked the same day |
| **GATE V** | 26 frames sampled · 0 BLOCKER · 0 MAJOR |
| **Status** | Built · QC'd · fact-check drafted, **not signed** · review cut · **not published** |
| **Renders** | local review cut `ai-fluency/youtube/hai-prompt-vs-image/hai-prompt-vs-image-slate.mp4`; goes to the shared Drive with the final master |

## Through-line

Grade every A I output against its own prompt. And when you grade many, let a measurement check you, then look at every place you disagree.

## Evidence

Every count on screen comes from the full-library duplicate audit, in
[`2026-12-04-bio-art-duplicate-audit/`](../2026-12-04-bio-art-duplicate-audit/) — the detector
script, its outputs and the contact sheets each cluster was checked against.

## Beats

| Beat | Act | Scene | Opens with | Measured |
|---|---|---|---|---:|
| B00 | cold open | ClaudeComposerAsk | Salut, I'm Bella, for Humanitarians A I | 14.34 s |
| B01 | overview | BrutalistHesitantWriter | Here's the whole idea | 12.29 s |
| B02 | body | ShowTellCard | Every generated figure comes with its own answer key | 11.24 s |
| B03 | body | ShowTellCard | Take one | 12.25 s |
| B04 | body | ShowTellCard | Here's how all forty nine graded out | 12.89 s |
| B05 | body | ShowTellCard | But grading forty nine by hand has its own failure | 15.49 s |
| B06 | body | ShowTellCard | So the method has two halves | 10.56 s |
| B07 | worked example | ClaudeComposerAsk | Here's the real check | 11.78 s |
| B08 | worked example | ClaudeCodeBeat | Each figure got one row | 11.78 s |
| B09 | when not to | ShowTellCard | Where this bites | 12.57 s |
| B10 | verdict | ShowTellCard | So, the verdict | 9.37 s |
| B11 | your turn | ClaudeComposerAsk | Your turn | 18.65 s |
| B12 | outro | ShowTellCard | Prompt vs Image | 3.03 s |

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
