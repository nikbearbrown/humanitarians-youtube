# Frictional log — Dropout, Training With Missing Pieces

## 2026-12-06 — from topic to a gated 4K master

- **Drive:** https://drive.google.com/drive/folders/1Ne1QYLsgF9siv0El9qsvbvSiFzPDqNR1

**What I was working on.** The second of this week's two STEM AI videos: dropout, the regularizer that switches neurons off during training. I picked the topic from Claude's suggestions and asked for the series format, the greeting "Hello", and no footer or bottom strip. Claude Code built it with the brutalist.art toolkit; I approved the narration before any audio was recorded.

**What I tried, and what I expected.**

- I expected a small network trained with and without dropout to show the benefit clearly, on any setup.
- I expected the fixes found on the Cross-Entropy film (fonts, verdict length) to carry straight over.

**Where it resisted, and what I did next.**

- **The first setup showed no benefit.** After 3,000 training steps the plain network had not yet memorized its 20 points, and dropout tied. Trained to convergence, dropout cut the median test error by about a third and won on 7 of 10 datasets. Both runs are recorded, and the film says it lost on 3 of 10.
- **The demo's "thinned networks" were not real networks.** A fresh mask was drawn for every input point, which showed up as jagged curves in the preview. With one shared mask per network the gap figure moved from 0.036 to 0.033, so one spoken number changed and that beat was re-recorded.
- **The verdict wording changed after I approved it.** The recap lines were lengthened before render so the card would pass the fill check, as on the Cross-Entropy film, and that beat was re-recorded.
- **The 4K checks found layout edges.** Two labels and an axis sat just past the safe edge, and data dots cut by the curves drawn over them read as small text. Each was fixed at its cause; no check was waived.

**What Claude contributed, and what I did with it.**

- **Script and evidence:** Claude wrote the narration (673 words) and `demo/dropout_demo.py`, a hand-written NumPy network trained 60 times, and checked every number against it. I approved the narration ("Approve both").
- **Build:** audio (203.6 s), Whisper check, alignment, six Manim scenes, previews, four 4K runs, and hand QC of every beat. Final checks: GATE V clean, GATE T PASS, no bottom strip in 102 samples, −24.73 LUFS.
- Accepted:
    - **The narration as drafted**, then the two later changes: the B06 number (0.033) and the longer verdict lines.
    - **Reporting medians over ten datasets**, with the losses shown, instead of one convenient example.
- Rejected: none recorded.

**What I understand now, and what I still do not.**

- Understood:
    - Dropout trades a higher training error (0.0063 → 0.012 on the example) for a lower test error (0.58 → 0.083).
    - Kept outputs are divided by 1 − p so each neuron's average stays the same; at test time there is no mask and no division.
    - The full network approximates the average of its thinned networks: 0.033 away, against 0.14 for a single thinned network.
    - The rate matters less than expected between 0.1 and 0.7; at 0.9 the network underfits.
- Not understood / not verified:
    - Whisper hears "thinned" as "thin" before "network"; no human listen is recorded.
    - The averaged thinned networks scored better on test than the full network (0.065 vs 0.083) on the example dataset; the film does not claim either way.
    - The film is not published, and the Drive link is not added yet.

## 2026-12-06 — update: Drive link added

- The 4K master is now in the Drive folder linked at the top of this log, so the "Drive link is not added yet" note above is resolved. The film is still not published on YouTube.
