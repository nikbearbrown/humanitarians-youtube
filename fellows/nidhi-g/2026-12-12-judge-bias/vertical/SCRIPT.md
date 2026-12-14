# SCRIPT — Why AI Judges Can Be Biased

Narration approved by Nidhi in chat (2026-12-12). Durations are Kokoro af_bella.

**B00** (12.35 s): Hi, I'm Nidhi. The voice is Bella, an AI narrator. Last time, I used an AI judge to grade my agent's answers. Today: how that judge can be wrong, in ways that have a pattern.

**B01** (10.15 s): It's tempting to think an AI judge is neutral. It has no favorite team. But researchers who tested AI judges found habits, and the habits are predictable.

**B02** (17.45 s): Here's the common setup. Give a judge model a question and two answers, and ask which is better. It's fast and cheap, and in one 2023 study the strongest judge agreed with people more than 80 percent of the time. That's about as often as people agree with each other.

**B03** (23.34 s): First habit: order. The researchers wrote two similar answers, asked for a verdict, then swapped the order and asked again. A fair judge would give the same verdict both times. Claude v1 did that less than a quarter of the time, and mostly it just picked whichever answer came first. Even the best judge, GPT-4, held steady only 65 percent of the time.

**B04** (18.79 s): Second habit: length. They took 23 answers containing numbered lists and padded each one by putting a reworded copy of the list on top. Nothing new, just longer. Two of the three judges preferred the padded version 21 times out of 23. GPT-4 was fooled only twice.

**B05** (19.07 s): Third, a judge may favor answers written by its own model. The study saw hints of this: GPT-4 and Claude v1 rated their own answers higher. But the authors say plainly that their data was too small to call it a real bias. So treat it as a risk to check, not a proven fact.

**B06** (10.6 s): Some fixes are simple. For order: ask twice, once in each order, and count a win only when both verdicts agree. The study used this rule in its own experiments.

**B07** (22.06 s): For questions with a right answer, give the judge the answer key. On math questions, judges failed 14 times out of 20 when they had to solve the problem themselves, but only 3 times out of 20 when given a reference answer. Showing a few worked examples helps too. It raised GPT-4's consistency from 65 to 77.5 percent.

**B08** (20.25 s): So how did my own judge hold up? It always saw the gold answer. It never saw which system wrote the answer, so it couldn't play favorites. I hand-labeled a sample of 116 of its decisions, and it agreed with me on 94 percent. And its mistakes were spread evenly across the systems, so they didn't tilt the comparison.

**B09** (8.04 s): Your turn. If you use an AI judge, try these three checks: swap the order, pad an answer, and hand-label a small sample.

**B10** (4.63 s): Order, length, and self-preference. That's how AI judges can be biased.
