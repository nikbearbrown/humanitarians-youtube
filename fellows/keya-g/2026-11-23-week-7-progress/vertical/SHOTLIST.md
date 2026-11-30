# SHOTLIST — Week 7 Progress

Typed work order. Eight beats, **no open media slots**. Two are registered Remotion compositions; six are Manim
scenes in `scenes.py`. Narration is `SCRIPT.md` verbatim: B00 is section 1, B01-B06 are sections 2-7, BOUT is
section 8. Same structure, style and settings as the Week 6 progress video.

**Status: both review cuts were approved and both finals are built.**

## Rules for every visual

- Simple drawn graphics only. No photos or recordings of you, no person icons (people are cursors), no app, company or
  tool logos, no screenshots.
- **Fill the frame (Gate V):** each phase is scaled to fill the stage.
- **Portrait (9:16):** native layouts, not a crop (`vertical/scenes.py` is `scenes.py` with `PORTRAIT = True`). The scene
  scan flags text under 30 pt (the 72 px rule has margin above it) and text below 86% of the frame height.
- **Gate T:** thick strokes for drawn marks near text; no thin ticks or outlines; cards holding text use a soft border.
- Palette `humanitarians`: ink `#2F2A26`, crimson `#E4572E`, teal `#1F4E5F`, slate `#29335C`, ground `#F3EBDD`.
  Gold is a fill only, never text.
- BOUT is the only beat marked `sparse_by_design` (same reason as your other progress videos). No other exemptions.
- No dates on screen or in files written for this video.

## Library check

| Need | Result |
|---|---|
| Cold open | **Hit:** `ClaudeComposerAsk`, `ClaudeComposerAsk916` (as in Week 6) |
| Outro | **Hit:** `LogoOutro`, `LogoOutro916` (as in Week 6) |
| Seat map, evidence rows, six-step flow, mid-fade and empty-bottom frames, letter tiles, split correction, phone refresh, source boundary, balance, copies | Custom Manim, the same notes-style cards as Week 6. `./art scenes` was not searched again for these body cards. |

## Beats

| Beat | Act | Lane | Asset | What the viewer sees | Length (s) |
|---|---|---|---|---|---|
| B00 | INTRO | remotion | `ClaudeComposerAsk` | Claude composer: "Hi, Keya", the ask types in, three result lines | 11.41 |
| B01 | THIS WEEK'S VIDEO | manim | `B01_ThisWeeksVideo` | The explainer's title; drawn boxes and lines "reading about system design", "especially interesting"; a seat map with two cursors on one seat | 15.45 |
| B02 | MY RENEWAL | manim | `B02_MyRenewal` | A page "my renewal report"; "weeks one to six" with six rows of video, log and commit marks; "every video", "every log", "each week's commit"; a cursor on a row "one click away" | 10.11 |
| B03 | FILM AS CODE | manim | `B03_FilmAsCode` | Angle brackets to a film frame; six steps light in order; a frame mid-fade and a tall frame with an empty bottom | 16.66 |
| B04 | WHAT I CAUGHT | manim | `B04_WhatICaught` | Eye and sound wave; letter tiles "spelled out"; one correction splits into two swaps; a phone refreshes and the count stays N | 16.64 |
| B05 | STAYING WITH THE SOURCES | manim | `B05_Sources` | Lines reach past the sources and are pulled back (seven bars, not a count); a drawn paper "at the time it was written"; a video frame "the past tense" | 13.06 |
| B06 | THE TAKEAWAY | manim | `B06_Takeaway` | Seat map with a star; a balance; "what to keep exact" and "what can wait"; three copies catch up one at a time | 15.27 |
| BOUT | OUTRO | remotion | `LogoOutro` | Humanitarians AI mark and `@HumanitariansAI` handle | 4.27 |

Lengths are the measured narration (total 102.87 s).

## Portrait notes

- 9:16 stacks pairs vertically (the six steps become one column, the two swaps and the two takeaway cards stack).
- B03 shows the mid-fade frame and the empty-bottom frame one after the other in portrait, side by side in landscape.
- 9:16 outro keeps the `@HumanitariansAI` line, which the toolkit places below 86% of the frame height (as in your Week 3 video).

## What has been checked

- Both cuts: `./art run` with every gate on, and the full Gate T with pixel checks. All passed on the final builds.
- Gate T first failed on portrait `B05` (the research-paper card's drawn lines measured as 61 px text). Those lines and
  the bars in the first part of `B05` were thickened in the portrait layout. No exemption was added.
- The only exemption in either beat sheet is `sparse_by_design` on `BOUT`. Gate T also has a built-in rule that skips its
  size check on the opening composer pattern.
- Frames viewed by eye in both cuts, including the opening and outro. Phase ends of the body scenes were viewed from
  low-resolution previews of the same scene code.
- Opening and outro templates in portrait: the handle sits below 86% of the height, and the opening's small composer text
  and the outro handle look smaller than 72 px (judged by eye). These come from the shared templates in `runtime/`, which
  were not edited. The outro ends on a short fade to black.

## Cue times

Scene cues come from word timings measured on the generated audio (faster-whisper). If any beat's audio is regenerated,
re-measure and update the `go()` times in `scenes.py`, then re-copy to `vertical/scenes.py`.

## Listen for

- `B01`: "Like Count". `B04`: "T-A-O" and "C-A-P".
- "Keya", "Brutalist", "mid-fade" (`B03`), "Facebook's" (`B05`).
