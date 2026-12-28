# Hours Log — Nidhi Grover

**Fellow:** Nidhi Grover<br>
**Project:** Iacon Autonomics (RL Environment project)<br>
**Agreement:** 2026-09-14 – 2026-10-31<br>
**Project managers:** Dhruv Patel, Shilpa

Weekly record of hours and tasks. Hours are split into **Video** (making STEM/AI and progress videos with Brutalist, including Brutalist setup) and **Research** (research and project work, including meetings).

**Projects:**
- Multi-hop RAG / agentic search: [nidhi-humanitarians/agentic-repl](https://github.com/nidhi-humanitarians/agentic-repl)
- Myelin (LLM habit compiler): [nidhi-humanitarians/myelin](https://github.com/nidhi-humanitarians/myelin)

---

## Summary

| Week | Dates | Hours | Video | Research | Status |
|---|---|---|---|---|---|
| 0 | 2026-09-14 – 09-22 | — | — | — | Agreement signing period; no work |
| 1 | 2026-09-23 – 09-29 | 5 | 0 | 5 | Below 20 h |
| 2 | 2026-09-30 – 10-06 | 20 | 14 | 6 | |
| 3 | 2026-10-07 – 10-13 | 20.2 | 10.2 | 10 | |
| 4 | 2026-10-14 – 10-20 | 20 | 10 | 10 | |
| 5 | 2026-10-21 – 10-27 | 20 | 10 | 10 | |
| 6 | 2026-10-28 – 11-03 | 20 | 5 | 15 | Very limited access to Claude; could not generate Brutalist videos. |
| 7 | 2026-11-04 – 11-10 | 20 | 5 | 15 | Very limited access to Claude; could not generate Brutalist videos. |
| 8 | 2026-11-11 – 11-17 | 20 | 5 | 15 | Very limited access to Claude; could not generate Brutalist videos. |
| 9 | 2026-11-18 – 11-24 | 20 | 10 | 10 | Videos completed late (2026-12-06) |
| 10 | 2026-11-25 – 12-01 | 20 | 10 | 10 | Videos completed late (2026-12-06) |
| 11 | 2026-12-02 – 12-08 | 20 | 10 | 10 | |
| 12 | 2026-12-09 – 12-15 | 17 | 10 | 7 | |
| **Total** | | **222.2** | **99.2** | **123** | |

---

## Week 0: 2026-09-14 to 2026-09-22

**Hours:** — (no work)

- Initial 8-day period for signing the agreement.
- Fully signed agreement received on 2026-09-22 at 21:15. No work was done before the signed agreement was in hand.

## Week 1: 2026-09-23 to 2026-09-29

**Hours:** 5 · Video 0 · Research 5

- Introduced myself on the Humanitarians AI Discord.
- Assigned to the initial project: the Kaggle Gemma Hackathon (post-training Gemma as a developer agent).
- Preliminary research on RLVR (reinforcement learning with verifiable rewards) and GPU acceleration.

**Note:** Below 20 hours. This was the first week after the agreement was signed, spent on onboarding and project assignment.

## Week 2: 2026-09-30 to 2026-10-06

**Hours:** 20 · Video 14 · Research 6

- Two failed Brutalist setup attempts, about 7 hours each. Evidence: test reels that failed at the review stage on 2026-10-02: [binary-search-test](2026-10-02-binary-search-test/) · [ribosomes-read-mrna](2026-10-02-claude-liam-ribosomes-read-mrna/)
- Further research on post-training, QLoRA, and GPU-based acceleration for the Gemma Hackathon project.

**Note:** The Gemma Hackathon project was dropped on 2026-10-06 because of differing competency expectations from the project managers.

## Week 3: 2026-10-07 to 2026-10-13

**Hours:** 20.2 · Video 10.2 · Research 10

- Watched the detailed Brutalist setup guide; completed a working Brutalist install.
- Created my first successful Brutalist video: [Brutalist, Installed.](2026-10-12-brutalist-installed/) (progress video)
- Set up the initial Git repository for the multi-hop RAG problem ([agentic-repl](https://github.com/nidhi-humanitarians/agentic-repl)) and debugged evident issues locally.
- Researched evaluation metrics and benchmarks to use.

## Week 4: 2026-10-14 to 2026-10-20

**Hours:** 20 · Video 10 · Research 10

- Created and reviewed 2 Brutalist videos with iterative changes: [Search, Don't Read.](2026-10-20-search-dont-read/) (progress video) and the first version of [Multi-Hop Search](2026-10-22-multi-hop-search/) (STEM/AI video, completed in Week 5).
- Attended a group meeting.
- Continued testing and debugging the multi-hop RAG agent ([agentic-repl](https://github.com/nidhi-humanitarians/agentic-repl)) on BABILong multi-hop questions over long documents. Tried connecting to the Pi agent directly after discovering an error, then decided to keep it local for testing.
- Received a new problem assignment: Myelin, an LLM habit compiler ([myelin](https://github.com/nidhi-humanitarians/myelin)). Conducted preliminary research, including RLCD (reinforcement learning for calibrated decisions) for calibrating when a compiled habit should answer "unsure".

## Week 5: 2026-10-21 to 2026-10-27

**Hours:** 20 · Video 10 · Research 10

- Created the backdated Week 3 STEM/AI video: [Stuff It or Search It?](2026-10-22-stuff-or-search/)
- Created the Week 5 progress video: [Myelin: Teaching Agents Habits](2026-10-24-myelin-habits/)
- Created the Week 5 STEM/AI concept video: [Checking AI-Written Code](2026-10-27-sandbox-checks/)
- Decided on and explored the tau-bench dataset for Myelin: agent traces from GPT-4o and Claude 3.5 Sonnet in the airline and retail domains, analyzed for frequently repeated decisions.
- Completed the initial research and [technical specification](https://github.com/nidhi-humanitarians/myelin/blob/main/docs/DESIGN_SPECIFICATION.md) for Myelin, and scaffolded the repository ([myelin](https://github.com/nidhi-humanitarians/myelin)).
- Wrote initial unit tests: trace mining and clustering on the tau-bench airline traces (including the chronological train/test split), the code-safety validator that blocks banned modules, and two example compiled habits (correct extraction, and "unsure" on ambiguous input).
- Attended a group meeting.

## Week 6: 2026-10-28 to 2026-11-03

**Hours:** 20 · Video 5 · Research 15

- **First agent on BABILong:** ran the first version of the agent on 100 BABILong books, each about 2,500 pages long. It scored 79% and took about 26 seconds per question. I sorted the 21 failures into types: 15 were on the two multi-step tracking tasks (QA2 and QA3), where the agent had to follow an object or person across several facts and usually ran out of turns before it finished.
- **Evaluator change and wider testing:** after I changed the evaluator, scores rose to 91% on the same 100 books, 95% on a second phase and 93% on a combined set of 200 books, even though the agent itself had barely changed.
  - Also ran LongBench v2, a harder multiple-choice benchmark: 55.3% on all 503 questions, then 60% on a 50-question rerun.
  - A domain-agnostic prompt, which removed hints specific to BABILong, scored 88% on 200 books.

## Week 7: 2026-11-04 to 2026-11-10

**Hours:** 20 · Video 5 · Research 15

- **Minimal prompt:** a stripped-down prompt with almost no guidance still scored 91% on 200 books, about the same as the detailed prompts.
- **First sign of a problem:** large prompt changes made almost no difference to the score, and the multi-step tracking tasks that had caused most failures had not clearly improved. This suggested that the high numbers came from how answers were graded, not from the agent getting better.

## Week 8: 2026-11-11 to 2026-11-17

**Hours:** 20 · Video 5 · Research 15

- **Audit confirmed the scores were inflated:** the evaluator marked an answer correct if the expected word appeared anywhere in it, so an answer that listed every possible location passed even when it was wrong. BABILong also turned out to test mainly whether a fact can be found in a long text, not whether several facts can be combined, so it was a poor test of multi-step reasoning.
- **Restart on established benchmarks:** decided to start again on standard multi-step question sets: MuSiQue (Wikipedia questions that need two to four connected facts), HotpotQA, LV-Eval (very long documents) and DocFinQA (questions over long financial reports).
- **Ground rules set before any results:**
  - automatic checks that no question appears in both the tuning and test data;
  - test sets kept sealed and run once per system;
  - a "clean subset" of questions that the model gets wrong from memory alone, to make sure the gains come from reading the documents.

## Week 9: 2026-11-18 to 2026-11-24

**Hours:** 20 · Video 10 · Research 10

- **Plan and full system build:** finalised the research plan and built the system. A DeepSeek model writes Python code in a persistent session (a REPL) to search, read and take notes over the document collection, with a 15-step limit and a sandbox around the code.
  - Citation check: a second step lists the facts each answer relies on, with word-for-word quotes, and code verifies that each quote really appears in the cited passage.
  - Grading: answers that are not exact matches are graded by a separate model (GLM-5.3 Flash), which I later checked against my own hand labels.
  - Baselines: single-pass retrieval and a no-documents "memory" system, all using the same model and the same BM25 search index.
- **Tuning rules and freeze:** tuned only on validation questions. Each prompt or code change was kept or reverted by rules written down in advance, to avoid tuning toward noise. I then froze the agent. On 11/24 I decided to finish the project and report honest numbers instead of adding many more baselines.
- Videos for this week, completed late on 2026-12-06: [Recursive Language Models](2026-12-05-rlm-repl/) (STEM/AI) and [When the Score Lies](2026-12-05-agent-rework/) (progress)

## Week 10: 2026-11-25 to 2026-12-01

**Hours:** 20 · Video 10 · Research 10

- **Progress report and evaluation plan:** sent a progress summary on 11/26 and fixed the final order of work: confirm on tuning questions, validate on 700 held-out questions, then run each sealed test set exactly once per system. Statistics were fixed in advance too: paired bootstrap confidence intervals (10,000 resamples) and an exact McNemar test.
- **Choosing the main comparison:** prepared an embedding-based retrieval baseline, then dropped it in favour of IRCoT, a published method that alternates reasoning and retrieval step by step. IRCoT is the more meaningful competitor for a multi-step agent, and it was run with the same model and the same search index so that only the method differed.
- Videos for this week, completed late on 2026-12-06: [How Keyword Search Works](2026-12-06-bm25-search/) (STEM/AI) and [Inside My Agent](2026-12-06-inside-agent/) (progress)

## Week 11: 2026-12-02 to 2026-12-08

**Hours:** 20 · Video 10 · Research 10

- **Validation and sealed test results:**
  - Confirmation on tuning questions: 73.5% (147 of 200).
  - Held-out validation: 75.0% (525 of 700) against 56.6% for retrieval and 43.3% for memory alone, so the agent was not overfitted to the tuning questions. My hand labels agreed with the automatic grader on 109 of 116 answers (94%).
  - MuSiQue (1,000 sealed questions):
    - Accuracy: agent 74.5%, IRCoT 66.0%, retrieval 56.2%, memory 44.2%.
    - Answers both correct and backed by verified quotes: 547 for the agent against 326 for IRCoT (68% more).
    - Clean subset (558 questions): 59.7% for the agent against 48.2% for IRCoT.
  - HotpotQA: 91.5% against 87.8% for retrieval.
  - LV-Eval: 17 against 15 correct, not a significant difference (p = 0.69).
- **DocFinQA:** on 922 sealed questions, the frozen agent scored 58.9%, about the same as retrieval at 58.5%. An audit of validation errors showed problems with how number questions were answered. A general fix, released as an opt-in version 2 so that version 1 stayed frozen, raised the sealed score to 62.1%.
- **Write-up:** documented the results, limitations and 8 departures from the original plan in the README and research plan. All 208 automated tests pass, and the code is on GitHub ([agentic-repl](https://github.com/nidhi-humanitarians/agentic-repl)).
- **Demo:** built a demo web page that replays real examples step by step in plain language, with the evidence highlighted, and also answers new questions live.
- Created the Week 11 videos: [How Do You Grade an AI's Answer?](2026-12-06-grade-answers/) (STEM/AI) and [Did My Agent Work?](2026-12-06-agent-results/) (progress)

## Week 12: 2026-12-09 to 2026-12-15

**Hours:** 17 · Video 10 · Research 7

- **New direction (Myelin to tracemine):** moved from Myelin, which compiled agent habits into code (it needed 50+ repeats and 98% agreement, and had only 2 habits), to tracemine, which discovers agent workflows from their logs.
- **Built tracemine to be hard to fool ourselves with:** it has its own MIT-licensed engine, value-source tracking that fixed 14 of 120 wrongly attributed values, and pass marks committed in advance with untouched test data held back. 76 tests pass.
- **Comparison with PM4Py on synthetic workflows:** tracemine beats it on ETC-F1, 0.88 vs 0.82 (+0.06), across 6,600 runs. Precision is 0.86 against a 0.89 ceiling, and our precision measure matches PM4Py's on 300 of 300 checks. The cost is 4 points of recall. It hasn't been tested on public or real data yet.
