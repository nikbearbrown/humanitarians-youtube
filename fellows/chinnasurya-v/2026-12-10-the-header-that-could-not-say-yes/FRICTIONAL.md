# FRICTIONAL — THE HEADER THAT COULD NOT SAY YES

Built on the pipeline established by the first reel in this batch, so the two
traps that cost time there did not recur here:

- Opening states that drew only the revealed rows read as broken media. The
  shared renderer now draws every row's rule from the first frame and reveals
  only text, so the layout never re-flows and no state looks like failed media.
- `shorts.py` centre-cuts 16:9 media by default, which slices flush-left
  layouts. Portrait is re-rendered natively and installed at
  `short/media/<beat>.mp4`; the documented `pantry/` path is never consulted by
  `resolve_slot` on this toolkit version.

Both cuts compiled and passed gate V without a second attempt.

Worth recording: the reel is specified as a short `scenes/scenes.json` against a
shared renderer rather than a program of its own. That is what made building a
set of these at one sitting possible, and it means a layout fix applies to every
reel at once rather than being repeated per reel.
