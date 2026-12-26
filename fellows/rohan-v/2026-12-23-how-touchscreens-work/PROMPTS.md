# PROMPTS — "How Touchscreens Work"

What was asked of Claude, and the design intent per visual. No image, video or music model generated anything here.
B00, B07 and B08 are the channel's Remotion cards. B01–B06 are HyperFrames compositions (an HTML HUD and a three.js
stage on one paused timeline, written by `build_hf.py`), rendered frame by frame from the run's numbers.

## What was asked of Claude (paraphrased)

| When | Rohan asked | What came of it |
|---|---|---|
| 2026-12-23 | The videos for last week; more options; two STEM videos, no progress update | fifteen topics offered |
| 2026-12-23 | Topics 12 and 14, after checking they are new | no earlier video on either found |
| Standing | No overlapping panels or text on the phone; plain titles; no surnames; nothing written to C: | the phone HUD is one column; labels moved or shortened after the snapshot review |

## The visuals

| Beat | Intent |
|---|---|
| B01 | the glass lifts off, 32 rows and 15 columns draw in, 480 crossings light up |
| B02 | one crossing in cross-section: solved field lines bend from the column to the finger |
| B03 | a scan sweeps the rows; the signal map rises into a hill under the finger |
| B04 | columns of signal under a fingertip; nearest crossing against weighted average |
| B05 | row and column totals give four spots, then every crossing gives two |
| B06 | finger, glove and plastic pen, each with the signal it leaves |

## The renderer gate

| Need | Closest available | Verdict |
|---|---|---|
| a sensor grid, field lines and signal hills in 3D | no Remotion scene | HyperFrames + three.js → `build_hf.py` + `hyperframes/scenes/B0x.js` |
| the opening, the advice card, the outro | `ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro` | reused as-is |

No HyperFrames registry blocks are used.
