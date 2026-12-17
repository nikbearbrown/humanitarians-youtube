# Frictional Log — YOLO: How AI Spots Every Object in Real Time

> Append dated entries as you go; never rewrite an earlier one.

## 2026-11-19 — Build a 60-second explainer on YOLO, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I gave eight points, from the hook to Redmon's 2020 statement, and expected the hard part to be explaining the grid. I wanted every number on screen (IoU, boxes kept and dropped, ms per frame) to come from a run.

- **Where it resisted, and what I did next:**
  The hard part was actually the type check at the master stage: the grey road and the thin box outlines were read as tiny text, and the 2,000 region outlines formed low-contrast blobs. The colours were changed in the scene, not in the checker. Whisper also heard "Before 2015" as "For 2015", so the line became "Until 2015".

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the toy run and the scenes, checked the claims against the YOLO and R-CNN papers and the reports of Redmon's statement, and fixed the layout and type-check issues. I accepted labelling the street as a drawing and the boxes as a toy run, and keeping the uses of YOLO general.

- **What I understand now, and what I still do not:**
  I understand why one pass over a grid is so much faster than checking thousands of regions, and why crowded small objects are its weak spot. I'm still thinking about how much the speed changed who can afford to run surveillance.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)
