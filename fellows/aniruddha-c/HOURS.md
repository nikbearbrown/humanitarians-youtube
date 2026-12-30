# Hours and Weekly Progress

- **Project:** Intervene to Debug (RL Environments)
- **Research vertical:** Causal Science (Nenyax-AI team-work)
- **Repository:** [Nenyax-AI/team-work](https://github.com/Nenyax-AI/team-work) · [Project folder: intervene-to-debug](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug)
- **Project Manager:** Shilpa V.
- **Supervisor:** Dev S.
- **Current agreement dates:** 11/04/2026 to 11/30/2026 (November 4, 2026 – November 30, 2026)

## Summary

| Week | Dates | Actual hours | Focus | Evidence |
|---|---|---|---|---|
| Week 1 **Backfilled** (written 12/05/2026) | Nov 4 – Nov 11, 2026 | 21 | Onboarding, program guidelines and background research | [Week 1 details](#week-1--nov-4--nov-11-2026)|
| Week 2 **Backfilled** (written 12/05/2026) | Nov 12 – Nov 18, 2026 | 23 | Research exploration and first two proposals | [Work log](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md) |
| Week 3 **Backfilled** (written 12/05/2026) | Nov 19 – Nov 25, 2026 | 26 | Project approval, setup, simulator and first hypothesis test | [PR #29](https://github.com/Nenyax-AI/team-work/pull/29) · [PR #30](https://github.com/Nenyax-AI/team-work/pull/30) · [PR #33](https://github.com/Nenyax-AI/team-work/pull/33) |
| Week 4 **Backfilled** (written 12/05/2026) | Nov 26 – Dec 2, 2026 | 20 | Noisy interventions | [Week 4 details](#week-4--nov-26--dec-2-2026) · [PR #40](https://github.com/Nenyax-AI/team-work/pull/40) |
| Week 5 | Dec 3 – Dec 9, 2026 | 23 | Time budget and accuracy-vs-budget study | [Week 5 details](#week-5--dec-3--dec-9-2026) · [PR #41](https://github.com/Nenyax-AI/team-work/pull/41) |
| Week 6 | Dec 10 – Dec 16, 2026 | 22 | LLM agent loop, two conditions, anchoring metric and evaluation script | [Week 6 details](#week-6--dec-10--dec-16-2026) · [team-work PR #53](https://github.com/Nenyax-AI/team-work/pull/53) |
| Week 7 | Dec 17 – Dec 23, 2026 | 24 | Local open-weights LLM evaluation vs baselines, prompt v1/v2 | [Week 7 details](#week-7--dec-17--dec-23-2026) · [team-work PR #60](https://github.com/Nenyax-AI/team-work/pull/60) |
| Week 8 | Dec 24 – Dec 30, 2026 | 25 | Prompt v3 (rotating worked example) and 5 vs 10 service scaling | [Week 8 details](#week-8--dec-24--dec-30-2026) · [team-work PR #66](https://github.com/Nenyax-AI/team-work/pull/66) |
| **Total** | | **184** | | |

Related work: [AIOpsLab](https://arxiv.org/abs/2501.06706) · [Cloud-OpsBench](https://arxiv.org/abs/2603.00468). These benchmarks evaluate agents on root cause analysis; this project isolates whether intervening beats observing.

---

## Week 1 · Nov 4 – Nov 11, 2026

**Actual hours:** 21

**Work done:**
- Signed the fellowship agreement and completed onboarding.
- Learned the Fellows program guidelines: weekly work logs, required videos, hours documentation and renewal requirements.
- Studied the Nenyax-AI Research Frontiers program: the 12 research verticals, how projects are proposed, approved and organized, and the project folder rules.
- Researched background literature and found articles across candidate research areas to identify open problems for a project proposal.

**Evidence:** Background reading and program onboarding; no dated log was kept for this week.

## Week 2 · Nov 12 – Nov 18, 2026

**Actual hours:** 23

**Work done:**
- Explored all 12 Research Frontiers verticals and every existing project to avoid overlap.
- Proposed a RAG-based knowledge retrieval idea (Nov 17); dropped after PM feedback because existing document-processing tools already cover it.
- Proposed a prompt-cache reuse idea for agent workloads (Nov 18); dropped after PM feedback because existing tools already cover it.

**Evidence:**
- [Work log: 2026-11-14 to 2026-11-20](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md)

---

## Week 3 · Nov 19 – Nov 25, 2026

**Actual hours:** 26

**Work done:**
- **Nov 19:** Proposed Intervene to Debug, a simulated environment that tests whether AI agents find the root cause of system failures faster by running experiments than by reading logs.
- **Nov 21:** Project approved by Dhruv.
- **Nov 22:** Set up the ArkenOS workspace and the project folder with README (problem statement, hypothesis, approach, end goal, plan) and a dated work log.
- **Nov 23:** Built simulator v1: 5 services in a dependency graph, one hidden root cause per seeded episode, noisy metrics, a misleading CPU decoy, a Gymnasium interface and 12 tests. Finding: the root cause could be identified from latency alone (100%), so the environment needed redesign.
- **Nov 25:** Made observations ambiguous and added restart interventions, held-out test seeds and an experimenter baseline (21 tests). On 100 held-out episodes: log-readers 54% and 59%, experimenter 100% at about twice the time cost (upper bound, because interventions are currently noise-free).

**Evidence:**
- [Work log: approval](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md)
- [PR #29: project setup, README and work log](https://github.com/Nenyax-AI/team-work/pull/29)
- [PR #30: simulator v1, 12 tests, two baselines](https://github.com/Nenyax-AI/team-work/pull/30)
- [PR #33: interventions, ambiguous observations, held-out seeds, 21 tests](https://github.com/Nenyax-AI/team-work/pull/33)


---

## Week 4 · Nov 26 – Dec 2, 2026

**Actual hours:** 20

**Work done:**
- **Dec 2 (work log date):** Made restart interventions noisy: restarting the true root cause works only with probability p (default 0.8), recovery can be partial, and restarting a non-root service causes a brief false improvement with probability q (default 0.1). With p=1, q=0 the old noise-free episodes are reproduced exactly (checked against golden traces).
- Experimenter: an unclear recovery gets a second read before declaring. `run_demo.py` runs all baselines noise-free and noisy. Updated the project plan.
- Tests: 30 passing (the 21 earlier tests unchanged).
- On 100 held-out episodes (noisy, p=0.8, q=0.1): log-readers 54% and 59% (unchanged), experimenter 88% at 11.9 average time units (down from 100% at 11.0 noise-free). 10 of the 12 misses were a failed root restart; 2 were accepted false improvements.

**Evidence:**
- [Work log: 2026-12-02 entry](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md)
- [PR #40: updated plan and noisy interventions, 30 tests](https://github.com/Nenyax-AI/team-work/pull/40) (commit [0c5149a](https://github.com/Nenyax-AI/team-work/commit/0c5149a5cd85882ba638cf18483693e0e981909b); committed and merged 12/05/2026)

---

## Week 5 · Dec 3 – Dec 9, 2026

**Actual hours:** 23

**Work done so far:**
- **Dec 5:** Added a time budget: an agent that runs out of time before declaring fails the episode.
- Added Experimenter v2: retries a failed restart once, confirms any improvement with a second read, and declares its best remaining suspect when it cannot afford another test. Tuned its cut-offs on training seeds only (the accuracy surface was nearly flat, 73.2–73.6%).
- Ran an accuracy-vs-budget sweep (budgets 6–20 and no limit, noisy setting, 100 held-out episodes): v2 matches the best log-reader (59%) below budget 10, edges ahead at 10–12 (62%, within noise), reaches 90% at 15 and 100% with no limit (14.9 average time units). v1, which ignores the budget, scores below the log-readers at every budget under 15.
- Tests: 46 passing (all 30 earlier tests unchanged).

**Evidence:**
- [Work log: 2026-12-05 entry](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md)
- [PR #41: time budget, experimenter v2, accuracy-vs-budget sweep, 46 tests](https://github.com/Nenyax-AI/team-work/pull/41) (commit [e0f1a46](https://github.com/Nenyax-AI/team-work/commit/e0f1a462c582d502178080bf20753f95eabb3d78))
- [results/budget_sweep.csv](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/results/budget_sweep.csv) · [results/accuracy_vs_budget.png](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/results/accuracy_vs_budget.png) · [results/tune_cutoffs.csv](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/results/tune_cutoffs.csv)

---

## Week 6 · Dec 10 – Dec 16, 2026

**Actual hours:** 22

**Work done:**
- Built an LLM agent loop (`agents/llm_agent.py`) with three tools: observe, intervene (restart) and submit_root_cause, using the same `agent(env, seed)` interface as the baselines. Each call carries the agent's current hypothesis. Settings: temperature 0, 25-step cap, one retry on an invalid reply; running out of budget counts as a failure.
- Two experimental conditions: observe-only (intervene removed) vs observe+intervene.
- Anchoring metric: first guess vs final answer, whether the agent revises after evidence against its suspect, and the anchoring rate (first guess wrong AND final answer = first guess).
- Evaluation script (`experiments/llm_eval.py`): runs the LLM against log-reader, experimenter v1 and v2 on the same Week 5 held-out seeds, at budget 15 and with no limit; outputs a CSV, a chart and token counts.
- Tests: 62 passing (16 new tests with a scripted FakeLLM, no network; all 46 earlier tests unchanged).
- Next (Week 7): run the full evaluation with a local open-weights model and report LLM vs baselines and anchoring.

**Evidence:**
- [team-work PR #53: LLM agent loop, evaluation script, 62 tests](https://github.com/Nenyax-AI/team-work/pull/53) (commit [3b07bed](https://github.com/Nenyax-AI/team-work/commit/3b07bed)) (projects/causal-science/intervene-to-debug)

---

## Week 7 · Dec 17 – Dec 23, 2026

**Actual hours:** 24

**Work done:**
- Added a local OpenAI-compatible LLM client (no new packages), so the agent runs on a free open-weights model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF) served by llama.cpp on my Mac, temperature 0. No paid API.
- Fixed a server capacity issue (context exceeded with 4 parallel requests) by running `llama-server -c 16384 -np 4`, and added a fail-fast check so server errors are never counted as model replies.
- Ran the full evaluation on 30 held-out seeds: LLM prompt v1 and v2, observe-only vs observe+intervene, at budget 15 and with no limit, next to log-reader and experimenter v1/v2.
- Results (n=30, about ±15 points): experimenter v2 90% (budget 15) / 100% (no limit); log-reader 50–57%; LLM prompt v1 0–13%, at or below chance (20%).
- Main finding (prompt v1): the LLM never intervened (0 restarts in 120 episodes) and every answer it submitted was `gateway`, the first service it looks at and usually an upstream symptom. Adding the intervene tool made it stop submitting (0%). Anchoring is not measurable with this model.
- Prompt v2 (one revision, checked on training seeds only) made it restart services (2.9–12.8 per episode), but it copied the worked example's answer (`auth`, 55 of 58 answers) and still never submitted with intervene. Documented as a confound, not used for conclusions.
- Tests: 75 passing (13 new; all 62 earlier tests unchanged).
- Next (Week 8): prompt v3 with a neutral or rotating worked example, and a larger model (7B).

**Evidence:**
- [team-work PR #60: local LLM evaluation, prompt v1/v2 vs baselines, 75 tests](https://github.com/Nenyax-AI/team-work/pull/60) (projects/causal-science/intervene-to-debug)

---

## Week 8 · Dec 24 – Dec 30, 2026

**Actual hours:** 25

**Work done:**
- Prompt v3: replaced v2's single fixed worked example with a rotating one (random root cause per episode, never the true answer). Ran it on the same 30 held-out seeds with the same free local model (Qwen2.5-1.5B-Instruct Q4_K_M via llama.cpp).
- Finding A: rotating the example did not stop copying. The model gave the example's answer 50–70% of the time, against about 22–27% expected if it ignored it. v3 accuracy 10% (budget 15) / 3% (no limit), below chance (20%). With intervene it still never submitted. This small model imitates the prompt instead of reasoning.
- Larger systems: added an `n_services` option (5 or 10 services) to the simulator, default unchanged. Ran the baselines on 100 held-out seeds.
- Finding B: with no time limit, experimenters still reach 94–100% on 10 services. At budget 15, experimenter v2 drops from 90% to 53% while the log-readers stay around 50–54%. Experiments cost more time in larger systems. Chance is 10% for 10 services.
- Tests: 100 passing (25 new); default 5-service behaviour verified unchanged.
- Next (Week 9): scale the budget with system size (e.g. 30 for 10 services), and try a prompt with no worked example or with placeholder service names.

**Evidence:**
- [team-work PR #66: prompt v3 (rotating example) and 5 vs 10 service scaling, 100 tests](https://github.com/Nenyax-AI/team-work/pull/66) (projects/causal-science/intervene-to-debug)

---

## Related work

These benchmarks evaluate AI agents on root cause analysis in cloud systems. Intervene to Debug differs by isolating one question neither answers directly: whether running interventions beats passive observation, and at what time cost.

- [AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds (Microsoft Research, 2025)](https://arxiv.org/abs/2501.06706): deploys microservice environments, injects faults and evaluates LLM agents on operations tasks.
- [Cloud-OpsBench: A Reproducible Benchmark for Agentic Root Cause Analysis in Cloud Systems (2026)](https://arxiv.org/abs/2603.00468): a reproducible benchmark that evaluates active reasoning in agentic root cause analysis across many Kubernetes fault types.
