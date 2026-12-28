# SCRIPT — Did My Agent Work?

Approved narration (GATE P). Durations measured from Kokoro audio. B06 first sentence corrected for accuracy (see FACTCHECK).

**B00** (9.88 s): Hi, I'm Nidhi. This video shares the results of my document-search agent, including a finance surprise. The voice is Bella, an AI narrator.

**B01** (9.39 s): Last time, I showed how my agent works. This time, the results. Each test was run once, on questions it had never seen, with no second tries.

**B02** (21.23 s): First, the setup. The agent was frozen before testing. Every system used the same model, the same keyword index and the same grading. I compared four systems. IRCoT, which alternates search and reasoning. Plain retrieval, which grabs passages and answers. Memory, which answers with no documents. And my agent.

**B03** (15.79 s): On MuSiQue, a thousand multi-step questions, the agent scored 74.5%. IRCoT scored 66, retrieval 56, and memory 44. That's 8.5 points over the strongest baseline.

**B04** (11.46 s): Could the model just remember these answers? So I kept only the questions it gets wrong with no documents: 558 of them. There, the gap grows to 11.5 points.

**B05** (17.34 s): On HotpotQA, the agent scored 91.5 against retrieval's 87.8, and 75 to 66 on the clean subset. On LV-Eval, a very hard set, it was 13.7 against 12.1. That's no real difference.

**B06** (12.46 s): The gap is much bigger on harder questions. On four-step questions, the agent got 96 of 166 right. IRCoT got 75, and retrieval 59.

**B07** (20.16 s): The agent also backs its answers. On MuSiQue it gave 547 answers that were correct and supported, against 326 for IRCoT and 137 for retrieval. One caveat: answers given when it runs out of steps skip the check. That was 322 of a thousand.

**B08** (11.22 s): Did tuning overfit? 73.5% on untouched tuning questions, 75 on the held-out half, 74.5 on the test. No sign of it.

**B09** (7.59 s): It's not free. About nine-tenths of a cent per question. That's three times IRCoT and eight times plain retrieval.

**B10** (21.78 s): Then finance reports. On DocFinQA, version 1 tied plain retrieval: 58.9 against 58.5. It was tuned only on MuSiQue. My rule that changes must help finance too wasn't applied. An audit showed why: it searched for the question's wording instead of the table's items, and ran out of steps.

**B11** (21.85 s): Version 2 adds a short guide for number questions, and a reminder at half the step limit. It was tuned on 50 validation questions and confirmed on 200 more. Then it was tested once: 62.1%, 3.7 points over retrieval. But version 2 wasn't run on MuSiQue, so version 1 stays the default.

**B12** (9.81 s): Still to do: an embedding-search baseline, a comparison with a plain recursive language model, a second run with another seed, and a check on a second model.

**B13** (8.58 s): Your turn. Ask Claude: my agent beats a baseline by 3.7 points on one test. What would you check before believing it?

**B14** (3.93 s): Results, caveats, and what's next. That's where my agent stands.
