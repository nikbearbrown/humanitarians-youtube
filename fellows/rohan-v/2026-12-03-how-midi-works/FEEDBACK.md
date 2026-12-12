# FEEDBACK — "How MIDI Works"

Reviewer notes. No reviews yet; the open questions below are for Rohan V.'s review. Week: 2026-11-23 to
2026-11-27 (late: built 2026-12-03).

## Open questions for Rohan V.

1. **Do the two instruments in B05 sound clearly different?** Both are maths-only instruments in `midi.py`: a soft
   electric piano (a sine with a touch of the 2nd and 3rd harmonics, a bell-like decay) and a bright pluck (a
   band-limited saw whose brightness follows velocity). Each clip is the first four bars, 8.0 s, set to the
   narration's level (−4.9 dB and −3.6 dB) so the difference is the sound, not the volume. On a phone speaker, and
   on earbuds, does the change from piano to pluck land? Please say what you listened on.
2. **Only the melody changes in B05.** Bass, pad and drums are the same in both renders; only the melody's
   instrument is swapped. The narration says "the same file, played by two instruments I made". Is that clear
   enough, or does it need "the melody played by"?
3. **B03 is arithmetic, not a measurement.** The 320 µs a byte and the chord's 0.96 / 1.92 / 2.88 / 3.84 ms come from
   the spec's 31.25 kbit/s and 10 bits a byte; no real keyboard or cable was measured. On screen, wire time is
   stretched about 600 times. Does B03 read as a worked example, or as a measurement?
4. **B01's example message.** The three chips are middle C (`90 3C 60`), an example chosen to match "Middle C is
   note sixty"; the tune's own first note (`90 40 60`, key 64) is shown only in landscape, because the phone
   column had no room for it. Is the example clear on the phone without it?
5. **LOGO LAW.** Sequential Circuits and Roland are named on screen in B06 without their marks (the synths are plain
   boxes): no logo for either is in the toolkit, and downloading one needs your OK. Should they be downloaded and
   added?
6. **The slides** were skipped for now, as you asked. Say when they are wanted.
7. **Hours** for this video: 20 for the week (Rohan's own figure, given 2026-12-03).
8. **Chapter times in the description** come from the beat durations (134.49 s in all); check them against the
   final cut.

## Settled before review (2026-12-03)

Raised by the fact check (an independent Claude agent; FACTCHECK) and fixed in the sheet before the narration was
generated as it stands now:

- **B01 (row 12, CORRECTED).** "note on, which key, and how hard you hit it, each from zero to one hundred and
  twenty-seven" put the status byte ("note on") in the 0–127 range, which it never is. Now "note on, then which key
  and how hard you hit it, both from zero to one hundred and twenty-seven".
- **B07 (row 35).** "a free music app" → "a free music-making app", so it can't be read as a streaming app.

Snapshot review fixes (BUILD-LOG §5): B03's invisible MIDI boxes, the bass hiding the pads on a shared key, and the
phone columns that ran past the safe line.

## How to leave feedback

Point at a beat by its ID. Narration durations are the master clock, so a note that changes narration forces
regenerating that beat's audio and re-running `bash ../run_audio.sh <reel>` (Kokoro, `align.py`, `mix_listen.py`
for B05's clips, `sync_cues.py`, then `props.durationSeconds`), checking that every cue in `cues.json` still
resolves, rebuilding and re-rendering the scene (`python build_hf.py B0x --render` for a HyperFrames beat, which
reads the new cues), and recompiling both cuts. Edit the sheet and `cues.json` directly: `author_sheet.py` must not be
re-run after the audio, because it overwrites the audio fields.

| Beat | Act | Component |
|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` |
| B01 | MESSAGES | HyperFrames `messages` (`hyperframes/B01-l.html`, `B01-v.html`, `scenes/B01.js`) |
| B02 | THE FILE | HyperFrames `file` |
| B03 | THE WIRE | HyperFrames `wire` |
| B04 | EDITS | HyperFrames `edits` |
| B05 | LISTEN | HyperFrames `listen`, + the two renders (`evidence/piano.wav`, `pluck.wav`) |
| B06 | RIVALS AGREE | HyperFrames `history` |
| B07 | WHAT TO DO | `HaiApplyCard` |
| B08 | OUTRO | `HaiTitleOutro` |

If a **number** is disputed, check [evidence/run.log](./evidence/run.log). Re-running the evidence is
`python midi.py` (deterministic: the drum noise is seeded by its note number, so the numbers, the file and the renders
repeat), then `python build_hf.py` to rewrite the compositions. Rendering writes its temporary frames to D:, never C:.
