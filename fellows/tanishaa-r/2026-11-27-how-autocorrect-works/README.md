# How Autocorrect Guesses Your Word — Tanishaa

## This week's contribution
- **Question:** how does my phone know I meant "the" when I typed "teh"?
- **Prediction:** I expected autocorrect to need something like understanding, or a very big model.
- **What I built:** a 2-minute explainer, in 16:9 and a native 9:16. The worked example (`demo/autocorrect_demo.py`) is Norvig's simple corrector:
  - try every one-edit change to the word (delete, swap, replace, insert)
  - keep the real words
  - pick the most common one

  It uses wordfreq frequencies, checked against the macOS dictionary file (22,992 words).
- **Observed result:**
  - "teh" has 182 one-edit strings. 11 of them are real words, and "the" wins (about 54,000 per million words, against 112 for "ten").
  - recieve, thier, definately and korrect were all fixed, each one edit away.
  - acress became "across", even if you meant "actress".
  - A real-word typo ("I want to by a book") passes untouched.
  - Surprise: wordfreq's web word list itself contains teh (#27,676) and recieve (#39,518), so it had to be filtered through a dictionary first.
- **Next experiment:** add a keyboard-distance score (keys next to each other) and see whether it changes any of the picks.

## Human and AI work
- **My decisions, implementation and verification:** chose the topic (autocorrect, from four STEM options), approved the script. _[Tanishaa: add what you reviewed or changed after watching.]_
- **AI tools/voices used and what they generated:**
  - Claude (Claude Code) wrote and ran the demo, drafted the script and checked it against the sources, wrote the beat sheets and `AcScenes.tsx`, and ran the build and checks.
  - Kokoro `af_bella` (a local AI voice) speaks all narration, which is disclosed in the opening.
  - faster-whisper measured when each word is spoken.
- **What I rejected or corrected:**
  - **Claude's change after the first audio:** Bella reads a misspelling as the real word ("recieve" sounds like "receive"). So those lines now describe the typo ("receive with I before E", "T, E, H"), and the screen shows the typed letters.
  - _[Tanishaa: add anything you changed.]_
- **What remains unverified or failed:**
  - Real phone keyboards are far more complex: they also learn from your typing, and their internals aren't public apart from Google's 2017 paper.
  - The dictionary file has no plurals and few modern words.
  - "by" and "buy" sound the same in the narration. The screen shows the typed word.

## Reproduce
- Brutalist commit `a99b5323fe346786c3e5991b09a5cc784a6b0da2` (2026-10-23), checked 2026-12-12. The new scenes `AcScenes.tsx` (which reuses ShzRows from `ShzScenes.tsx`) and their Root.tsx entries are local additions. The demo needs `pip install wordfreq` in the brutalist env.
- **Landscape steps:**
  1. `python demo/autocorrect_demo.py`
  2. `python3 build_sheet.py`
  3. `generate_audio_kokoro.py`
  4. `python word_times.py`
  5. `python3 build_sheet.py` (again, with the measured word times)
  6. `remotion_scenes.py`
  7. `python add_bug.py B00`
  8. `./art final`
- **Vertical steps:**
  1. `./art vertical`
  2. In the vertical beat sheet: set B11 to `LbTakeaway916`, give B06 `footShort: ""`, and set the B13 title to "How Autocorrect Works"
  3. render
  4. `add_bug.py --dir vertical B00`
  5. `./art final vertical --height 3840`
- Media (MP4/MP3) is on Drive, not GitHub.

## Watch and review
| Version | File | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape | `how-autocorrect-works.mp4` | 3840×2160 | 2:08.5 | `04c13f9cb721a4d7021e5e6898d80373594a79642d23f5136cc0d70a035b7836` |
| Vertical | `vertical/how-autocorrect-works-vertical.mp4` | 2160×3840 | 2:08.5 | `02c6516c89b5a5a26fd5788e23f54a41b5381fdb2d3802864dbad77fe74546ef` |

- Review status: pending
- YouTube 4K check: pending
- Publication decision: pending
