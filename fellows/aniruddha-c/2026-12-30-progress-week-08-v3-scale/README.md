# Week 8 Progress Update: Prompt v3 and Larger Systems

- **Week:** Week 8, 12/24/2026 – 12/30/2026
- **Project:** Intervene to Debug (RL Environments), Causal Science vertical (Nenyax-AI team-work)
- **Project Manager:** Shilpa V.
- **Supervisor:** Dev S.
- **Hours:** 25
- **Brutalist progress video:** [Watch on Drive](https://drive.google.com/file/d/1bB3vM4TC28TKfMD5i0zhXdgE2j6y4ey9/view?usp=sharing)

## What I worked on

- **Part A, prompt v3:** replaced v2's single fixed worked example (answer always `auth`) with a rotating one: each episode's example uses a random root cause taken from a training seed, and never the true answer. Ran it on the same 30 held-out seeds with the same free local model (Qwen2.5-1.5B-Instruct Q4_K_M via llama.cpp).
- **Finding A:** rotating the example did not stop copying. The model gave the example's answer 50–70% of the time, against about 22–27% expected if it ignored the example. v3 accuracy was 10% (budget 15) and 3% (no limit), below chance (20%). With intervene it still never submitted (0 of 60). Conclusion: this small model imitates the prompt instead of reasoning.
- **Part B, larger systems:** added an `n_services` option (5 or 10 services) to the simulator; the default (5) is unchanged. Ran the baselines on 100 held-out seeds.
- **Finding B:** with no time limit, the experimenters still reach 94–100% on 10 services. At budget 15, experimenter v2 drops from 90% to 53%, while the log-readers stay around 50–54%. Experiments cost more time in larger systems. Chance is 10% for 10 services.
- Tests: 100 passing (25 new; all 75 earlier tests unchanged). Default 5-service behaviour verified unchanged.

## Results

**Part A: prompt v3, 30 held-out seeds.** n = 30 per row, roughly ±15 percentage points (95% interval). Chance (1 of 5 services) is 20%.

| Agent | Budget 15 | No limit |
|---|---|---|
| Experimenter v2 | 90% | 100% |
| Log-reader (highest CPU / highest latency) | 57% / 50% | 57% / 50% |
| LLM prompt v3, observe-only | 10% | 3% |
| LLM prompt v3, copy rate (expected if ignored: 22–27%) | 50% (15/30) | 70% (21/30) |
| LLM prompt v3, observe+intervene | 0% (0 submitted) | 0% (0 submitted) |

![LLM vs baselines, Week 8](images/llm_vs_baselines_week8.png)

**Part B: 5 vs 10 services, baselines only, 100 held-out seeds.** n = 100 per cell, roughly ±10 percentage points. Chance is 20% (5 services) and 10% (10 services).

| Agent | Budget 15: 5 / 10 services | No limit: 5 / 10 services |
|---|---|---|
| Experimenter v2 | 90% / 53% | 100% / 100% |
| Experimenter v1 | 81% / 40% | 88% / 94% |
| Log-reader (highest CPU) | 54% / 54% | 54% / 54% |
| Log-reader (highest latency) | 59% / 50% | 59% / 50% |

![Baselines on 5 vs 10 services](images/scale_5_vs_10.png)

## Evidence

- [HOURS.md, Week 8](../HOURS.md#week-8--dec-24--dec-30-2026)
- [team-work PR #66](https://github.com/Nenyax-AI/team-work/pull/66) ([projects/causal-science/intervene-to-debug](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug))

## Files

- `beat_sheet.json`: Brutalist beat sheet (7 beats, about 90 s estimated, voice `am_onyx`, style preset `show-tell`)
- `SOURCES.md`: the source for each claim in the narration
- `FRICTIONAL.md`: Frictional entry (written during the week, 12/30/2026)
- `slides.html`: 5-slide progress deck (self-contained HTML)
- `images/llm_vs_baselines_week8.png`: Part A chart, copied from `results/llm_vs_baselines_week8.png` in team-work PR #66
- `images/scale_5_vs_10.png`: Part B chart, copied from `results/scale_5_vs_10.png` in team-work PR #66

## Status

Rendered with Brutalist (Kokoro am_onyx); video linked above.
