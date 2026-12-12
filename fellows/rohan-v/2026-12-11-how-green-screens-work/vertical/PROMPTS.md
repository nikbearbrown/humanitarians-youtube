# PROMPTS — "How Green Screens Work"

What was asked of Claude this week, and the design intent per visual. No image, video or music model generated
anything here. B00, B07 and B08 are the channel's Remotion cards. B01–B06 are HyperFrames compositions (an HTML HUD
and a three.js stage on one paused timeline, written by `build_hf.py`), rendered frame by frame from the run's
images and numbers.

## What was asked of Claude (paraphrased)

| When | Rohan asked | What came of it |
|---|---|---|
| Start of the week (2026-12-11) | Options for this week's videos, one of them a progress video | four explainer options offered; Rohan picked "How green screens work" |
| Planning | (standing) build it the same way as last week | HyperFrames + three.js body scenes, both cuts at 4K |
| Hours | 20 for the week (Rohan's own figure, given 2026-12-11) | — |
| Carried over from week 11 | On the phone, no overlapping panels or text; if it doesn't fit, remove text from the bottom and use the room to space the panels | the phone HUD is one evenly spaced column with no closing line (`hfkit.py`); phone labels shortened where they ran long |
| Standing | Plain language, a beginner audience; plain titles; no surnames | the narration, the title, these docs |

## The evidence, and what changed before scripting

`greenscreen.py` builds a made-up studio shot where the true alpha is known, then scores the keyers against it. Three
corrections were made after the first run, before any script was written (`BUILD-LOG.md` §2):

1. **The colour-difference keyer had no clip levels.** Sensor noise read as half-transparent screen. Real keyers clip
   black and white, so clip levels were added and chosen by sweep, the same way the hard key's threshold was.
2. **The spill metric couldn't see the spill.** The white shirt clipped to full brightness, and skin is redder than
   it is green. The shirt was made light grey and spill measured on its edges.
3. **"Why green" came out mixed** (green channel 29% less noisy, the key no cleaner), so the film claims only what
   was measured.

## The renderer gate

| Need | Closest available | Verdict |
|---|---|---|
| the shot, its alpha, mattes and composites as real images, side by side and pushed into | no Remotion scene shows image panes in 3D | HyperFrames + three.js → `build_hf.py` + `hyperframes/scenes/B0x.js` |
| one RGGB sensor tile (B05) | none | four glowing boxes in three.js |
| the opening, the advice card, the outro | `ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro` | reused as-is |

No HyperFrames registry blocks are used. Every element is drawn by `build_hf.py`, `hyperframes/scenes/B0x.js`, `_gs.js`
and the shared kit.
