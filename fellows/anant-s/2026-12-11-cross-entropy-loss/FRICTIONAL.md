# Frictional log — Cross-Entropy Loss, How a Model Gets Graded

## 2026-12-06 — from topic to a gated 4K master

- **Drive:** https://drive.google.com/drive/folders/1Ne1QYLsgF9siv0El9qsvbvSiFzPDqNR1

**What I was working on.** The first of this week's two STEM AI videos: cross-entropy loss, the number a classifier is trained to shrink. I picked the topic from Claude's suggestions and asked for the same ai-explainer format as the rest of the series, the greeting "Hello", and no footer or bottom strip. Claude Code built it with the brutalist.art toolkit; I approved the narration before any audio was recorded.

**What I tried, and what I expected.**

- I expected one worked question (three next words, one right answer) to carry the whole idea, with every number coming from a script that was actually run.
- I expected the earlier films' layouts and fonts to carry over, so the 4K run would pass on the first try.

**Where it resisted, and what I did next.**

- **Two spoken figures were wrong in the draft.** The guard in `make_sheet.py` stopped the build: "about twenty-five times" was really 25.5, and "seventy-seven thousand" was really 76,389. Both were corrected before I approved the narration.
- **The fonts had changed on the machine.** Manim and Remotion were rendering a sans and Georgia instead of EB Garamond, because Windows no longer listed the per-user fonts. Claude registered the fonts inside `scenes.py`, loaded the installed font files into the Windows session, and deleted the stale renders.
- **The first 4K run failed three checks.** The summary line ran past the safe edge, the verdict card filled only 28–32% of the frame, and one B07 label was 1 px under the minimum. A second run left two near-misses: 53% fill on B01 and scatter markers read as small text. Each was fixed at its cause; no check was waived.
- **The verdict wording changed after I approved it.** The six recap lines were too short to fill the card, so they were lengthened and that beat was re-recorded. The meaning is the same; the new lines are in `BUILD-LOG.md`.

**What Claude contributed, and what I did with it.**

- **Script and evidence:** Claude wrote the narration (635 words) and `demo/ce_demo.py`, and checked every number against it. I approved the narration ("Approve both", for this film and the dropout film).
- **Build:** audio (193.8 s), Whisper check, alignment, six Manim scenes, previews checked at 50% and 85%, three 4K runs, and hand QC of every beat. Final checks: GATE V clean, GATE T PASS, no bottom strip in 97 samples, −24.77 LUFS.
- Accepted:
    - **The narration as drafted**, with the two corrected figures.
    - **The longer verdict lines**, to pass the fill check without a waiver.
- Rejected: none recorded.

**What I understand now, and what I still do not.**

- Understood:
    - Cross-entropy charges −ln p on the probability given to the right answer: 0.105 at p = 0.9, 4.605 at p = 0.01.
    - A model that knows nothing scores ln 3 = 1.099 on three choices, and that is exactly where the training run starts.
    - Paired with softmax, the slope is just p − y, so a confidently wrong model still gets a strong push; squared error's push collapses to 0.039.
    - The same harshness lets one wrong label (loss 11.2) outweigh 181 typical points.
- Not understood / not verified:
    - Whisper base heard "Hedging" as "heaging"; the larger model heard it correctly. No human listen is recorded.
    - The locked outro card wraps the long title onto two lines; accepted, as on earlier films.
    - The film is not published, and the Drive link is not added yet.

## 2026-12-06 — update: Drive link added

- The 4K master is now in the Drive folder linked at the top of this log, so the "Drive link is not added yet" note above is resolved. The film is still not published on YouTube.
