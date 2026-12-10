# Week 11: Policy Decompilation — Rigorous Evaluation Over 9 Agents, Baselines, Disagreement Analysis and an Interactive Explorer

- **Week:** 30 Nov – 6 Dec 2026
- **Group:** RL Environment
- **Project:** Policy Decompilation
- **Primary systems investigated:** Seed-Separated Evaluation Protocol, 95% Confidence Intervals, Held-Out Final Test, Independent Agents per Environment, A-Priori Baselines, Disagreement Taxonomy, Float32 Tie Investigation, Explorer App (Flask + JavaScript)
- **Code:** [maitripasale/policy-decompilation](https://github.com/maitripasale/policy-decompilation)
- **Interactive demo:** [Policy Decompilation demo](https://raw.githack.com/nikbearbrown/humanitarians-youtube/main/fellows/maitri-p/2026-11-30-fair-evaluation-explorer/slides.html) and [html file](slides.html). Both have similar contents.
- **Progress video:** [Progress Video](https://drive.google.com/file/d/1PXtOjgQbqsRtPFvLg6aAjF1t0VLyUzbz/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## 1. Introduction

Last week (Nov 23–29), certified code matched the network on 100/100 unseen games in CartPole, Acrobot and MountainCar. That rested on **one agent per environment**, with no held-out test, no confidence intervals and no simple baselines.

This week made the evaluation rigorous and made the results inspectable. Six streams:

1. A stricter evaluation protocol with a held-out final test and 95% intervals ([`src/evaluate.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/evaluate.py), [`benchmark.py`](https://github.com/maitripasale/policy-decompilation/blob/main/benchmark.py)).
2. Two more independent agents per environment, 9 in total.
3. Baselines written before any result ([`src/baselines.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/baselines.py)).
4. Disagreement analysis ([`analyze.py`](https://github.com/maitripasale/policy-decompilation/blob/main/analyze.py), [`src/disagreement.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/disagreement.py)).
5. An explorer app ([`app/`](https://github.com/maitripasale/policy-decompilation/tree/main/app)) and an [public demo](https://raw.githack.com/nikbearbrown/humanitarians-youtube/main/fellows/maitri-p/2026-11-30-fair-evaluation-explorer/slides.html).
6. Tests (79 passing).

The main outcome: **on the held-out final test, certified code was perfect on 300/300 games in CartPole and Acrobot, and 274/300 in MountainCar.** All 35 MountainCar misses are float32 ties in the network, not decompiler errors. "Exact" is solved; "short and exact" is not.

## 2. Evaluation Protocol

| Seed set | Seeds | Used for |
| :--- | :--- | :--- |
| Decompile | `500–529` | building programs |
| Test | `1000–1099` | per-agent results |
| Training evaluation | `2000–2019` | choosing checkpoints during training |
| **Final test** | **`3000–3099`** | **used once, at the end** |

- **Intervals:** every result carries 95% intervals (episode bootstrap for agreement, Wilson for perfect-game counts).
- **Provenance:** every result records the git commit and library versions.

## 3. Independent Agents and Baselines

- **Agents:** 3 independently trained agents per environment (seeds 0, 1 and 2), 9 in total: `models/*_s1.pt` and `*_s2.pt`, with results in `results/<env>/seed<k>/`.
- **Hand rules:** one line each, written before any result was seen:
  - CartPole: push towards the side the pole is falling (pole angle plus its angular velocity). Its own score: 484.7.
  - Acrobot: energy pumping (apply torque in the direction the first link is swinging). Its own score: −500.
  - MountainCar: energy pumping (push in the direction the car is already moving). Its own score: −128.7.
- **Random policy:** included for scale.

## 4. Results — Held-out Final Test (3 agents × 100 games)

| Environment | Certified: same move | Certified: perfect | Tree d8: same move | Tree d8: perfect | Hand rule: same move | Hand rule: perfect |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| CartPole | 100.00% | **300 / 300** | 93.20% | 0 / 300 | 85.33% | 0 / 300 |
| Acrobot | 100.00% | **300 / 300** | 94.84% | 28 / 300 | 13.10% | 0 / 300 |
| MountainCar | 99.95% | **274 / 300** | 61.34% | 16 / 300 | 60.98% | 0 / 300 |

The random policy makes the same move about 50% of the time on CartPole and about 33% on Acrobot and MountainCar (3 actions).

## 5. Disagreement Analysis

Every mismatch is classed, in priority order, as one of:
- **float32 tie:** the network's two best outputs are equal up to float32 rounding
- **rare state:** an input outside the range seen during decompilation
- **close call:** the network's 10% least-sure steps
- **switch moment:** the original action changes within 2 steps
- **other**

Findings:
- **MountainCar certified misses:** all 35 are float32 ties. The network's two best outputs are exactly equal in 32-bit floats, so it takes the first; the program computes in 64-bit. They occur only on agents 1 and 2 (85/100 each; agent 0 is 100/100).
- **Trees fail at close calls:** on CartPole and Acrobot, tree mistakes are **4.6–5.6×** more common at close calls than their base rate.
- **Rounding fails at close calls:** errors from rounded coefficients are almost all close calls (95.7–100%).
- **Rounding cost:** 4-digit coefficients keep 89, 73 and 56 of 100 CartPole games perfect across the 3 agents; 3 digits keep 1–25.

## 6. Explorer App and Demo

`python cli.py app` starts the explorer:
- the network and the program play the same game side by side
- a mismatch timeline
- the results table and chart
- **live rounding and code editing, checked against the real network**

## 7. Status and Next Steps

| Item | Status |
| :--- | :--- |
| Held-out final test + 95% intervals + provenance | Done |
| 9 independent agents benchmarked | Done |
| Baselines (hand rule, random) | Done |
| Disagreement classification (incl. float32 ties) | Done |
| Explorer app + demo page | Done |
| Short **and** exact programs | **Open:** exact programs are thousands of AST nodes |

**Next week (Dec 7–13):**
- Shorten exact programs without losing exactness, using tighter bounds such as CROWN to prove more neurons foldable.
- Compare rounding with pruning as ways to shorten programs.
