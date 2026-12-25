# Week 7 Progress Update: LLM Evaluation

- **Week:** Week 7, 12/17/2026 – 12/23/2026
- **Project:** Intervene to Debug (RL Environments), Causal Science vertical (Nenyax-AI team-work)
- **Project Manager:** Shilpa V.
- **Supervisor:** Dev S.
- **Hours:** 24
- **Brutalist progress video:** [Watch on Drive](https://drive.google.com/file/d/1zl-PYkri3UXtxpRk8X2PSBE6HoC4MXu4/view?usp=sharing)

## What I worked on

- Local OpenAI-compatible LLM client (`LocalLLM` in `agents/llm_agent.py`), standard library only, no new packages. The agent now runs on a free open-weights model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF) served by llama.cpp on my Mac, temperature 0. No paid API.
- Fixed a server capacity problem (context exceeded with 4 parallel requests) by running `llama-server -c 16384 -np 4`, and added a fail-fast check so server errors are never counted as model replies.
- Full evaluation on 30 held-out seeds: LLM prompt v1 and v2, observe-only vs observe+intervene, at budget 15 and with no limit, next to log-reader and experimenter v1/v2 on the same seeds.
- Main finding (prompt v1): the LLM never intervened (0 restarts in 120 episodes) and every answer it submitted was `gateway`, the first service it looks at and usually only an upstream symptom. Adding the intervene tool made it stop submitting answers (0%). Anchoring is not measurable with this model.
- Prompt v2 (one revision, checked on training seeds only) made it restart services (2.9 restarts per episode at budget 15, 12.8 with no limit), but it copied the worked example's answer (`auth`, 55 of 58 answers) and still never submitted with intervene. Documented as a confound, not used for conclusions.
- Tests: 75 passing (13 new; all 62 earlier tests unchanged).

## Results

n = 30 episodes per row, roughly ±15 percentage points (95% interval). Chance (1 of 5 services) is 20%.

| Agent | Budget 15 | No limit |
|---|---|---|
| Experimenter v2 | 90% | 100% |
| Experimenter v1 | 73% | 83% |
| Log-reader (highest CPU / highest latency) | 57% / 50% | 57% / 50% |
| LLM prompt v1, observe-only | 10% | 13% |
| LLM prompt v1, observe+intervene | 0% | 0% |
| LLM prompt v2 (confounded), observe-only / observe+intervene | 13% / 0% | 13% / 0% |

![LLM vs baselines](images/llm_vs_baselines.png)

## Evidence

- [HOURS.md, Week 7](../HOURS.md#week-7--dec-17--dec-23-2026)
- [team-work PR #60](https://github.com/Nenyax-AI/team-work/pull/60) ([projects/causal-science/intervene-to-debug](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug))

## Files

- `beat_sheet.json`: Brutalist beat sheet (7 beats, about 90 s estimated, voice `am_onyx`, style preset `show-tell`)
- `SOURCES.md`: the source for each claim in the narration
- `FRICTIONAL.md`: Frictional entry (written during the week, 12/23/2026)
- `slides.html`: 5-slide progress deck (self-contained HTML)
- `images/llm_vs_baselines.png`: results chart, copied from `results/llm_vs_baselines.png` in team-work PR #60

## Status

Rendered with Brutalist (Kokoro am_onyx); video linked above.
