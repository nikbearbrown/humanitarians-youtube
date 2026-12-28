# PROMPTS — "How ZIP Files Work"

What was asked of Claude, and the design intent per visual. No image, video or music model generated anything here.
B00, B07 and B08 are the channel's Remotion cards. B01–B06 are HyperFrames compositions (an HTML HUD and a three.js
stage on one paused timeline, written by `build_hf.py`), rendered frame by frame from the run's numbers.

## What was asked of Claude (paraphrased)

| When | Rohan asked | What came of it |
|---|---|---|
| 2026-12-23 | The videos for last week; more options; two STEM videos, no progress update | fifteen topics offered |
| 2026-12-23 | Topics 12 and 14, after checking they are new | no earlier video on either found |
| Standing | No overlapping panels or text on the phone; plain titles; no surnames; nothing written to C: | the phone HUD is one column; labels shortened after the snapshot review |

## The visuals

| Beat | Intent |
|---|---|
| B01 | the whole song as 1,228 letter tiles; the three choruses glow |
| B02 | the second and third chorus fold into three-byte notes with a line back to the first |
| B03 | letters with their real code lengths as bit tiles |
| B04 | 537 byte tiles unfold back into the song |
| B05 | five files as columns, filled to the size their zip kept |
| B06 | a wall of random bytes; then eight 3-bit files and seven shorter places |

## The renderer gate

| Need | Closest available | Verdict |
|---|---|---|
| a song's letters, copies and codes as tiles in 3D | no Remotion scene | HyperFrames + three.js → `build_hf.py` + `hyperframes/scenes/B0x.js` |
| the opening, the advice card, the outro | `ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro` | reused as-is |

No HyperFrames registry blocks are used.
