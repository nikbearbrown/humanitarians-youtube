# FACTCHECK — Why AI Judges Can Be Biased

Primary source: Zheng et al. 2023, "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", arXiv 2306.05685 (read from the arXiv HTML, v4).

| Beat | Claim on screen / in narration | Source | Check |
|---|---|---|---|
| B02 | Strongest judge agreed with people over 80% of the time, about the same as people with each other | Abstract: "over 80% agreement, the same level of agreement between humans"; §4.2: GPT-4 vs human 85%, human vs human 81% (setup S2) | ✓ |
| B03 | Same verdict after swapping: Claude v1 23.8%, GPT-3.5 46.2%, GPT-4 65.0% | Table 2, default prompt | ✓ |
| B03 | Claude v1 picked the first answer 75% of the time | Table 2, "Biased toward first" 75.0% | ✓ |
| B04 | 23 answers with numbered lists; reworded copy of the list put on top | §3.3 repetitive-list attack | ✓ |
| B04 | Fooled 21 of 23 (Claude v1, GPT-3.5), 2 of 23 (GPT-4) | Table 3: 91.3%, 91.3%, 8.7% (21/23 = 91.3%, 2/23 = 8.7%) | ✓ |
| B05 | Hints of self-preference; authors say data too small to call it a bias | §3.3: GPT-4 +10%, Claude-v1 +25% win rate on own answers; "our study cannot determine whether the models exhibit a self-enhancement bias" | ✓ (hedged as in source) |
| B06 | Ask in both orders; win only if both agree; the study used this rule | §3.4 conservative approach | ✓ |
| B07 | Math questions: 14 of 20 failures without answer key, 3 of 20 with reference | Table 4 (10 questions, both orders = 20) | ✓ |
| B07 | Few-shot raised GPT-4 consistency 65% to 77.5% | §3.4 text | ✓ |
| B08 | Judge sees gold answer; never sees which system | agentic-repl-v2 RESEARCH_PLAN §7.1 (as in grade-answers) | ✓ |
| B08 | Sample of 116 checked by hand, 94% agree | RESEARCH_PLAN §14: 109/116 = 94.0% | ✓ |
| B08 | Mistakes spread evenly: 3/35, 2/28, 2/29 | RESEARCH_PLAN §14 (agent, retrieval, memory) | ✓ |

Notes
- Models tested in the study are from 2023 (GPT-4, GPT-3.5, Claude v1); narration says "one 2023 study".
- Not used: CoT result (6/20) and other judges' few-shot numbers (read only from a summary of appendix Table 13).
- B10 outro line ("Order, length, and self-preference. That's how AI judges can be biased.") was added at build time; it was not in the approved script.
