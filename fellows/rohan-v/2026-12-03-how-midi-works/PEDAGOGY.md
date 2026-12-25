# PEDAGOGY — "How MIDI Works"

How the reel is built to teach someone who has seen the word MIDI but has never been told what travels down the
cable or sits in the file.

## The register

*No assumed knowledge* and *the viewer has to learn something*: one key press, one short tune and one piano roll
carried through the middle of the video; every number measured on my own file and introduced as mine; then the
viewer hears the same file played two ways for themselves; history credited to companies, not people; and an
ending on three things to do.

## The shape

| Beat | Job | What the viewer can do after it |
|---|---|---|
| B00 ASK | the question: how music is sent as tiny messages instead of sound | expect a small version, built and tested |
| B01 MESSAGES | MIDI carries instructions; a key press is three bytes (note on, which key, how hard, the last two 0–127); middle C is 60; letting go sends note off | say what a MIDI message is |
| B02 THE FILE | a file is a list of those messages, each with a wait; my 8-bar tune is 1,348 bytes; the same 16 s as CD-quality audio is about 2,000 times bigger | explain why a MIDI file is tiny next to audio |
| B03 THE WIRE | 31,250 bits a second; 320 µs a byte, about 1 ms a note; a 4-note chord arrives one note at a time, the last just under 3 ms after the first | say how fast the original cable is, and why a chord still sounds together |
| B04 EDITS | tempo 120 → 160 is three bytes of the file; the melody's instrument is one | explain why MIDI is easy to edit |
| B05 LISTEN | the same file, a soft piano then a bright pluck | hear that the instrument, not the file, makes the sound |
| B06 RIVALS AGREE | rival makers agreed on one language; proposed 1981; two makers' synths played together in January 1983; the same messages today over USB and Bluetooth | place MIDI in time, and know it is still in use |
| B07 WHAT TO DO | open a free music-making app, play or draw a few notes, change the instrument | try it on their own device |
| B08 OUTRO | sign-off: "Note on, which key, and how hard." | — |

## Choices worth defending

- **One piano roll for the middle of the video.** B02 and B05 draw the same tune on the same roll, with melody
  always lime, bass orange, chords sky blue and drums rose, so B05's "same file" is a picture the viewer already
  knows. The parts are nudged apart on the roll so a key two parts share never hides one of them.
- **Real bytes, not illustrative ones.** B04's tiles are the first 200 bytes of `tune.mid`, and the bytes that change
  are the ones `midi.py` measured changing (`07 A1 20 → 05 B8 D8`; `C0 04 → C0 51`). B01's middle-C message is
  labelled as an example, and the tune's own first message sits beside it in landscape.
- **The status byte is not 0–127.** The narration first said all three bytes run from 0 to 127; the status byte
  ("note on") never does. The fact check held it, and the line now says "note on, then which key and how hard you
  hit it, both from zero to one hundred and twenty-seven" (FACTCHECK row 12).
- **Velocity is "how hard", never "how loud".** What velocity changes is up to the receiving sound, so the film
  doesn't draw a volume knob, and the run's 14.1 dB figure (my own piano) stays out of the film.
- **The wire is honest about being arithmetic.** B03's timings are worked out from the spec's 31.25 kbit/s and 10
  bits a byte, not measured on hardware; the chord is drawn with full 3-byte messages, the same model the narration
  uses, and wire time is visibly slowed (about 600 times) so it can be seen at all.
- **The size comparison says what it compares.** "About two thousand times" is 2,092, against uncompressed
  CD-quality WAV of the same 15.99 s; a compressed format would narrow the gap, and the film doesn't claim the
  ratio for MIDI files in general.
- **Hear it, don't just see it.** B05 plays the run's own two renders, set to the same level as the narration, so
  the difference the viewer hears is the instrument, not the volume. Only the melody's instrument changes between
  them; bass, pad and drums are the same in both.
- **No names, only makers.** B06 credits the two companies whose synths played together, and says "rival makers
  agreed on one language", which is the part that teaches; no single company is credited with inventing MIDI.
