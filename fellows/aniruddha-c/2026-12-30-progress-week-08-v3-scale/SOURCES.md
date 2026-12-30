# Sources for beat_sheet.json

Every narration claim traces to these sources. Team-work paths are under [`projects/causal-science/intervene-to-debug/`](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug).

**Pull request:** [team-work PR #66](https://github.com/Nenyax-AI/team-work/pull/66) (Week 8, 12/30/2026), branch commit [28fca35](https://github.com/Nenyax-AI/team-work/commit/28fca35), merge commit [329cc75](https://github.com/Nenyax-AI/team-work/commit/329cc75)

## Files changed

| File | Change |
| ---- | ------ |
| `agents/llm_agent.py` | Prompt v3: `rotating_example()` and `_v3_goal_lines()`; the example comes from a training seed drawn from the episode seed and its answer is never the episode's root cause; added line "The example's answer is not a hint for this episode."; `example_root_cause` and `example_train_seed` logged per episode |
| `env/system.py`, `env/causal_debug_env.py` | New `n_services` option (5 or 10; default 5 unchanged); 10 services add `payments`, `inventory`, `queue`, `storage`, `notifications` with 7 new edges |
| `baselines.py` | Baselines read however many services the env has |
| `experiments/llm_eval.py` | Prompt v3 added to the evaluation |
| `experiments/scale_eval.py` | New: baselines on 5 vs 10 services, 100 held-out seeds, budget 15 and no limit |
| `results/llm_eval_prompt-v3.csv`, `results/llm_eval_week8.csv` | New: v3 results and combined v1/v2/v3 + baselines table |
| `results/llm_runs/prompt-v3/` (4 JSONL files) | New: per-episode logs, 30 episodes each |
| `results/scale_5_vs_10.csv` | New: 5 vs 10 services results with 95% Wilson intervals |
| `results/llm_vs_baselines_prompt-v3.png`, `results/llm_vs_baselines_week8.png`, `results/scale_5_vs_10.png` | New: results charts |
| `tests/test_llm_agent.py`, `tests/test_env.py` | 25 new tests (6 for v3, 19 for 10 services); 100 passing, all 75 earlier tests unchanged |
| `README.md`, `WORK_PROGRESS.md` | Week 8 section and work-log entry |

## Claims

| Beat | Claim | Source |
| ---- | ----- | ------ |
| B00  | Week 8 = Dec 24 – Dec 30, 2026; 25 hours | Fellow-supplied dates and hours; HOURS.md Week 8 |
| B01  | v3 replaces v2's fixed example (always `auth`) with a rotating one, never the true answer; same 30 held-out seeds; Qwen2.5-1.5B-Instruct Q4_K_M via llama.cpp | PR #66 README, Week 8 "Part A: Setup"; `agents/llm_agent.py` |
| B02  | Copy rate 50% (budget 15) / 70% (no limit) vs 22–27% expected; v3 accuracy 10% / 3%, chance 20%; with intervene 0 of 60 submitted | PR #66 README, Week 8 Part A "Results" and "What it shows"; `results/llm_eval_week8.csv`; chart `results/llm_vs_baselines_week8.png` |
| B03  | Across three prompts the model imitates the prompt instead of reasoning (first service, fixed example, rotating example) | PR #66 README, Week 8 Part A "What it shows", "Conclusion" |
| B04  | `n_services` 5 or 10, default unchanged; 100 held-out seeds; no limit: experimenters 94–100% on 10 services; budget 15: experimenter v2 90% → 53%, log-readers 50–54%; chance 10% for 10 services | PR #66 README, Week 8 Part B "Setup", "Results" and "What it shows"; `results/scale_5_vs_10.csv`; chart `results/scale_5_vs_10.png` |
| B05  | 100 tests pass (25 new); Week 9: budget scaled with system size (e.g. 30 for 10 services), prompt with no worked example or placeholder service names | PR #66 `WORK_PROGRESS.md` "Tests"; PR #66 README, "Next work (Week 9)"; fellow-supplied plan |
| BOUT | Title restate; handle [HumanitariansAI](mention:HumanitariansAI) | Derived; handle per fellow |

## Visuals

B01 is a diagram of the v2 → v3 prompt change. B02 is the Part A chart copied from PR #66 (`images/llm_vs_baselines_week8.png`). B03 is a findings card. B04 is the Part B chart copied from PR #66 (`images/scale_5_vs_10.png`). B05 and BOUT are text cards.
