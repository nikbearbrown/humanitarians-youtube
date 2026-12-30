# Frictional log: Week 8 progress update (prompt v3 and larger systems)

## 12/30/2026, entry written during Week 8 (12/24/2026–12/30/2026)

**What I tried and expected.** Week 7 showed that prompt v2 made the 1.5B model copy the worked example's answer (`auth`). I expected that rotating the example (a random root cause each episode, never the true answer) would break the copying, so the model would have to use the evidence. I also wanted to see whether intervening still beats log-reading in a larger system, so I added a 10-service option to the simulator.

**Where it resisted, and what I did next.**
- *GitHub login had expired.* When I went to push, password authentication was rejected. I fixed it by signing in again with the GitHub CLI, then pushed the branch and opened PR #66.
- *No 7B model on my laptop.* My Week 7 plan included a larger model (7B). I decided not to run a 7B model on my laptop and to spend the week on prompt v3 and larger systems instead. The larger model stays an optional next step.
- *The rotating example was still copied.* I checked that the example's answer never matched the true root cause (all 120 v3 episodes) and that all five services appeared as example answers. Even so, the model gave the example's answer 50% (budget 15) and 70% (no limit) of the time, against 22–27% expected if it ignored the example, even with the line "The example's answer is not a hint for this episode." Because every copy is now wrong, accuracy fell to 10% and 3%. With intervene it still never submitted (0 of 60). The fix I hoped for did not work; I report it as a finding about this model rather than tuning the prompt further on the held-out seeds.

**What Claude or another person contributed, and what I accepted, changed or rejected.**
- *During the week:* I chose the v3 design (rotating example, never the true answer), the 10-service option with 5 kept as the default, and the decision to skip the 7B model. Claude helped draft the code and tests from those specs. I reviewed the changes, ran the tests and the evaluations, and opened the PR.
- *This folder (written 12/30/2026):* Claude drafted the README, beat sheet, SOURCES.md, slides and this entry from my notes and the PR #66 README. I reviewed them before approval.

**Evidence.** [team-work PR #66](https://github.com/Nenyax-AI/team-work/pull/66) (projects/causal-science/intervene-to-debug): `agents/llm_agent.py`, `env/system.py`, `env/causal_debug_env.py`, `experiments/llm_eval.py`, `experiments/scale_eval.py`, `results/llm_eval_week8.csv`, `results/scale_5_vs_10.csv`, episode logs in `results/llm_runs/prompt-v3/`, 25 new tests (100 passing).

**What is now understood or still open.** Understood: across three prompts this 1.5B model imitates the prompt instead of reasoning (first service it looks at, then the fixed example's answer, then the rotating example's answer). In larger systems, experiments still work with no time limit, but a fixed budget of 15 removes most of their advantage. Open: whether a prompt with nothing real to copy changes the model's behaviour, and how the 5-vs-10 comparison looks with a fair budget. Next, in Week 9: scale the budget with system size (for example 30 for 10 services), and try a prompt with no worked example or with placeholder service names.
