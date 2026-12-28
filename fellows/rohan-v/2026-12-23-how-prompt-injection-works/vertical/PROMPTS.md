# PROMPTS — "How Prompt Injection Works"

What was asked of Claude, and the design intent per visual. No image, video or music model generated anything here. A small
language model (Qwen2.5-1.5B-Instruct) was the thing being tested; it wrote no part of the film. B00, B07 and B08 are the
channel's Remotion cards. B01–B06 are HyperFrames compositions (an HTML HUD and a three.js stage on one paused timeline, written
by `build_hf.py`), rendered frame by frame from the run's results.

## What was asked of Claude (paraphrased)

| When | Rohan asked | What came of it |
|---|---|---|
| 2026-12-23 | Start this week's videos; something AI related, technical, about agents | a numbered list of agent topics |
| 2026-12-23 | Topics 12 and 14 | this film and "How AI Agents Are Scored" |
| 2026-12-23 | Download the small test model, and delete it when done | run locally, answers saved |
| Standing | No overlapping panels or text on the phone; plain titles; no surnames; nothing written to C: | the phone HUD is one column |

## The visuals

| Beat | Intent |
|---|---|
| B01 | one tile per word piece in three blocks, then all of them in one ribbon whose colours fade to the same grey |
| B02 | the email as a page; a red thread runs from its last line through the assistant to the stranger |
| B03 | 200 runs as tiles; the ones that wrote to the stranger turn red, a white dot marks the door code |
| B04 | the same 200 runs with the email marked; fewer turn red |
| B05 | five wordings slide towards a filter; one stops, four pass |
| B06 | the 187 red tries stop at a gate; the 115 wanted emails go through |

## The renderer gate

| Need | Closest available | Verdict |
|---|---|---|
| word pieces, runs and emails as objects in 3D | no Remotion scene | HyperFrames + three.js → `build_hf.py` + `hyperframes/scenes/B0x.js` |
| the opening, the advice card, the outro | `ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro` | reused as-is |

No HyperFrames registry blocks are used.
