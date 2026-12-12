# FEEDBACK — "How QR Codes Work"

Reviewer notes. No reviews yet; the open questions below are for Rohan V.'s review. This is the late video for the
week of 2026-11-23 to 2026-11-27, built 2026-12-03.

## Open questions for Rohan V.

1. **The switch from the 29 × 29 code to the 33 × 33 code.** B01–B03 show my level-M code; B04 and B05 show my
   level-H code, because that is the one the narration talks about there ("the highest of four levels", "my
   highest-level code"), and the same link at level H needs a bigger grid. The HUD says "LEVEL H", but the narration
   never says the code got bigger. Is the switch noticeable, and does it need a word?
2. **B04's 30% against the HUD's 32%.** The narration says "up to about thirty percent of the bytes, if the damage is
   spread out" (the standard's figure for level H); the HUD counts to 32%, which is my code's exact limit if the
   damage falls evenly over its four blocks (FACTCHECK row 19). Do the two numbers read as agreeing, or as a
   contradiction?
3. **The phone cut is thinner than landscape.** To keep the phone column inside the 0.86 H safe line, B01 phone lost
   the 29 × 29 stat (its heading now reads "29 × 29 = 841 MODULES"), B03 phone shows the nine scores as a 3×3 chip
   grid without the "MASK 0 WINS" stat, and B05 phone drops the area note (15.5% / 2.6%). Does each phone beat still
   carry the number the narration says?
4. **Clean images only.** The run reads perfect synthetic images; nothing was printed, photographed, tilted or
   blurred. Should a later version add a camera test, or is the honest wording ("my code", no claim about printed
   codes) enough?
5. **LOGO LAW.** Denso Wave is named on screen in B06 ("DENSO WAVE") without its mark; no logo was downloaded, and
   downloading one needs your OK. Should one be added?
6. **Weekly slides.** Skipped for this week at your request; say if you want them made later.
7. **Chapter times in the description** come from the beat durations (123.04 s in all); check them against the
   final cut.

## Settled before review (2026-12-03)

Raised by the fact check (an independent Claude agent; FACTCHECK, 4 rows held, all re-worded as proposed and now
CORRECTED) and re-voiced the same day (BUILD-LOG §2):

- **B02.** "Everything else is data." → "Almost everything else is data.": besides the 147 corner-square
  modules, 127 more are separators, timing, alignment, format and the one fixed dark module, not data.
- **B04.** "they can fix about a third of the code" → "they can repair up to about thirty percent of the bytes, if
  the damage is spread out": the limit counts codewords, not area, the standard says 30%, and unlucky damage fails
  sooner.
- **B06.** "It holds the patent but chose not to enforce it" → "It patented the design but chose not to enforce the
  patent": the US counterpart is listed as expired, so "holds" was likely out of date.
- **B07 (screen).** "Spare bytes turn damage into nothing." → "Spare bytes turn small damage into nothing.": damage
  beyond the limit always failed in the run.

Snapshot and pre-check fixes (BUILD-LOG §5): phone HUD columns that ran past the safe line (B01, B02, B03),
landscape B03's bars compacted, landscape B04's error-correction levels panel removed.

## How to leave feedback

Point at a beat by its ID. Narration durations are the master clock, so a note that changes narration forces
regenerating that beat's audio and re-running `bash ../run_audio.sh <reel>` (Kokoro, `align.py`, `sync_cues.py`,
then `props.durationSeconds`), rebuilding and re-rendering the scene (`python build_hf.py B0x --render` for a
HyperFrames beat, which reads the new cues), and recompiling both cuts.

| Beat | Act | Component |
|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` |
| B01 | PARTS | HyperFrames `anatomy` (`hyperframes/B01-l.html`, `B01-v.html`, `scenes/B01.js`) |
| B02 | DATA | HyperFrames `zigzag` |
| B03 | MASK | HyperFrames `mask` |
| B04 | REPAIR | HyperFrames `repair` |
| B05 | LOGO | HyperFrames `logo` |
| B06 | ORIGIN | HyperFrames `origin` |
| B07 | WHAT TO DO | `HaiApplyCard` |
| B08 | OUTRO | `HaiTitleOutro` |

If a **number** is disputed, check [evidence/run.log](./evidence/run.log). Re-running the evidence is
`python qr.py` (seeded, so the numbers repeat), then `python build_hf.py` to rewrite the compositions. Rendering
writes its temporary frames to D:, never C:.
