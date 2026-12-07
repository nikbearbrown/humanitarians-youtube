# FRICTIONAL — How MIDI Works

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned, appended as the work goes and never rewritten. What an
entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-03 — A MIDI file written by hand, and the cue that wasn't in the narration

> Written during the build (2026-12-03), for the earlier week of 2026-11-23 to 2026-11-27 (a late submission).

**Working on.** The STEM explainer for the week of 2026-11-23 to 2026-11-27, made late: how MIDI works. I asked for
topic ideas with variety, then for audio-related ones too, and picked "How MIDI works"; I asked to use HyperFrames
again, to skip the slides for now, and that the late week be made too. Hours: 20 for the week (Rohan's own figure, given 2026-12-03). The evidence
is a small MIDI toolkit built from the spec: an original 8-bar tune in C major written as a Standard MIDI File byte
by byte, my own parser to read it back, the original cable's timing worked out from its bit rate, two edits counted
byte by byte, and two instruments of my own that play the same file. B05 plays both so viewers can hear that the
file holds no sound.

**Tried, and expected.**
- No prediction was written down before the build. What the fact sheet led us to expect: that a note would be three
  bytes, and so about a millisecond on the original cable; that a tempo change would touch only the three bytes of
  the tempo event; and that an instrument change would be a single program-change byte. Those held: 960 µs for a
  Note On, 3 bytes changed for 120 → 160 BPM, 1 byte for the melody's instrument (4 → 81).
- Expected: that my parser would read back exactly what my writer wrote. It did: the melody's start ticks, keys and
  velocities came back identical.

**Where it resisted, and what I did next.**
- The fact check held one line in B01: "each from zero to one hundred and twenty-seven" included the status byte,
  which is never in that range. It now says "note on, then which key and how hard you hit it, both from zero to one
  hundred and twenty-seven"; B07's "free music app" became "free music-making app".
- After the audio, one cue wasn't found: `sync_cues.py` reported B04's `swap` anchor "Swapping the melody" as NOT
  FOUND, because the narration says "melody's". I edited `cues.json` to "Swapping the" and re-ran `sync_cues.py`.
  The lesson: `author_sheet.py` must not be re-run after the audio, because it overwrites the audio fields, so fixes
  after that point go into `cues.json` and the sheet directly.
- A Python f-string split across lines broke the B02 builder: a continuation line needed to be an f-string too.
- Snapshot review found B03's two MIDI boxes invisible on the dark stage (now brightened and moved to ±3.9), and the
  bass hiding the pads on the piano roll where the two shared a key (each part is now nudged apart: melody +0.45,
  bass −0.45).
- On the phone the HUD ran past the 0.86 safe line. B01 dropped "my tune's first note", B02 the parts key, B03 got
  shorter labels, B04 dropped its "1 byte changed" stat, B05 dropped the closing panel, and B06's cards went to one
  line each; `_kit/inkfloor.py` then reported OVER 0.
- The clip pre-check first reported size and overlap FAIL on the HyperFrames clips: this week's composition names
  were not yet in the toolkit's GATE T data-image exemption list. They were added locally (not pushed), and all 12
  clips then passed.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude researched the messages, the cable, the file format and the history (the graded fact sheet), wrote the
  tune, the MIDI writer, the parser, the cable arithmetic, the edit counts and the two instruments, the three.js
  scenes, the HUD and the docs, and ran an independent fact-check pass. I chose the topic from the audio-related
  ideas, chose HyperFrames again, decided to skip the slides for now and to make the late week too, kept my
  week-11 phone rule, and kept the fellows-repo rule that no surnames appear, so no engineer or founder is named.
  Review of the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: MIDI sends instructions, not sound; a note is three bytes, two of them 0–127 and the first a status byte that
  says what kind of message it is; a file is those messages with waits between them, which is why it is so small;
  on the original cable a chord arrives one note at a time, within a few milliseconds; and the instrument, not the
  file, decides the sound.
- Still don't: how close real keyboards and cables come to the arithmetic (nothing was measured on hardware);
  how MIDI 2.0 changes the messages beyond what the fact sheet says; and whether my two instruments sound different
  enough on a phone speaker for B05 to convince. The last is open in FEEDBACK.

Evidence: [`evidence/run.log`](./evidence/run.log), [BUILD-LOG](./BUILD-LOG.md).
