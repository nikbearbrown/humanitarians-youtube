# Sources for beat_sheet.json

Every narration claim traces to these sources. Team-work paths are under [`projects/causal-science/intervene-to-debug/`](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug).

**Pull request:** [team-work PR #53](https://github.com/Nenyax-AI/team-work/pull/53) (merged 12/16/2026), commit [3b07bed](https://github.com/Nenyax-AI/team-work/commit/3b07bed)

## Files changed

| File | Change |
| ---- | ------ |
| `agents/llm_agent.py` | New: LLM agent loop with observe, intervene (restart) and submit_root_cause tools; `agent(env, seed)` interface; hypothesis carried in each call; temperature 0, 25-step cap, one retry on an invalid reply, budget-out = failure; observe-only condition removes intervene |
| `experiments/llm_eval.py` | New: runs the LLM vs log-reader, experimenter v1 and v2 on the Week 5 held-out seeds at budget 15 and no limit; outputs CSV, chart and token counts; computes the anchoring metric |
| tests (16 new) | New: scripted FakeLLM (no network) covering parsing, retry, observe-only tool restriction, budget-out, step cap and anchoring; 62 tests passing, 46 earlier tests unchanged |

## Claims

| Beat | Claim | Source |
| ---- | ----- | ------ |
| B00  | Week 6 = Dec 10 – Dec 16, 2026; 22 hours | Fellow-supplied dates and hours; HOURS.md Week 6 |
| B01  | Agent loop: observe, restart, submit; hypothesis in each call; temperature 0, 25 steps, one retry, budget-out = failure | team-work PR #53: `agents/llm_agent.py` |
| B02  | Two conditions: observe-only vs observe+intervene | team-work PR #53: `agents/llm_agent.py`, `experiments/llm_eval.py` |
| B03  | Anchoring: first guess vs final answer; revision after evidence against; anchoring rate definition | team-work PR #53: `experiments/llm_eval.py` |
| B04  | Same Week 5 held-out seeds, budget 15 and no limit, vs three baselines; 16 new tests, 62 passing, 46 earlier unchanged | team-work PR #53: `experiments/llm_eval.py`, tests |
| B05  | Week 7: full evaluation with a local open-weights model | Fellow-supplied plan |
| BOUT | Title restate; handle [HumanitariansAI](mention:HumanitariansAI) | Derived; handle per fellow |

## Visuals

B01–B03 are diagrams (agent loop, the two conditions, anchoring). B04 is a test-run card showing "62 tests passing". No result charts: no LLM results exist yet.
