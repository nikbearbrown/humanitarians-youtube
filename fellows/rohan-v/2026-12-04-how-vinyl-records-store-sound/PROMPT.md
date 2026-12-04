# PROMPT — "How Vinyl Records Store Sound"

The brief, and how each constraint was resolved.

## Constraints given

Rohan V., for the week of 30 Nov – 4 Dec: STEM explainers. He asked for a variety of topics, then for "audio related
ones too", and picked "How vinyl records store sound" (this one). This week's other explainer is in
`week-15/2026-12-04-how-passwords-are-stored`. He asked to use HyperFrames again, and to skip the slides for now.

Hours: 20 for the week (Rohan's own figure, given 2026-12-03). Built 3 Dec; the reel is dated 4 Dec, on time.

## How each constraint was resolved

| Constraint | Resolution |
|---|---|
| A STEM topic, audio-related | how a record holds sound: one long spiral groove whose wiggle is the music; stereo as two directions of the same groove (sideways for what both speakers share, up and down for the difference); why the bass is turned down and the treble up when a record is cut (the RIAA curve) and undone on playback; why the inner grooves lose detail |
| Required opening line, AI disclosure | B00, verbatim; disclosure on screen ("Narration: AI voice (Kokoro af_bella), script by Rohan V.") |
| Executable evidence | `vinyl.py` synthesises a stereo pop track, cuts it into a simulated groove (velocity recording, the RIAA cutting curve built from its three time constants, 3180 / 318 / 75 µs), measures the groove's swing with and without the bass cut and with the bass moved to one speaker, adds groove noise and plays it back with and without the RIAA round trip, and computes the spiral's geometry; every measured number in B01–B06 is the run's; B05 plays the run's two clips |
| It is a simulation, not a record | no lathe, no vinyl, no stylus; every measured number is introduced as "in my simulation", "on my test track" or "my groove"; the description says so, and B05 says aloud that the groove noise was set far louder than a real record's (3% of the music's level) |
| No person is named (fellows-repo rule) | the LP's, 45/45 stereo's and the curve's originators are not named; RIAA is named only as the organisation whose curve it is |
| HyperFrames + three.js again | B01–B06 are HyperFrames compositions with three.js stages; B00, B07, B08 stay on the channel's Remotion cards (`ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro`); three.js 0.187.0 (MIT, the version approved in week 12) is vendored in `week-15/_vendor` and ships in `hyperframes/assets/` with its licence |
| A listening clip people can actually hear | `mix_listen.py` appends 6.0 s of `flat.wav` (no curve) and then 6.0 s of `riaa.wav` (cut and played with the curve) to B05's narration, at one shared gain (−4.4 dB) so the drop in hiss is kept, in stereo at 48 kHz |
| Western test material (standing preference for STEM evidence) | an original pop loop: C–Am–F–G at 100 bpm, 9.6 s, stereo, 96 kHz; bass, kick, snare and melody in the middle, chords spread a little, hats a little right |
| Nothing on C: (standing rule) | HyperFrames' temporary frames go to `D:/Rohan/Claude/HyperFrames/tmp` (`hfkit.py`) |
| Typeset math | none on screen: numbers only; the arithmetic is in FACTCHECK |
| 4K, both aspects, native 9:16 | 3840×2160 and 2160×3840; every HyperFrames beat has its own portrait composition |
| Phone layout (Rohan's week-11 rule) | no overlapping panels or text on the phone; where B02 and B03 ran past the phone's 0.86 safe line, the labels were shortened (for example "WHAT BOTH SHARE", "AT 20 Hz", "WIDER WITHOUT IT"); B05's loud-noise card and the closing line are landscape only; checked with `_kit/inkfloor.py` (OVER: 0) |
| Drawn, not measured, where it must be | the 3D spiral has 30 turns (the simulated side has 667), groove widths are exaggerated to be seen, and B06's record turns slower than 33⅓ rpm; the description says so; every number on screen is measured |
| No recordings | no real record and no real song is played; the only audio besides the narration is the run's own two clips |
| No surname | "Row-Haan" in narration, "Rohan V." on screen |
| Slides | skipped for now (Rohan) |
