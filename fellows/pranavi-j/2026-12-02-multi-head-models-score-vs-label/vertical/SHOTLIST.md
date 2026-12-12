# SHOTLIST (vertical companion) — Multi-Head Models: When the Score and the Label Disagree

Full-length 9:16 native-portrait companion to `../scenes.py`, built via `./art vertical`. Same 10
beats, same narration, same per-beat durations as the landscape master (235.652s total) — see
`../SHOTLIST.md` for the beat-by-beat content table. `scenes.py` here is a hand-authored portrait
RE-LAYOUT of every beat (MAX_W=3.4 content-width budget, stacked label/value rows, re-wrapped
narrower text), not a crop of the landscape master. Every `self.play`/`self.wait` duration matches
`../scenes.py` beat-for-beat (verified via the same sum-of-plays-and-waits check), so total runtime
matches the landscape master exactly.

## QC status
Real pixel-true portrait layout audit (`manim_layout_audit.py --portrait --curve-strict`): all 10
classes CLEAN, 0 errors / 0 warnings, after fixing 7 real (non-blocking at the audit stage, but
genuinely out-of-safe-area) title/closing-line placements found during the first pass — see
`../BUILD-LOG.md` and `../FRICTIONAL.md` for the full trace.
