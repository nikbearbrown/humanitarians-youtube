# PROMPTS — "How AI Agents Are Scored"

What was asked of Claude, and the design intent per visual. No image, video or music model generated anything here. A small
language model (Qwen2.5-1.5B-Instruct) was the thing being tested; it wrote no part of the film except the quoted closing
message. B00, B07 and B08 are the channel's Remotion cards. B01–B06 are HyperFrames compositions (an HTML HUD and a three.js
stage on one paused timeline, written by `build_hf.py`), rendered frame by frame from the run's results.

## What was asked of Claude (paraphrased)

| When | Rohan asked | What came of it |
|---|---|---|
| 2026-12-23 | Start this week's videos; something AI related, technical, about agents | a numbered list of agent topics |
| 2026-12-23 | Topics 12 and 14 | "How Prompt Injection Works" and this film |
| 2026-12-23 | Download the small test model, and delete it when done | run locally, answers saved |
| Standing | No overlapping panels or text on the phone; plain titles; no surnames; nothing written to C: | the phone HUD is one column |

## The visuals

| Beat | Intent |
|---|---|
| B01 | the studio's week as a 3D planner; one lesson moves; then 400 tiles, a row per job |
| B02 | every route that worked for one job as a line from start to done; the written-down one is violet; exact matching turns the others red |
| B03 | 400 tiles; gold where it said it was done, red where the bookings were wrong anyway |
| B04 | the bookings it left slide onto the bookings wanted; the choir has no outline and turns red |
| B05 | bars for one to ten tries: at least one works (gold), all of them work (mint) |
| B06 | each block is one whole test's score: ten-run tests scatter, 400-run tests stack together |

## The renderer gate

| Need | Closest available | Verdict |
|---|---|---|
| a planner, routes and 400 runs as objects in 3D | no Remotion scene | HyperFrames + three.js → `build_hf.py` + `hyperframes/scenes/B0x.js` |
| the opening, the advice card, the outro | `ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro` | reused as-is |

No HyperFrames registry blocks are used.
