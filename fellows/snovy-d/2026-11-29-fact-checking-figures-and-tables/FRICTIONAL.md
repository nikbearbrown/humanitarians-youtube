# FRICTIONAL: building the Medhavy project-update video

2026-11-29 – 2026-11-30

Drafted with Claude from our build session, then checked and edited by me.

**What I was working on:** The weekly project-update video (16:9 and full-length 9:16) about fact-checking the Medhavy textbook's figures and tables, built with Brutalist 3a6d3979.

**Where it resisted, and what I did next:**
- **The Mac froze during the first 16:9 review render**, and I had to force-restart. The render script passed `--scale=2` to every Remotion composition, so cards that are already registered at 3840×2160 (FormBCard, FormACard) rendered at 7680×4320. A local fix in `runtime/scripts/remotion_scenes.py` now sets the scale from each composition's registered size. After the restart, I kept the beats that had finished, deleted the one partial render, and resumed one beat at a time at concurrency 1 and low priority.
- **A finished review cut vanished once.** The 16:9 review file was written, then was gone before the QC step could read it, so QC failed. Nothing in the toolkit deletes that file. Rerunning the same step produced a file that stayed. The cause is unknown.
- **Card text had to change to pass the toolkit's type check:**
  - The list cards needed a subtitle on every item. I approved a label/subtitle split for F01, F05 and F06, and dropped F06's "Small errors" item. Its only source was a per-folder FRICTIONAL.md draft I had removed.
  - "Body text → fix" became "Body text: fix", because the checker read the arrow as undersized text.
  - "Table vs. surrounding text" became "Table vs. body text" so the 9:16 card fits.
- **The portrait F01 and F05 cards overflowed the frame.** Shrinking the type would fail the minimum-size check, and tightening only the spacing still left F01's title outside the safe area. I chose native portrait still cards with the same text. They appear all at once with a slow zoom, instead of item by item.
- **My review changes:**
  - The composer screens showed a "Fable 5" model label. I had it changed to "Claude".
  - I kept the "Fellows, Snovy" greeting.
  - I accepted F08 and F09 as readable in 9:16. The QC gate flags them as small, so they're declared sparse by design.

**What Claude contributed, what I accepted/changed/rejected:**
- Claude wrote the beat sheet and narration from the evidence files, composed the stills, ran the renders and checks, and diagnosed the failures above.
- I approved the script, chose and signed the af_bella voice, and confirmed the pronunciations. I also made the label, subtitle and portrait-card decisions and reviewed both cuts.


