# Weekly Report — Dec 21–27, 2026

- Fellow: Trimbk J.
- Role: AI Engineer
- Project: RL Environment — Reliable AI Agent for Relief and Benefits Dispatch (new project)
- Project Manager: Shilpa Valmiki Govinda Rajulu
- GitHub: @Trimbkjagtap

## What I worked on

Dhruv approved my new project proposal: a reliable AI agent for relief and benefits dispatch, evaluated with deterministic scoring instead of an LLM judge.

This week I completed Week 1 and pushed it to the team-work repository:

- Folder: `projects/learning-environments/relief-agent-evaluation/`
- Commit: 4558e7b on main
- Seeded Python environment: 3 depots with stock, 30 delivery requests with deadlines/priorities/locations/supplies, 6 trucks, 80-step clock
- Changing events: stock loss, road closure, new urgent request
- 3 difficulty levels: L1 complete information, L2 must poll for updates, L3 random events with tighter stock
- 5 tools: check_stock, check_requests, dispatch_truck, close_request, advance_clock — invalid actions return a clear error and do not corrupt state
- Deterministic scoring: on-time, late, missed, wrongly closed, priority-weighted score, failure reasons (wrong depot, no stock, missed deadline, wrongly closed, invalid action)
- Baselines: earliest-deadline-first, do-nothing, labelled optimistic upper-bound approximation

## Evidence

- Code: https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/relief-agent-evaluation
- Tests: 10/10 pass (`python3 -m unittest discover -s tests -v`), run on my Mac
- Baseline results, 20 seeds, saved in `results/baseline_results.json` and `.csv`:
  - L1: earliest-deadline-first 99.53%, do-nothing 0%, upper bound 99.84%
  - L2: earliest-deadline-first 97.95%, do-nothing 0%, upper bound 98.76%
  - L3: earliest-deadline-first 77.28%, do-nothing 0%, upper bound 81.90%

L1 nearly saturates with a greedy rule, so it tests reliable execution. L3 is where prioritisation matters, which is where the LLM agent will be tested next.

## Slides / demo

- Slides: none this week.
- Demo: baseline CLI (`python3 run_baselines.py --seeds 20`) and test run above.

## Videos

- Progress Brutalist video: to be recorded and uploaded Dec 27, 2026 — link will be added here.
- STEM/AI Brutalist video: to be recorded and uploaded Dec 27, 2026 — link will be added here.

## Hours

- Hours this week: to be added with the video links on Dec 27, 2026.

## Next week

Week 2: LangGraph LLM agent using only the 5 tools, structured outputs, and full logging of every tool call, cost, and latency.
