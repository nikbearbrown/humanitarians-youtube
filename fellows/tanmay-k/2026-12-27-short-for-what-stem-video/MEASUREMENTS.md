# Measurements (run of record: `experiment/measure.py`, `experiment/results.json`)

20 facts in 5 documents (4 each), note holds 4, 200,000 trials per cell, seed 37. All checks pass (closed form against simulation, three extra seeds on the two-fact cell). **Every figure is a property of this model.**

| | Result |
|---|---|
| Note written blind, question needs 1 fact | 20% of questions answerable |
| needs 2 facts | 3.2% |
| needs 3 facts | 0.35% |
| Note doubled to 8 lines: 1 / 2 / 3 facts | 40% / 15% / 4.9% |
| Some questions far likelier (Zipf s = 0.5, 1, 2) and writer knows the odds | 37% / 58% / 89% |
| Note tailored to question 1: chance it answers question 2 | equals the chance question 2 is about the same document (0, 10%, 20%, 50%, 100%) |
| Blind note on question 2 | 20% throughout |
| Map of five labels, open labelled document first | 1.0 documents opened; 1.25 if 10% of facts are misfiled; 1.75 at 30% |

**By construction, so not findings:** a tailored note answers its own question; the map counts assume labels identify documents except where misfiled, and ignore the room the labels take in the note.

The map is extra space beside the four-line note. A note with no extra space could not hold five labels, so no claim is made that the map is free.
