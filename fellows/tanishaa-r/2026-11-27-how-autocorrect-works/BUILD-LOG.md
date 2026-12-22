# BUILD-LOG — How Autocorrect Guesses Your Word

**2026-12-12** (for the week of 2026-11-27)

**Topic and demo**
- Topic chosen by Tanishaa (autocorrect and Shazam, from four STEM options).
- Demo first: `demo/autocorrect_demo.py` writes `demo/autocorrect_output.json`. It needed `pip install wordfreq` in the brutalist env (wordfreq 3.1.1).
- First run: wordfreq's top 50,000 web list contained the typos themselves (teh, recieve, thier, wierd, definately, ther), so nothing got corrected.
- Fix: keep only words also in `/usr/share/dict/words`. That leaves 22,992 words.
- Final results:
  - "teh": 182 one-edit strings, 11 of them real, and "the" wins (53,700 vs 112 per million)
  - recieve, thier, definately and korrect were all fixed, each one edit away
  - acress became across (actress came third); ther became the
  - "I want to by a book" passes

**Sources**
- Norvig checked on norvig.com: deletes, transposes, replaces, inserts; 54n+25; frequency ranking. "acress" is not in Norvig, so the video doesn't credit him for it.
- Ouyang et al. 2017 (Gboard) checked against the PDF text: a spatial model of the keys plus combined spatial and language model scores.

**Audio**
- Script v1 approved in chat ("Yes, build both").
- First audio: Bella read the misspellings as real words. faster-whisper heard "Tay", "receive became receive", "fear", "definitively", "Acres became a cross".
- Fix: B02, B03, B06, B07 and B08 were reworded to describe each typo ("T, E, H", "receive with I before E", "actress, missing its T") and regenerated.
- Whisper added a phantom "Yes." at the end of B02 and repeated B08's last sentence at 9.9 s. Neither is in the audio; the cues use the first occurrence.
- Kokoro `af_bella`, speed 0.95, 14 beats, $0.00.

**Landscape build**
- New scenes in `runtime/remotion/src/AcScenes.tsx`: AcHook, AcCheck, AcEdits, AcCloud, AcBars, AcWebList, AcSentence, AcKeys, each with a 916 version. Folder "HowAutocorrectWorks".
- Result rows reuse ShzRows. Also reused: ClaudeComposerAsk, GpsTakeaway, LbTakeaway916, MjYourTurn, HaiTitleOutro.
- Landscape GATE T:
  - B08: the strike-through cut x-height letters in half, so typos now get a wavy underline.
  - B07: a two-line footnote became one line.
  - B09: the sentence was still faint at the checker's midpoint sample, so the heading is now ink.
- Landscape GATE V: B07 and B10 were low-contrast because of the pale-pink fills. They now use a terracotta border or bar.
- Final landscape: GATE T PASS, GATE V 0 BLOCKER / 0 MAJOR (28 frames), 14/14 slots, 128.5 s.
- My review, one frame every 4 s: items appear in order, and teh → the lands on "changes it".
- SHA-256 (landscape): `04c13f9cb721a4d7021e5e6898d80373594a79642d23f5136cc0d70a035b7836`

**Vertical**
- B11 changed to LbTakeaway916.
- The B13 title is "How Autocorrect Works", because one long word crosses the portrait edges (same as Compression).
- B06 gets `footShort: ""`.
- B02's rule reads "on the list: leave it alone", because the arrow measured below the portrait floor.
- Portrait arrows in the edit cards were enlarged, and the ShzRows portrait rows have no arrow.
- Portrait GATE T: the edit-card names and the list words were enlarged. The edit-card arrow is now drawn as a shape (the text arrow measured 57 px, below the 72 px floor). The cards use `minmax(0, 1fr)` so the mono line can't push the grid past the right edge.
- Portrait GATE V: the B10 keyboard crossed the right safe edge, so the keys were narrowed (86 px).
- Final vertical: GATE T PASS, GATE V 0 BLOCKER / 0 MAJOR (28 frames), 14/14 slots, 128.5 s.
- My review, one frame every 4 s: all beats are in order.
- Re-running `./art vertical` overwrites the hand edits in `vertical/beat_sheet.json`: B11 pattern, B06 footShort, B02 rule text, B13 title.
- SHA-256 (vertical): `02c6516c89b5a5a26fd5788e23f54a41b5381fdb2d3802864dbad77fe74546ef`
