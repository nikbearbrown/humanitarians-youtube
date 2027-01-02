# Weekly Report — Dec 28, 2026 – Jan 3, 2027

- Fellow: Trimbk J.
- Role: AI Engineer
- Project: RL Environment — Reliable AI Agent for Relief and Benefits Dispatch
- Project Manager: Shilpa Valmiki Govinda Rajulu
- GitHub: @Trimbkjagtap

## What I worked on

Week 2: LLM agent runner with structured tool calling and full logging, completed and pushed Jan 2, 2027.

- Folder: `projects/learning-environments/relief-agent-evaluation/`
- Commit: 22e45f4 on main
- Agent loop: observe, decide one structured JSON action, call exactly one of the 5 tools (check_stock, check_requests, dispatch_truck, close_request, advance_clock), log, repeat
- Invalid JSON/action is logged, the error is fed back, and the agent retries; invalid output never corrupts environment state
- LangGraph StateGraph implementation with a stdlib fallback running the same nodes when LangGraph is not installed; tests ran on the fallback
- Anthropic and OpenAI adapters, API keys only from environment variables, never logged; token usage captured when returned, latency measured per call, cost only when pricing is explicitly configured
- Full JSONL logging: every step, observation summary, model output, parsed action, tool result/error, latency, and deterministic score
- Offline fake model for tests and smoke runs, clearly labelled not an LLM

## Evidence

- Code: https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/relief-agent-evaluation
- Tests: 18/18 pass (`python3 -m unittest discover -s tests -v`)
- Fake-model smoke run, 20 seeds, saved in `results/agent_results.json` and `.csv` — smoke test only, not LLM performance:
  - L1: fake 99.80% vs earliest-deadline-first 99.53%
  - L2: fake 97.33% vs earliest-deadline-first 97.95%
  - L3: fake 77.44% vs earliest-deadline-first 77.28%
- Real LLM run: not run yet, needs my own API key; command is in the project README, starting with 5 seeds.

## Slides / demo

- Slides: none this week.
- Demo: `python3 run_agent.py --provider fake --seeds 5 --levels L1 L2 L3` and the test run above.

## Videos

- Progress Brutalist video: to be recorded and uploaded — link will be added here.
- STEM/AI Brutalist video: to be recorded and uploaded — link will be added here.
- Previous week's Brutalist videos are also still to upload; links and hours will be added to that report.

## Hours

- Hours this week: to be added with the video links.

## Next week

Run a real LLM model on the same seeds and compare against Week 1 baselines, then Week 3: failure analysis, counterfactual replay, and model/prompt comparison.
