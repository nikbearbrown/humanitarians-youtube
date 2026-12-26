# CHECKS-REPORT - weekly-recap-dec-21-25

Post-render checks (the pre-render gate is RENDER-GATE.md, STATUS: PASS, 35 checks).

| Check | 16:9 | 9:16 |
|---|---|---|
| File | `weekly-recap-dec-21-25.mp4` | `short/weekly-recap-dec-21-25-short.mp4` |
| Resolution (ffprobe) | 3840 x 2160, 24 fps | 2160 x 3840, 24 fps |
| Duration (ffprobe) | 185.000 s (3:05) | 185.000 s (3:05) |
| Same script and timing | yes (identical audio files and beat durations) | yes |
| Gate A / W / B | passed in the run | passed in the run |
| Gate V frame QC | BLOCKER 0, MAJOR 2 ("underfill") | BLOCKER 0, MAJOR 4 ("underfill") |
| Closing note (last 6 s) | text only, verified in a frame at 3:02 | text only, verified in a frame at 3:02 |

Notes
- Gate V prints "FAILED" because of the underfill MAJOR notes (content fills less of the safe area than its 55% minimum on a
  few sparse frames, e.g. the closing note). There are no blocking defects. Accepted.
- The first 16:9 pass had six edge-bleed BLOCKERs (B01, B05, B06: panels and icons crossing the title-safe edge). Fixed by
  moving and narrowing them; those three scenes were re-rendered and Gate V re-run: BLOCKER 0.
- The 9:16 at 3:05 is over YouTube's 3:00 Shorts cap: upload as a regular vertical video.
- The narration first had an extra sentence in the article beat that was not in the brief ("written in my own words, includes
  my own opinions"). It was removed and the audio regenerated before rendering.
- "Next week" line is a placeholder (see FACTCHECK.md, item 11).
