# CHECKS-REPORT — ai-human-voices-nonprofit

_Built 2026-12-25. "AI and Human Voices: A Balanced Path for Nonprofit Storytelling"._

## Chassis

User asked for a "Deep Explainer", exactly 4:00, in 16:9 and 9:16 with the same script and timing, 4K. The
toolkit's deep-explainer skill targets 5-10 minutes and relies on archival stills, so this is built on the
ai-explainer chassis instead (disclosed substitution), with **all 15 beats as generated Manim scenes**. No
Remotion beats: the Claude-style composer shows product names on screen, which the brief forbids. Voice:
Kokoro af_bella at speed 0.85; handle @HumanitariansAI.

## Length (measured)

| File | Resolution | Duration |
|---|---|---|
| `ai-human-voices-nonprofit.mp4` (16:9) | 3840 x 2160, 24 fps | **240.000 s (4:00.000)**, video and audio streams both 240.000 |
| `short/ai-human-voices-nonprofit-short.mp4` (9:16) | 2160 x 3840, 24 fps | **240.000 s (4:00.000)**, video and audio streams both 240.000 |

Measured with ffprobe on the final files. The narration alone ran about 170 s, so each of the brief's six
sections is padded with short silent pauses between beats to land on its window: the sections start at 0:00,
0:25, 1:05, 1:55, 2:40, 3:30 and the sources note (B14) runs 3:52-4:00 (the final 8 seconds).

## Pre-render gate

`RENDER-GATE.md` (reel and `short/`) was written by a check script before any render and read **PASS** (28
checks): audio total 240.000 s in both formats, section starts on the brief's windows, sources note verbatim in
B14 of both scene files, no brand names or logos on screen outside the sources note, no promise wording
(the only on-screen "guarantee" is "not a guaranteed solution"), narration opens "Hi, I'm Agrima.", hedged
wording present, own-opinion and company-reported flags present, FACTCHECK/SHOTLIST/PROMPTS present, 9:16
frame 4.5 x 8 with content width 3.7.

## Gates after the build

- **Gate A / W** — clean in both formats. The first 16:9 run stopped at Gate W: two left-aligned labels in
  the "possibilities" scene were treated as off-frame; centered.
- **Gate B (pixel layout)** — 16:9 and 9:16: 0 errors, 0 warnings at the end. The first 16:9 run flagged a
  label in the "co-create" scene outside the safe area; moved.
- **Gate V (frame QC)** — 16:9: first run BLOCKER 4 (edge-bleed on the left in B01 and B02); after fixing,
  one right-edge bleed in B01 remained, fixed, then BLOCKER 0. Final: **16:9 BLOCKER 0, MAJOR 2; 9:16
  BLOCKER 0, MAJOR 8.** The MAJORs are all "underfill" notes (sparse frames such as the public-comfort,
  possibilities and sources-note scenes). The tool prints "FAILED" for these; accepted because there are no
  blocking defects.
- **Edge check on the 9:16** — I sampled 40 frames of the final file: the closest any content gets to the left
  or right edge is about 136 px of 2160 (6.3%), and to the top or bottom about 258 px of 3840. Nothing is
  clipped. I also looked at frames of the final video.

## Disclosed deviations

1. **The 9:16 is the full 4:00**, so it is over YouTube's 3:00 Shorts cap: upload it as a regular vertical
   video, not a Short. No end card (the sources note is the last 8 seconds). Nothing was dropped.
2. **"Captions"** are on-screen labels and chips, not burned-in subtitles. Say so if you want subtitles added.
3. **Brand names** appear only in the narration and in the verbatim sources note. The holiday ad is "a
   well-known AI holiday ad" and is drawn as abstract shapes.
4. **Cut from the article for time:** the long mission description of the fellowship, the claim that very large
   audiences already watch AI-translated videos, and the article's "Chinese app trend" detail (the video says
   "app trend").
5. **Schematic bars** in the public-comfort scene are not data and are labeled "schematic, not to scale"; the
   article gives no figures. The 90% cost claim is shown with "compared against what?" because the agency
   does not say.
6. **Figures not re-checked.** Everything is the article's as pasted; no source was opened.
7. **Logos / real people** — none. Figures are faceless silhouettes.
