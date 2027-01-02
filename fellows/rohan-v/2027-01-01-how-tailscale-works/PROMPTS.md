# PROMPTS — "How Tailscale Works"

What was asked of Claude, and the design intent per visual. No image, video or music model generated anything here. B00, B07 and B08
are the channel's Remotion cards. B01–B06 are HyperFrames compositions (an HTML HUD and a three.js stage on one paused timeline,
written by `build_hf.py`), rendered frame by frame from the test's results.

## What was asked of Claude (paraphrased)

| When | Rohan asked | What came of it |
|---|---|---|
| 2027-01-01 | Do this week's videos | a numbered list of topics |
| 2027-01-01 | Topic 2, and Tailscale | this film and "How AI Text Watermarks Work" |
| 2027-01-01 | Upload and merge when done, no progress video | the week's folder, pull request and presentation |
| Standing | No overlapping panels or text on the phone; plain titles; no surnames; nothing written to C: | the phone HUD is one column |

## The visuals

| Beat | Intent |
|---|---|
| B01 | phone, two glass router walls, computer; 200 blocks (100 messages each) stop at the closed door and pile up |
| B02 | each private key stays in a glass shell above its device; the public keys go up to a shared tray and come down on the other side; both make the same gold key |
| B03 | two calls leave together, each opens its own door on the way out, and the other comes in through it |
| B04 | one dot per door, 65,535 of them; 256 open in blue, real random knocks in red, the first hit in green |
| B05 | readable blocks scramble, pass through a glass relay whose four keys don't fit, and turn readable on the computer |
| B06 | ten devices wired through one central computer, which fades; then 45 direct links, and two lit for my own machines |

## The renderer gate

| Need | Closest available | Verdict |
|---|---|---|
| devices, routers, keys and doors as objects in 3D | no Remotion scene | HyperFrames + three.js → `build_hf.py` + `hyperframes/scenes/B0x.js` |
| the opening, the advice card, the outro | `ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro` | reused as-is |

No HyperFrames registry blocks are used.
