# SCRIPT — How Do You Grade an AI's Answer?

Approved narration (GATE P). Durations measured from Kokoro audio.

**B00** (9.86 s): Hi, I'm Nidhi. This video explains how AI answers get graded, and why the grader needs checking too. The voice is Bella, an AI narrator.

**B01** (9.6 s): When an AI answers a question, something has to grade it. Matching the words is cheap. But a right answer can use different words, and a wrong one can share them.

**B02** (16.68 s): The simplest grader is exact match. Lowercase both answers, drop the punctuation and words like "the", then compare. The expected answer is "University of Lyon". The model says "University of Lyon, France". Exact match marks it wrong.

**B03** (19.2 s): F1 is gentler. It counts the words the two answers share. "University of Lyon, France" shares three of its four words with the gold answer, so it scores 0.86. But "University of Paris" shares two of three, so it scores 0.67. That's partial credit for a wrong answer.

**B04** (16.21 s): So I added an AI judge. Exact matches are marked right with no model call. Otherwise a separate model sees only the question, the accepted answers and the prediction. It never sees which system wrote it. It answers: correct or incorrect.

**B05** (15.66 s): But a judge can be wrong too, so I checked it. I labeled 116 of its decisions by hand, without seeing the system. It agreed with me on 109. That's 94%, one decision below my 95% bar.

**B06** (13.55 s): What mattered is where it went wrong. It wrongly accepted about the same share for every system: 3 of 35, 2 of 28, 2 of 29. So I kept it, and I report exact match and F1 alongside.

**B07** (12.14 s): Finance answers are numbers, so they get their own rule. Parse both, and allow 0.12 to match 12%. Round to the gold answer's decimals, or allow a 1% gap.

**B08** (12.78 s): One more question: is the answer right for the right reason? My agent must back each fact with a word-for-word quote from a passage it cites. An answer that is right and backed counts as "correct and supported".

**B09** (8.47 s): Your turn. Ask Claude: give me a question where exact match, F1 and an AI judge would all disagree, and explain why.

**B10** (5.23 s): Exact match, F1, judges and citations. That's how answers get graded.
