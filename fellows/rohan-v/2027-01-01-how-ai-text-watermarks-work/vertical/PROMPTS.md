# PROMPTS — "How AI Text Watermarks Work"

What was asked of Claude, and the design intent per visual. No image, video or music model generated anything here. A small
language model (Qwen2.5-1.5B-Instruct) wrote the short stories being tested; it wrote no part of the film. B00, B07 and B08 are the
channel's Remotion cards. B01–B06 are HyperFrames compositions (an HTML HUD and a three.js stage on one paused timeline, written by
`build_hf.py`), rendered frame by frame from the test's results.

## What was asked of Claude (paraphrased)

| When | Rohan asked | What came of it |
|---|---|---|
| 2027-01-01 | Do this week's videos | a numbered list of topics |
| 2027-01-01 | Topic 2, and Tailscale | this film and "How Tailscale Works" |
| 2027-01-01 | Download the small test model; upload and merge when done | run locally, texts saved; the week's folder, pull request and presentation |
| Standing | No overlapping panels or text on the phone; plain titles; no surnames; nothing written to C: | the phone HUD is one column |

## The visuals

| Beat | Intent |
|---|---|
| B01 | the real text so far as paper tiles, one per word piece; four cards for the next word, as tall as their chance |
| B02 | a gold key colours the same four cards green or red, then the heights move to the real chances after the lean |
| B03 | one marked and one ordinary text, a tile per piece; the colours come on and each text is sorted into green below, red above |
| B04 | six columns of a hundred tiles, one per text length, filled green by the share caught; then thirty counting and list answers |
| B05 | one real marked text; swapped words flip in gold and come back with a coin's colour |
| B06 | the same hundred marked texts four times: as written, reworded, through French and back, and retold from notes; green where the mark is still found |

## The renderer gate

| Need | Closest available | Verdict |
|---|---|---|
| word pieces, choices and whole texts as objects in 3D | no Remotion scene | HyperFrames + three.js → `build_hf.py` + `hyperframes/scenes/B0x.js` |
| the opening, the advice card, the outro | `ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro` | reused as-is |

No HyperFrames registry blocks are used.
