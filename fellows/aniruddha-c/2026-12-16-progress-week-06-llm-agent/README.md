# Week 6 Progress Update: LLM Agent

- **Week:** Week 6, 12/10/2026 – 12/16/2026
- **Project:** Intervene to Debug (RL Environments), Causal Science vertical (Nenyax-AI team-work)
- **Project Manager:** Shilpa V.
- **Supervisor:** Dev S.
- **Hours:** 22
- **Brutalist progress video:** [Watch on Drive](https://drive.google.com/file/d/18fsAu-8nak9dTtMqUIlbO1p-LerCRLue/view?usp=sharing)

## What I worked on

- LLM agent loop (`agents/llm_agent.py`) with three tools: observe, intervene (restart) and submit_root_cause. Same `agent(env, seed)` interface as the baselines; each call carries the agent's current hypothesis.
- Settings: temperature 0, 25-step cap, one retry on an invalid reply; running out of budget counts as a failure.
- Two conditions: observe-only (intervene removed) vs observe+intervene.
- Anchoring metric: first guess vs final answer, whether the agent revises after evidence against its suspect, and the anchoring rate (first guess wrong AND final answer = first guess).
- Evaluation script (`experiments/llm_eval.py`): runs the LLM against log-reader, experimenter v1 and v2 on the same Week 5 held-out seeds, at budget 15 and with no limit; writes a CSV, a chart and token counts.
- 16 new tests with a scripted FakeLLM (no network): parsing, retry, the tool restriction in observe-only, budget-out, the step cap and anchoring. 62 tests passing (46 earlier tests unchanged).
- No LLM accuracy or anchoring results yet; the full evaluation runs in Week 7.

## Evidence

- [HOURS.md, Week 6](../HOURS.md#week-6--dec-10--dec-16-2026)
- [team-work PR #53](https://github.com/Nenyax-AI/team-work/pull/53), commit [3b07bed](https://github.com/Nenyax-AI/team-work/commit/3b07bed) ([projects/causal-science/intervene-to-debug](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug))

## Files

- `beat_sheet.json`: Brutalist beat sheet (7 beats, about 90 s estimated, voice `am_onyx`, style preset `show-tell`)
- `SOURCES.md`: the source for each claim in the narration
- `FRICTIONAL.md`: Frictional entry (written during the week, 12/16/2026)
- `slides.html`: 5-slide progress deck (self-contained HTML)

## Status

Rendered with Brutalist (Kokoro am_onyx); video linked above.
