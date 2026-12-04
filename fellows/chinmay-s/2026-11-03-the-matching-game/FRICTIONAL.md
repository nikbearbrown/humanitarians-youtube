# Frictional log — The Matching Game

## 2026-11-03 — 4:09, 16 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidCLIP.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

**What I was working on.** A kid-friendly explainer of a from-scratch CLIP notebook —
24 cells, NumPy only, 12,000 image/caption pairs and no labels anywhere.

**What I tried, and what I expected.** I expected the reel to be about the headline: 1%
matching accuracy climbing to 54%, and the ability to ask the model anything by writing
it as a sentence. That is the demo everyone shows.

**Where it resisted, and what I did next.**
* The notebook reports zero-shot accuracy **separately** for combinations it trained on
  and combinations held out, and the split is brutal: colour holds at 93.0%, shape falls
  to 50.0% — a coin flip. That gap is more interesting than the headline, so I rebuilt
  the reel around it. The demo became the setup; the failure became the payoff.
* I had the words-per-second rate wrong. I projected the dense scenes at 2.60 wps, but
  Bella actually reads this script at about 2.90, so three cartoon scenes that passed
  the projected-duration check came in under 12 seconds of real audio — too fast for a
  child to read a chart. Lengthened B06, B08 and B10 with substantive narration rather
  than padding, and raised the build's dense-scene floor from 12.0 to 13.0 seconds so
  the projection carries margin instead of sitting on the line.
* I over-rounded one figure. The colour accuracy bar and its narration both said "100%"
  when the notebook's number is 99.5%. Tiny, and exactly the kind of thing that makes a
  careful viewer stop trusting everything else on screen. Changed the format string to
  one decimal place in both the bar label and the narration, regenerated that beat's
  audio and re-rendered the two beats it moved.

**What Claude contributed, and what I did with it.** Mine: the decision to lead with the
held-out split rather than the demo; the instruction to raise the duration floor after
the wps miss. Claude's: five cartoon scenes, the notebook parsing, the three assertions
that pin the argument (`COLOR_H > 85`, `SHAPE_H < 60`, `COLOR_H - SHAPE_H > 30`).

**What I understand now, and what I still do not.**
* Understood: a projected duration check is only as good as its rate constant. Measuring
  against the real audio afterwards is not optional, and the floor should sit above the
  comfort threshold, not on it.
* Understood: "round it for the kids" is a bad instinct when the rounding crosses a
  meaningful boundary. 99.5% and 100% mean different things, and a child can read a
  decimal point.
* Not resolved: the scene uses muted stand-ins for the notebook's red/green/blue/purple,
  because the house palette has one accent colour and four saturated hues would fight it.
  The hues are documented as a deliberate exception in the scene file. A viewer matching
  the video against the notebook's own plots will see different colours.
