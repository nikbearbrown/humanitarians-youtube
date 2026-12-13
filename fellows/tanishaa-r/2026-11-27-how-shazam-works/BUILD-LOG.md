# BUILD-LOG — How Shazam Finds a Song

**2026-12-12** (for the week of 2026-11-27)

**Topic and demo**
- Topic chosen by Tanishaa (Shazam and autocorrect, from four STEM options: Shazam, autocorrect, noise-cancelling, the HTTPS padlock).
- Demo first: `demo/fingerprint_demo.py` writes `demo/fingerprint_output.json`.
- First try: the four tunes shared one key, tempo and timbre, so their codes collided, and the clean clip matched the wrong song.
- Fix: each tune got its own key, tempo and timbre.
- Second try: a fixed percentile threshold let noise peaks flood the noisy clips. Fix: keep the strongest 8 peaks per second instead.
- Final results:
  - clean clip: 119 vs 3
  - SNR 0 dB: 38 vs 4
  - SNR −6 dB: 26 vs 1
  - tune not in the database: 2 hits, no match
  - cover (3 semitones up, faster): 4 hits, no match
- Ode to Joy repeats its first half, so its hits split into two offsets 5.76 s apart. The video doesn't claim a position in the song.

**Sources**
- Wang 2003 was checked against the PDF text: constellation maps, peak pairs with the time difference, the diagonal and offset histogram, noise resistance, "not expected to generalize to live recordings".
- Apple completed its purchase of Shazam on 2018-09-24 (Apple Newsroom).
- Script fix: B03 says "Shazam's own paper" instead of "Shazam's inventor".

**Audio and landscape build**
- Script v1 approved in chat ("Yes, build both").
- Audio: Kokoro `af_bella`, speed 0.95, 13 beats, 131.4 s, $0.00. faster-whisper writes numbers as digits ("119"), so the cues use those forms.
- New scenes in `runtime/remotion/src/ShzScenes.tsx`: ShzHook, ShzSpectro, ShzPair, ShzMatch, ShzRows, each with a 916 version. Folder "HowShazamWorks"; the picture is in `public/shazam/`. The Apple logo was copied to `public/logos/apple/`.
- Reused: ClaudeComposerAsk, GpsTakeaway, LbTakeaway916, MjYourTurn, HaiTitleOutro.
- Bugs fixed:
  - Remotion doesn't apply zod defaults to input props, so every component now parses its props.
  - `key` is reserved by React (affected AcKeys).
- Landscape GATE T: B02, B03 and B05 failed min-size because the "→" arrows on the axis labels were tiny runs. Arrows removed and labels enlarged.
- Landscape GATE V:
  - B01: the sound rings crossed the left safe edge, so they now expand less.
  - B06: the caption crossed the bottom safe edge, so it moved up.
- Final landscape: GATE T PASS, GATE V 0 BLOCKER / 0 MAJOR (26 frames), 13/13 slots, 131.7 s. The HaiTitleOutro skin-lint note is expected, as in earlier HAI videos.
- My review, one frame every 4 s: items appear in order on Bella's words.
- SHA-256 (landscape): `0303b597d6864c8a4349af92eb66a3d2a5476a5ab10adebb0ea37f0a0ae7dca8`

**Vertical**
- B10 changed to LbTakeaway916. B07 gets `footShort: ""`, because a 4-row portrait list leaves no room for the footnote.
- Portrait GATE T:
  - The "→" in the result rows measured below the 72 px floor, so the portrait rows use an indent instead.
  - B02's spectrogram picture is declared as image content with `qc.typography_regions`.
- The type checker rejected the first region format: each region needs `{label, box}`.
- Final vertical: GATE T PASS, GATE V 0 BLOCKER / 0 MAJOR (26 frames), 13/13 slots, 131.7 s.
- My review, one frame every 4 s: all beats are in order.
- Re-running `./art vertical` overwrites the hand edits in `vertical/beat_sheet.json`: B10 pattern, B07 footShort, B02 qc regions.
- SHA-256 (vertical): `2c91197039d0581793b6cebcf8e9799a11e3b9b6315957407fc530931bba3a18`
