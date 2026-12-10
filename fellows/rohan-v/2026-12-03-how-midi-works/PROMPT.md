# PROMPT — "How MIDI Works"

The brief, and how each constraint was resolved.

## Constraints given

Rohan V., for the week of 2026-11-23 to 2026-11-27 (late: built 2026-12-03): a STEM explainer. He asked for variety
in the topics, then for audio-related ones too, and picked "How MIDI works". He asked to use HyperFrames again (the
three.js stages carry over from weeks 12–13), to skip the slides for now, and that the late week be made too.

Hours: 20 for the week (Rohan's own figure, given 2026-12-03). Built 2026-12-03.

## How each constraint was resolved

| Constraint | Resolution |
|---|---|
| A STEM topic, audio-related | what a MIDI message is (note on, which key, how hard: three bytes), what a MIDI file is (a list of timed messages, like a player-piano roll), how fast the original cable is (320 µs a byte; a chord arrives one note at a time), why it is easy to edit (a tempo change is three bytes, an instrument change one), that the instrument makes the sound (the same file played by two instruments), and where it came from |
| Required opening line, AI disclosure | B00, verbatim; disclosure on screen ("Narration: AI voice (Kokoro af_bella), script by Rohan V.") |
| Executable evidence | `midi.py` writes an original 8-bar tune as a Standard MIDI File byte by byte, reads it back with its own parser (melody round trip identical), times it on the 31.25 kbit/s cable, counts the bytes a tempo and an instrument edit change, and renders the same file with two instruments of its own; every number in B01–B05 is the run's; B05 plays the run's two renders |
| The cable timings are arithmetic, not a measurement | the timings come from the spec's 31.25 kbit/s and 10 bits a byte; no real keyboard or cable was measured, and FACTCHECK and these docs say so; the narration's chord gap uses full 3-byte messages, and B03 draws them that way |
| Velocity is not volume (fact sheet DON'T) | the narration says "how hard you hit it"; the HUD says "HOW HARD · 96"; no volume knob is drawn; the run's "14.1 dB louder" line describes my own piano and is not spoken or shown |
| No person named (fellows-repo rule) | B06 names the two companies whose synths played together in 1983 (Sequential Circuits, Roland) and says "rival makers"; no engineer, founder or award recipient is named on screen, in the narration or in these docs |
| HyperFrames + three.js | B01–B06 are HyperFrames compositions with three.js stages; B00, B07 and B08 stay on the channel's Remotion cards; three.js 0.187.0 (MIT, the version approved in week 12) is vendored in `week-14/_vendor` and ships in `hyperframes/assets/` with its licence |
| A listening clip people can actually hear | `mix_listen.py` appends the first four bars (8.0 s) of `piano.wav` and then of `pluck.wav` to B05's narration, unedited apart from a level match to the narration and a 0.4 s fade-out, in stereo at 48 kHz (the mono renders play in both ears) |
| The slides | skipped for now, as Rohan asked |
| Late week | labelled as the week of 2026-11-23 to 2026-11-27, built 2026-12-03; nothing is backdated |
| Western test material (standing preference for STEM evidence) | an original 8-bar tune in C major at 120 BPM: melody, bass, a chord pad on C Am F G C Am G C, and a kick, snare and hi-hat pattern |
| Nothing on C: (standing rule) | HyperFrames' temporary frames go to `D:/Rohan/Claude/HyperFrames/tmp` (`hfkit.py`) |
| Typeset math | none on screen: bytes in hex and numbers only; the arithmetic is in FACTCHECK |
| 4K, both aspects, native 9:16 | 3840×2160 and 2160×3840; every HyperFrames beat has its own portrait composition |
| Phone layout (Rohan's week-11 rule) | no overlapping panels or text on the phone; where the column ran past the 0.86 safe line, panels were dropped or labels shortened on the phone (B01's "my tune's first note", B02's parts key, B04's "1 byte changed" stat, B05's closing panel; B03's labels shortened; B06's cards on one line each), checked with `_kit/inkfloor.py` |
| LOGO LAW | Sequential Circuits and Roland are named on screen (B06) without their marks: the synths are drawn as plain boxes, no logo is in the toolkit, and downloading one needs Rohan's OK (FEEDBACK) |
| No recordings | no real instrument, keyboard or song is recorded or played; both sounds in B05 are maths-only instruments in `midi.py` |
| No surname | "Row-Haan" in narration, "Rohan V." on screen |
