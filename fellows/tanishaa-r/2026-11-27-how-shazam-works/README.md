# How Shazam Finds a Song — Tanishaa

## This week's contribution
- **Question:** how does an app name a song from a few seconds of sound in a noisy room?
- **Prediction:** I expected it to need a clean recording, and noise to break it quickly.
- **What I built:** a 2-minute explainer, in 16:9 and a native 9:16. The worked example (`demo/fingerprint_demo.py`) is a tiny working fingerprinter in the style of Wang's 2003 paper. It does four things:
  - makes a spectrogram
  - keeps the strongest 8 peaks each second
  - hashes pairs of peaks as (first pitch, second pitch, time between)
  - votes by time offset

  It runs over four public-domain tunes synthesized in code.
- **Observed result:** a 4-second clip of Ode to Joy got 119 lined-up hits, against 3 for the next song.
  - With white noise as loud as the music: 38 to 4.
  - With noise louder than the music (−6 dB): 26 to 1.
  - A tune not in the database (Mary Had a Little Lamb): 2 hits, so "no match".
  - The same tune played 3 semitones higher and faster: 4 hits, also "no match". So it matches one recording, not one song.
- **Next experiment:** fingerprint a real recorded song from the Lyrical Literacy project and test it against a phone recording made in a noisy room.

## Human and AI work
- **My decisions, implementation and verification:** chose the topic (Shazam, from four STEM options), approved the script. _[Tanishaa: add what you reviewed or changed after watching.]_
- **AI tools/voices used and what they generated:**
  - Claude (Claude Code) wrote and ran the demo, drafted the script and checked it against the sources, wrote the beat sheets and `ShzScenes.tsx`, and ran the build and checks.
  - Kokoro `af_bella` (a local AI voice) speaks all narration, which is disclosed in the opening.
  - faster-whisper measured when each word is spoken.
- **What I rejected or corrected:**
  - **Claude's changes after the source check:**
    - B03 now says "Shazam's own paper" instead of "Shazam's inventor", because no source calls Wang the inventor.
    - "Shazam" is shown with the Apple mark, because there's no Shazam logo in the toolkit.
  - _[Tanishaa: add anything you changed.]_
- **What remains unverified or failed:**
  - The tunes are synthesized, not real recordings, and real Shazam is far bigger.
  - Ode to Joy repeats its first half, so its hits form two lines, and the video doesn't say where in the song the clip came from.
  - The match rule (at least 10 lined-up hits, and 3× the runner-up) is mine, not Shazam's.

## Reproduce
- Brutalist commit `a99b5323fe346786c3e5991b09a5cc784a6b0da2` (2026-10-23), checked 2026-12-12. The new scenes `ShzScenes.tsx` and their Root.tsx entries are local additions.
- **Landscape steps:**
  1. `python demo/fingerprint_demo.py`, then copy `clip_spectrogram.png` to `runtime/remotion/public/shazam/`
  2. `python3 build_sheet.py`
  3. `generate_audio_kokoro.py`
  4. `python word_times.py`
  5. `python3 build_sheet.py` (again, with the measured word times)
  6. `remotion_scenes.py`
  7. `python add_bug.py B00`
  8. `./art final`
- **Vertical steps:**
  1. `./art vertical`
  2. In the vertical beat sheet: set B10 to `LbTakeaway916`, and give B07 `footShort: ""`
  3. render
  4. `add_bug.py --dir vertical B00`
  5. `./art final vertical --height 3840`
- Media (MP4/MP3) is on Drive, not GitHub.

## Watch and review
| Version | File | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape | `how-shazam-works.mp4` | 3840×2160 | 2:11.7 | `0303b597d6864c8a4349af92eb66a3d2a5476a5ab10adebb0ea37f0a0ae7dca8` |
| Vertical | `vertical/how-shazam-works-vertical.mp4` | 2160×3840 | 2:11.7 | `2c91197039d0581793b6cebcf8e9799a11e3b9b6315957407fc530931bba3a18` |

- Review status: pending
- YouTube 4K check: pending
- Publication decision: pending
