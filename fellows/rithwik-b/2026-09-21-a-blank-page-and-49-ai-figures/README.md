# A Blank Page and 49 AI Figures

A session replay. One git clone, a viewer that opened to a blank white page, and — once
it rendered — an audit of every molecule and drug figure in the Medhavy bio-art library.
The crash was one property read. The bigger finding: the 49 figures hold only 16 distinct
drawings, and 44 of them repeat a drawing used elsewhere.

| | |
|---|---|
| **Runtime** | 3:37 (217.05 s) — re-cut 2026-12-04; was 3:05 |
| **Format** | 30 fps · 16:9 |
| **Voice** | Kokoro `af_bella` — re-voiced 2026-12-04 (was `am_onyx`) |
| **Beats** | 10 (B00–B09) · CLI-explainer spine, direct compile |
| **Register** | Teardown |
| **Presenter** | Rithwik B. |
| **Repository** | [Medhavy/bio-art](https://github.com/Medhavy/bio-art) |
| **Built** | 2026-09-21 · project work Weeks 3–8 (see [HOURS.md](../HOURS.md)) · re-cut 2026-12-04 |
| **GATE V** | 20 frames sampled · 0 BLOCKER · 0 MAJOR (re-cut; 8 MAJOR underfill → 0) |
| **Status** | Re-cut · QC'd · re-cut fact-check rows drafted, **not signed** · review cut · **not published** |
| **Renders** | local review cut `bio-art/video/bio-art-session/bio-art-session-slate.mp4`; goes to the shared Drive with the final master |

## Through-line

The loader assumed every catalog entry looked like the first one; the figure generator
answered 49 different prompts with 16 drawings.

## Beats

| Beat | Act | Opens with | Measured |
|---|---|---|---:|
| B00 | INTRO | Hola, this is Bella, for Humanitarians A I | 7.81 s |
| B01 | PROBLEM — why care | GitHub killed password auth years ago, so the clone bounced off a… | 34.38 s |
| B02 | ASK | Into Claude | 13.14 s |
| B03 | CODE | The crash was one property read | 21.74 s |
| B04 | OUTPUT — run | Here's the blast radius | 20.14 s |
| B05 | CHANGE — check & revise | The fix | 19.97 s |
| B06 | OUTPUT — revised | The viewer came back | 33.38 s |
| B07 | SUMMARY | Zero of the two-hundred-forty-five figures in this repo attempt… | 38.31 s |
| B08 | NEXT STEPS | Your move | 17.32 s |
| B09 | OUTRO | From a failed clone to a blank page to forty-nine figures drawn… | 10.86 s |

## Fact-check

See [`FACTCHECK.md`](FACTCHECK.md). The 2026-11-02 check found five PASS and two PARTIAL
(B06 "pixel-identical", B01 "four bugs"). The 2026-12-04 re-cut rewrites both claims from
the [duplicate audit](../2026-12-04-bio-art-duplicate-audit/). Its rows are appended to
`FACTCHECK.md`, drafted and **not signed**.

## What is in this folder

```
beat_sheet.json                every beat: narration, shot, measured duration
timings.json                   the measured clock, per beat
README.md                      this file
FACTCHECK.md                   every claim, its source, its verdict
SOURCES.md                     provenance and toolchain
audit-molecule-drug-figures.md the 49-figure audit the reel reports
viewer-fix.diff                the catalog.js + vite.config.js fix shown in B03–B05
qc-B04-fixed.png               frame check of the fixed B04 (September cut)
qc-contact-sheet.png           GATE V contact sheet of the re-cut
FRICTIONAL.md                  the process log for this piece of work
description.txt                YouTube description + validated chapters
.gitignore                     renders out, build inputs in
```

## Open before publication

1. Check and sign the re-cut rows in [`FACTCHECK.md`](FACTCHECK.md), then `./art final`.
2. Watch and listen to the whole re-cut once, end to end. Frame QC so far was on stills.
3. Commit `viewer-fix.diff` to Medhavy/bio-art. The fix is still uncommitted in the clone.
