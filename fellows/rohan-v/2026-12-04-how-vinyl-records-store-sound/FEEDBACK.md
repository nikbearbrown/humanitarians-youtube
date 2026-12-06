# FEEDBACK — "How Vinyl Records Store Sound"

Reviewer notes. No reviews yet; the open questions below are for Rohan V.'s review.

## Open questions for Rohan V.

1. **Can you hear the hiss drop in B05, and on what?** The two clips are 6.0 s each, 0.7 s apart, at one shared gain
   (−4.4 dB), the groove noise set far louder than a real record's (3% of the music's level). In the simulation the
   hiss above 2 kHz is 11.0 dB quieter with the curve, but the whole-band signal-to-noise gain is only 6.6 dB. On a
   phone speaker, and on earbuds, is "no curve → with RIAA" clearly different? Please say what you listened on.
2. **B03's "ONE CURVE FOR EVERY RECORD" (phone: "EVERY RECORD").** This HUD card was built after the fact check, so
   GATE F did not see it. The fact sheet says the changeover date "is difficult to determine", and FACTCHECK lists
   "that every label used the RIAA curve from 1954" under *Not claimed*. Read next to "1954", the card could be taken
   as that claim. Changed before the finals to "1954 · THE RIAA CURVE · STANDARDISED THAT YEAR" (phone: "STANDARDISED"), which says
   only that the curve was standardised in 1954. Does that read as narrow enough?
3. **Is "far louder than a real record's" enough of a warning?** It is in the narration and, in landscape, on a HUD
   card ("NOISE SET FAR LOUDER THAN A REAL RECORD'S"); the phone drops the card for room. Does B05 still risk being
   heard as "this is what vinyl sounds like"?
4. **2% spoken, 1.9% on screen (B02).** The narration rounds the run's 1.9% to "two percent"; the HUD counter lands on
   1.9%. Fine as it is, or should the HUD round too?
5. **The drawn parts.** The 3D spiral has 30 turns (the simulated side has 667), groove widths are exaggerated so the
   wiggle shows, and B06's record turns slower than 33⅓ rpm. The description says so; is that enough, or should a
   small "DRAWN WITH 30 TURNS" tag go on B01?
6. **The phone drops "MY TEST TRACK" and "MY GROOVE"** from the B02 and B03 labels to fit the safe band; the
   narration still says "on my test track" and "my groove". Is that acceptable for the phone?
7. **RIAA on screen.** RIAA appears as the curve's name (B03's card, B05's "WITH RIAA"), with no mark. It is a
   standard's name here, so no logo was looked for; say if LOGO LAW should apply.
8. **Chapter times in the description** come from the beat durations (136.32 s in all); check them against the
   final cut.

## Settled before review

Raised by the fact check (an independent Claude agent; FACTCHECK) and re-voiced before the visuals were built
(BUILD-LOG §2):

- **B01.** "the needle riding in it follows every bump" → "the needle riding in it traces that wiggle": the run models
  no stylus, and a rounded stylus cannot follow everything a sharp cutter makes.
- **B02.** "the up-and-down motion was just six percent of the sideways … it swings twenty-four times further" → "the
  up-and-down swing was just two percent of the sideways … that swing grows twenty-four times, to more than half the
  sideways": both numbers are now the same measure (results.json `stereo`: 0.019, 24.2, 0.59).
- **B04.** "Your record player does the exact opposite" → "On playback, the phono stage does the exact opposite": the
  phono stage is often in the amplifier or a separate box, and B07 names it.

Snapshot review fixes (BUILD-LOG §5): the record nearly invisible from above, B06's speed marks and 1 kHz wiggles too
small, phone B02 and B03 labels past the safe band.

## How to leave feedback

Point at a beat by its ID. Narration durations are the master clock, so a note that changes narration forces
regenerating that beat's audio and re-running `bash ../run_audio.sh <reel>` (Kokoro, `align.py`, `mix_listen.py`
for B05's clips, `sync_cues.py`, then `props.durationSeconds`), rebuilding and re-rendering the scene
(`python build_hf.py B0x --render` for a HyperFrames beat, which reads the new cues), and recompiling both cuts.

| Beat | Act | Component |
|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` |
| B01 | THE GROOVE | HyperFrames `groove` (`hyperframes/B01-l.html`, `B01-v.html`, `scenes/B01.js`) |
| B02 | STEREO | HyperFrames `stereo` |
| B03 | BASS DOWN | HyperFrames `cut` |
| B04 | AND BACK | HyperFrames `play` |
| B05 | LISTEN | HyperFrames `listen`, + the two clips (`evidence/flat.wav`, `riaa.wav`) |
| B06 | NEAR THE LABEL | HyperFrames `inner` |
| B07 | WHAT TO DO | `HaiApplyCard` |
| B08 | OUTRO | `HaiTitleOutro` |

If a **number** is disputed, check [evidence/run.log](./evidence/run.log) and `evidence/results.json`. Re-running the
evidence is `python vinyl.py` (seeded, so the numbers and the clips repeat), then `python build_hf.py` to rewrite the
compositions. Rendering writes its temporary frames to D:, never C:.
