# Sources for beat_sheet.json

Every narration claim traces to these sources. Team-work paths are under [`projects/causal-science/intervene-to-debug/`](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug).

**Pull request:** [team-work PR #60](https://github.com/Nenyax-AI/team-work/pull/60) (Week 7, 12/23/2026), commit [53110e4](https://github.com/Nenyax-AI/team-work/commit/53110e4), merge commit [c9aeb64](https://github.com/Nenyax-AI/team-work/commit/c9aeb64)

## Files changed

| File | Change |
| ---- | ------ |
| `agents/llm_agent.py` | `LocalLLM`: OpenAI-compatible client on the standard library (no new packages), default `LLM_PROVIDER=local`, `LLM_BASE_URL=http://localhost:8080/v1`; model id read from `GET /v1/models`; strict JSON replies, temperature 0, `max_tokens` 200; server errors never counted as invalid replies; "context size exceeded" fails fast; prompt v2 text |
| `experiments/llm_eval.py` | Prompt versions v1/v2; LLM vs log-reader and experimenter v1/v2 on held-out seeds 1,000,000–1,000,029, budget 15 and no limit |
| `results/llm_eval.csv`, `results/llm_eval_prompt-v1.csv`, `results/llm_eval_prompt-v2.csv` | New: results tables |
| `results/llm_runs/prompt-v1/`, `results/llm_runs/prompt-v2/` (8 JSONL files) | New: per-episode logs, 30 episodes each |
| `results/prompt_tuning_v2_train/` | New: prompt v2 check on training seeds 0–7 |
| `results/llm_vs_baselines.png` (+ per-prompt charts) | New: results charts |
| `tests/test_llm_agent.py` | 13 new tests; 75 passing, all 62 earlier tests unchanged |
| `README.md`, `WORK_PROGRESS.md` | Week 7 section and work-log entry |

## Claims

| Beat | Claim | Source |
| ---- | ----- | ------ |
| B00  | Week 7 = Dec 17 – Dec 23, 2026; 24 hours | Fellow-supplied dates and hours; HOURS.md Week 7 |
| B01  | Local client, no new packages; Qwen2.5-1.5B-Instruct Q4_K_M via llama.cpp on a Mac, temperature 0, no paid API; `-c 16384 -np 4`; server errors never counted as replies | PR #60 README, Week 7 "Setup"; `agents/llm_agent.py` |
| B02  | 30 held-out seeds, ±15 points; experimenter v2 90% / 100%; log-reader 50–57%; LLM prompt v1 0–13%; chance 20% | PR #60 README, Week 7 "Results" table and "Caveats"; `results/llm_eval.csv`; chart `results/llm_vs_baselines.png` |
| B03  | Example episode: cache is the root, the model looks at gateway 18 times and cache twice, never restarts, hits the 25-call cap without submitting | `results/llm_runs/prompt-v1/observe_intervene_budget-none.jsonl`, seed 1000002 (cache latency 773 ms and 759 ms vs gateway 435 ms on first reads) |
| B04  | v1: 0 restarts in 120 episodes, every submitted answer `gateway`; intervene → 0 of 60 submitted; anchoring not measurable. v2: 2.9 / 12.8 restarts per episode, `auth` 55 of 58 answers, 0 of 60 submitted with intervene; confound | PR #60 README, "The three questions" and "Prompt v2" |
| B05  | Week 8: prompt v3 with a neutral or rotating example; larger model (7B) | PR #60 README, "Next work"; fellow-supplied plan |
| BOUT | Title restate; handle [HumanitariansAI](mention:HumanitariansAI) | Derived; handle per fellow |

## Visuals

B01 is a diagram of the local setup. B02 is the results chart copied from PR #60 (`images/llm_vs_baselines.png`). B03 is a step-by-step trace of seed 1000002 from the episode log. B04 is a findings card. B05 and BOUT are text cards.
