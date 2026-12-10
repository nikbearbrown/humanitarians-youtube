# SOURCES — How MIDI Works

Full notes, confidence levels and the "don't say" items: `week-14/_research/facts-midi.md`. Checked 2026-12-03.
Some of these pages name the engineers and founders behind MIDI; no person is named here, in the narration or on
screen (fellows-repo rule): people are referred to by role or company.

## What MIDI is: messages, not sound

- Wikipedia, "MIDI": "MIDI itself contains no sound"; the receiving instrument makes the audio.
  <https://en.wikipedia.org/wiki/MIDI>. B00, B01.
- The MIDI Association, "Summary of MIDI 1.0 messages": Note On is a status byte `1001nnnn`, a key number
  `0kkkkkkk` and a velocity `0vvvvvvv`; Note Off is `1000nnnn` with the same two data bytes; data bytes start with a
  0 bit, so key and velocity run 0–127, while status bytes start with a 1; the low four bits of the status byte are
  the channel (1–16). <https://midi.org/summary-of-midi-1-0-messages>. B01, B08.
- The MIDI Association, "MIDI octave and note numbering standard": "The MIDI specification only defines Middle C as
  note number 60"; the octave label (C3, C4) varies by maker, so the film gives none.
  <https://midi.org/community/midi-specifications/midi-octave-and-note-numbering-standard>. B01.
- The MIDI Association, "Zero velocity note on": a Note On with velocity 0 also ends a note.
  <https://midi.org/community/midi-specifications/zero-velocity-note-on>. Background; not stated (why B01 doesn't
  claim note off is the only way).
- Velocity is how hard the key was struck; the receiving sound decides what it changes (fact sheet §1). Why the
  film never calls velocity volume. B01.

## The original cable

- MIDI 1.0 Electrical Specification (update): 31.25 kbaud (±1%), asynchronous serial, 1 start bit, 8 data bits,
  1 stop bit.
  <https://midi.org/wp-content/uploads/wpforo/default_attachments/1709416667-ca33-MIDI-10-Electrical-Specification-Update.pdf>.
  B03.
- Wikipedia, "MIDI": "Each byte with its frame uses 320 microseconds." <https://en.wikipedia.org/wiki/MIDI>. B03.
- The MIDI Association, "MIDI connections": MIDI "started out on a 5 PIN DIN plug"; USB is now the most widely
  used transport. <https://midi.org/midi-connections>. B03 (the "original cable"), B06.
- Microsoft Learn, "Receiving running-status messages": a sender may omit a repeated status byte.
  <https://learn.microsoft.com/en-us/windows/win32/multimedia/receiving-running-status-messages>. Background; not
  stated (the run's file uses it: 1,348 bytes against 1,444 without; B03's chord uses full 3-byte messages).

## History

- The MIDI Association, "MIDI history chapter 6: MIDI begins, 1981–1983": a "Universal Synthesizer Interface"
  paper at an AES convention in October 1981; the first public demonstration at Winter NAMM, January 1983, a
  Sequential Circuits synth connected to a Roland synth. The city of the 1981 paper conflicts between sources, so
  the film gives none. <https://midi.org/midi-history-chapter-6-midi-begins-1981-1983>. B06.
- The MIDI Association, "Historical early MIDI documents uncovered": the 1981 proposal was not yet MIDI (19.2 kBaud
  over 1/4-inch jacks), which is why the film says "proposed", not "invented"; the January 1983 demonstration.
  <https://midi.org/historical-early-midi-documents-uncovered>. B06.
- Roland press release (2013): the Technical Grammy for MIDI. <https://www.roland.com/us/company/press_releases/2013/1657/>.
  Background; not stated.

## The file

- The MIDI Association, "Standard MIDI Files specification": a way of interchanging "time-stamped MIDI data".
  <https://midi.org/standard-midi-files-specification>. B02.
- CCRMA (Stanford), "MIDI file format": an `MThd` header chunk followed by `MTrk` track chunks.
  <https://ccrma.stanford.edu/~craig/14q/midifile/MidiFileFormat.html>. B02, B04 (the file's own bytes).
- mido documentation, "MIDI files": every message has a delta time (ticks since the last message); tempo is a meta
  event (`FF 51 03`) in microseconds per quarter note, 500,000 = 120 BPM; formats 0, 1 and 2.
  <https://mido.readthedocs.io/en/stable/files/midi.html>. B02, B04.
- A MIDI file is "a list of timed note messages, like a player-piano roll", not a recording (fact sheet §4, safe
  wording). B02.
- Wikipedia, "General MIDI": 128 instrument programs (numbered 1–128 in docs, sent as 0–127); channel 10 for
  percussion. <https://en.wikipedia.org/wiki/General_MIDI>. Background (the run puts its drums on channel 10, and
  FACTCHECK reads the program change 4 → 81 in General MIDI terms); not stated.
- The .mid format's year is disputed between sources (fact sheet §4). Not stated.

## Today

- The MIDI Association, "MIDI connections" (above) and "MIDI over Bluetooth Low Energy (BLE-MIDI)".
  <https://midi.org/midi-over-bluetooth-low-energy-ble-midi>. B06.
- Sound On Sound, MIDI's 40th birthday (2023): MIDI "is still fundamental to the operation of our studios".
  <https://www.soundonsound.com/people/leader-award-winning>. B06 (MED; the narration drops "every").
- MIDI 2.0 (fact sheet §5: KVR Audio, the MIDI Association, Sound On Sound). Background; not stated.

## Trying it (B07)

- Apple, GarageBand for Mac, Piano Roll Editor. <https://support.apple.com/guide/garageband/gbnd547cda7a/mac>. B07.
- Apple, GarageBand for Mac, choosing a different patch for a track.
  <https://help.apple.com/garageband/mac/10.1.5/en.lproj/gbnd8417be34.html>. B07.
- BandLab Help, "Using BandLab virtual instruments" (free virtual instruments and a MIDI editor on web, Android and
  iOS). <https://help.bandlab.com/hc/en-us/articles/46380376077593-Using-BandLab-Virtual-Instruments>. B07.
  Neither app is named in the film ("a free music-making app").

## Evidence and tools

- `midi.py`, `mix_listen.py`, `build_hf.py`, `author_sheet.py`, `hyperframes/scenes/` and `evidence/` in this
  folder; the shared week kit in `week-14/_kit/` (`hfkit.py`, `hfparts.py`, `kit3.js`, `author.py`, `add_qc.py`,
  `vertical_strings.py`, `inkfloor.py`); `week-14/run_audio.sh`, `render_hf.sh`, `snap.sh`, `hfgate.py`.
- three.js 0.187.0 (MIT licence), shipped in `hyperframes/assets/` (`three.module.min.js`, `three.core.min.js`,
  `three-LICENSE.txt`); vendored for the week in `week-14/_vendor`.
- HyperFrames 0.8.43 (HTML rendered to video, GSAP timeline); Kokoro `af_bella` for the narration; Source Serif 4
  and Inter for type; NumPy and SciPy for the run.
