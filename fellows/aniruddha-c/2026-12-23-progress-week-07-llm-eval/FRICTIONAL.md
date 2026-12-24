# Frictional log: Week 7 progress update (LLM evaluation)

## 12/23/2026, entry written during Week 7 (12/17/2026–12/23/2026)

**What I tried and expected.** I wanted to run the Week 6 LLM agent on a real model for free, so I added a local OpenAI-compatible client (no new packages) and served Qwen2.5-1.5B-Instruct (Q4_K_M GGUF) with llama.cpp on my Mac at temperature 0. I expected the plumbing to take a day and the evaluation to tell me whether the LLM behaves more like the log-reader or the experimenter, and whether it anchors on its first guess.

**Where it resisted, and what I did next.**
- *Server context limit.* With 4 parallel requests the server ran out of context and returned errors. The danger was that those errors could be scored as invalid model replies and quietly lower the LLM's accuracy. I restarted llama-server with `-c 16384 -np 4` (4 slots with 4,096 tokens each) and added a fail-fast check: a "context size exceeded" error now stops the run straight away with a clear message, and server errors are never counted as model replies. Across about 14,200 model replies there were then no invalid replies and no server errors.
- *The small model loops and copies.* With prompt v1 it never restarted anything and every answer it submitted was `gateway`, the first service it looks at. With intervene available it looped until the budget or the 25-call cap and never submitted. I wrote one revised prompt (v2), checked it on training seeds only and then ran it on the held-out seeds as-is. It did start restarting services, but it copied the worked example's answer (`auth`, 55 of 58 answers) and still never submitted with intervene. I kept v2 in the results but marked it as a confound and answered the three questions from v1 only.
- *An accidental `git stash` during a running eval.* While the evaluation was running, I accidentally stashed changes in the team-work checkout. I caught it, restored the stash and restarted the run cleanly, so no reported number comes from the interrupted run.

**What Claude or another person contributed, and what I accepted, changed or rejected.**
- *During the week:* I chose the model, the server settings and the prompt-revision rule (one revision, training seeds only), and wrote the specs. Claude drafted the client, the fail-fast check, the prompt v2 text and tests from them. I reviewed the changes, ran the tests and the evaluation, and opened the PR.
- *This folder (written 12/23/2026):* Claude drafted the README, beat sheet, SOURCES.md, slides and this entry from my notes. I reviewed them before approval.

**Evidence.** [team-work PR #60](https://github.com/Nenyax-AI/team-work/pull/60) (projects/causal-science/intervene-to-debug): `agents/llm_agent.py`, `experiments/llm_eval.py`, `results/llm_eval.csv`, episode logs in `results/llm_runs/`, 13 new tests (75 passing).

**What is now understood or still open.** Understood: this 1.5B model does not diagnose; every LLM row is at or below chance (20%), and its correct answers come from submitting the same service every time. Open: whether a prompt that cannot be copied, or a larger model, changes that; anchoring remains unmeasured. Next, in Week 8: prompt v3 with a neutral or rotating worked example (tuned on training seeds only) and a larger model (7B).
