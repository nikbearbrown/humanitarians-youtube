# Frictional log: Week 6 progress update (LLM agent)

## 12/16/2026, entry written during Week 6 (12/10/2026–12/16/2026)

**What I tried and expected.** I built an LLM agent loop with three tools (observe, intervene, submit_root_cause) behind the same `agent(env, seed)` interface as the baselines, an anchoring metric, and an evaluation script that compares the LLM with the Week 5 baselines on the same held-out seeds. I expected the loop itself to be the easy part and the evaluation to be the hard part.

**Where it resisted, and what I did next.** Two design problems took most of the week. First, the tool-call format: the agent must not be able to misuse it, for example by calling a tool that does not exist, calling intervene in the observe-only condition, or replying in free text instead of a tool call. I settled on a fixed format in which every call also states the agent's current hypothesis, one retry on an invalid reply, a 25-step cap, and treating budget-out as a failure, so a confused agent cannot loop forever or escape scoring. Second, the anchoring metric: deciding what counts as "evidence against" a suspect. Restarts are noisy (a true root restart can fail, a wrong restart can briefly look like an improvement), so a single reading does not cleanly refute a suspect. I kept the headline measure simple and unambiguous: the anchoring rate counts episodes where the first guess is wrong and the final answer equals the first guess. Revision after evidence against the suspect is recorded alongside it. All of this is tested with a scripted FakeLLM so the tests need no network; 62 pass, and the 46 earlier tests are unchanged.

**What Claude or another person contributed, and what I accepted, changed or rejected.**
- *During the week:* I designed the tool set, the two conditions and the anchoring metric and wrote the specs. Claude drafted code and tests from them. I reviewed the changes, ran the tests and opened the PR.
- *This folder (written 12/16/2026):* Claude drafted the README, beat sheet, SOURCES.md, slides and this entry from my notes. I reviewed them before approval.

**Evidence.** [team-work PR #53](https://github.com/Nenyax-AI/team-work/pull/53), commit [3b07bed](https://github.com/Nenyax-AI/team-work/commit/3b07bed) (projects/causal-science/intervene-to-debug): `agents/llm_agent.py`, `experiments/llm_eval.py`, 16 new tests.

**What is now understood or still open.** Understood: the agent and its scoring rules are fixed and tested before any model is run, so the Week 7 results cannot shape the metric. Open: whether "evidence against" needs a stricter definition once real model transcripts are available. No LLM accuracy or anchoring numbers exist yet. Next, in Week 7: run the full evaluation with a local open-weights model and report LLM vs baselines and anchoring.
