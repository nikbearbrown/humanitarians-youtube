# SHOTLIST — The Token That Verified Nothing

3840×2160, 24 fps. Four colours: ground `#0A0A0A`, paper `#F2F0EB`,
signal `#E8452C`, mute `#6B6B6B`. Hard cuts only, no easing, no rounded corners.

All visuals rendered out-of-tree by `scenes/render_scenes.py` into `media/`.
Row scaffolding is drawn from the first frame of every beat so the layout never
re-flows as text reveals.

| Beat | Type | Source | Motion | What the viewer watches |
|---|---|---|---|---|
| B00 | TITLE | own | hard-snap | Signal rule across the top, two-line display title, mute rule and mono caption at the foot |
| B01 | DIAGRAM | own | step-reveal | Three slots established at once; TEXTBOOK, then TOKEN in signal, then HUB |
| B02 | DIAGRAM | own | step-reveal | Three mono field names in mute, then SIGNATURE arriving in signal on its own rule |
| B03 | SEQUENCE | own | step-reveal | VERIFY in mute, FAILED in signal, DECODE IT ANYWAY in paper |
| B04 | TABLE | own | step-reveal | Two mute outcome rows, then the signal row: bad signature, decoded and accepted |
| B05 | DIAGRAM | own | hard-snap | A forged payload with SIGNATURE: NONE, hard cutting to a full-frame ACCEPTED |
| B06 | STATEMENT | own | step-reveal | WRITTEN FOR OLD TOKENS in mute, then KEPT FOR EVERY TOKEN in signal |
| B07 | TABLE | own | step-reveal | The two surviving outcomes in paper, then NO THIRD PATH in signal display |
| B08 | STATEMENT | own | hard-snap | The lesson in two rows, hard cutting to the title restated |

## Timing

Audio is the master clock. Establishing states carry short fixed frame counts
(24 to 36 frames); the settled content state carries the largest elastic weight,
so no empty or transitional state holds longer than the content it introduces.
