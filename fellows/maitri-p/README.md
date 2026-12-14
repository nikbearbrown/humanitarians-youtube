# Maitri Pasale. — Humanitarians AI Fellow

**Agreement end date (per Fellows roster):** January 31, 2027

- **Role:** AI Software Engineer
- **Project:** RL_Environment — Pi agent memory, then Policy Decompilation for Optimus
- **Repository:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/maitri-p
- **GitHub:** [@maitripasale](https://github.com/maitripasale)
- **Supervisors:** Dev Shah, Dhruv Patel, Shilpa V G

## Research question

Can an AI agent carry **lessons from earlier sessions** into new ones, and does
that memory make it work better in a way that is *measured* rather than assumed?

Pi starts every session from zero. This project gives it an external memory of
lessons saved from practice runs, then compares fresh runs with and without
those lessons on questions it has never seen. In Week 5 the work moved to a new
track: Policy Decompilation, turning a small trained model's choices into
readable rules.

## Project work

| Week | Work | Result | Evidence | Log |
|---|---|---|---|---|
| [21–27 Sep](./2026-09-21-project-pi-week1-onboarding/) | How Pi works | Mapped Pi's prompt → tool → result loop and where memory could fit; added a Jupyter tool so Pi can run Python. | [drive](https://drive.google.com/drive/folders/1mainiFrl4-LOSw0kgNHxgwPRx3mCKdC_) · [code](https://github.com/maitripasale/pi-memory-search/blob/main/extensions/jupyter-repl.ts) | [log](./2026-09-21-project-pi-week1-onboarding/FRICTIONAL.md) |
| [28 Sep – 4 Oct](./2026-09-28-project-pi-agent-memory/) | Memory systems | Scoped two memory types — procedural (how to do it) and metacognitive (what went wrong) — and how to evaluate them. | [drive](https://drive.google.com/drive/folders/18lEGqobYIRiYHgXF4oMB68NmZFddJH3V) · [code](https://github.com/maitripasale/pi-memory-search/blob/main/search_research/memory.py) | [log](./2026-09-28-project-pi-agent-memory/FRICTIONAL.md) |
| [5–11 Oct](./2026-10-05-project-pi-memory-pilot/) | Memory pilot | 3 practice → 6 unseen questions, four conditions. All answers correct; mean tool calls 6.00 / 4.33 / 5.00 / 6.83. Fixed a scoring bug across all conditions. | [drive](https://drive.google.com/drive/folders/1OIblBvPv67TWI_ix_2MRl98TlqTI9bzN) · [report](https://github.com/maitripasale/pi-memory-search/blob/main/search_research/MULTIHOP_EXPERIMENT.md) | [log](./2026-10-05-project-pi-memory-pilot/FRICTIONAL.md) |
| [12–18 Oct](./2026-10-12-project-pi-memory-task-review/) | Task-level review | One hard task (12 calls, 2 errors → 3 calls with memory) drove most of the gain. Retrieving a lesson at the right time matters as much as storing it. | [drive](https://drive.google.com/drive/folders/1UO2dYgzjzEDvV-CASwsnMpC9BqfFAqqt) · [analysis](https://github.com/maitripasale/pi-memory-search/blob/main/search_research/WEEK3_ANALYSIS.md) | [log](./2026-10-12-project-pi-memory-task-review/FRICTIONAL.md) |
| [19–25 Oct](./2026-10-19-project-policy-decompilation-scope/) | Policy Decompilation scope | Chose first measures: action agreement, task performance, rule simplicity. Scoping only — no model trained yet. | [drive](https://drive.google.com/drive/folders/1pJitpxHlOK22vwyq9DDNVPpdGVnMnJp3) | [log](./2026-10-19-project-policy-decompilation-scope/FRICTIONAL.md) |
| [26 Oct – 1 Nov](./2026-10-26-cartpole-agent-tracing/) | Policy Decompilation baseline | Small ReLU policy (234 parameters, 24 neurons) trained with REINFORCE; tracer records state, action and all 24 activations every step; some neurons never switch. No rules extracted yet. | drive pending · [code](https://github.com/maitripasale/policy-decompilation) | [log](./2026-10-26-cartpole-agent-tracing/FRICTIONAL.md) |
| [2–8 Nov](./2026-11-02-project-policy-decompilation-cartpole/) | Policy Decompilation on CartPole | Trained agent (477.99 / 500) → if/else code → hand-built network. Code and rebuilt network identical on 10,000 / 10,000 steps; 95.91% same move as the original on 100 unseen games. Full match: 0 of 100 games yet. | drive pending | [log](./2026-11-02-project-policy-decompilation-cartpole/FRICTIONAL.md) |
| [9–15 Nov](./2026-11-09-exact-code-from-weights/) | Exact code from the weights | Weight-based decompiler with certified folding (interval bounds): 100.000% same move, 100/100 unseen games — first full match (best tree 96.98%, 0/100). Exact program is 1,640 nodes, not yet readable. | drive pending · [results](https://github.com/maitripasale/policy-decompilation/blob/main/results/CartPole-v1_legacy-reinforce/results.json) | [log](./2026-11-09-exact-code-from-weights/FRICTIONAL.md) |
| [23–29 Nov](./2026-11-23-project-policy-decompilation-three-envs/) | Three environments | Seeded SB3 training (bit-identical retrain). Certified code 100/100 unseen games in CartPole, Acrobot and MountainCar (best tree 0, 2, 22). Planted rules: exact on 20,000 box samples; both linear rules recovered (cosine 1.0000). One agent per environment so far. | drive pending · [summary](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md) | [log](./2026-11-23-project-policy-decompilation-three-envs/FRICTIONAL.md) |
| [30 Nov – 6 Dec](./2026-11-30-fair-evaluation-explorer/) | Fair evaluation and explorer | Held-out final test, 9 independent agents, baselines written in advance, 95% intervals. Certified code 300/300 perfect in CartPole and Acrobot, 274/300 in MountainCar (all 35 misses are float32 ties). Best tree 0 / 28 / 16; hand rules 0. Explorer app + [interactive demo](https://claude.ai/artifact/D3uiXrGXMeerFSDRgfZ2Je). | drive pending · [summary](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md) | [log](./2026-11-30-fair-evaluation-explorer/FRICTIONAL.md) |
| [7–13 Dec](./2026-12-07-shorter-proven-code/) | Shorter proven code | Tighter (CROWN-style) bounds: MountainCar exact code 34–72% shorter, still exact. Certified one-line rules decide 65–96% / 30–50% / 3–9% of states (MountainCar / CartPole / Acrobot). MountainCar v2: all 3 agents reach the flag, 300/300 held-out. CartPole and Acrobot code near its minimum. | drive pending · [summary](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md) | [log](./2026-12-07-shorter-proven-code/FRICTIONAL.md) |

**One repetition per condition** — the pilot numbers are early signals, not a proven improvement.

## STEM Topics

| Week | Topic | Evidence | Log |
|---|---|---|---|
| [21–27 Sep](./2026-09-21-noise-cancelling-headphones/) | Noise cancellation | [drive](https://drive.google.com/drive/folders/1mainiFrl4-LOSw0kgNHxgwPRx3mCKdC_) | [log](./2026-09-21-noise-cancelling-headphones/FRICTIONAL.md) |
| [28 Sep – 4 Oct](./2026-09-28-agents-use-tools/) | How agents use tools | [drive](https://drive.google.com/drive/folders/18lEGqobYIRiYHgXF4oMB68NmZFddJH3V) | [log](./2026-09-28-agents-use-tools/FRICTIONAL.md) |
| [5–11 Oct](./2026-10-05-dynamodb-hot-partition/) | DynamoDB hot partitions | [drive](https://drive.google.com/drive/folders/1OIblBvPv67TWI_ix_2MRl98TlqTI9bzN) | [log](./2026-10-05-dynamodb-hot-partition/FRICTIONAL.md) |
| [12–18 Oct](./2026-10-12-lambda-cold-start/) | AWS Lambda cold starts | [drive](https://drive.google.com/drive/folders/1UO2dYgzjzEDvV-CASwsnMpC9BqfFAqqt) | [log](./2026-10-12-lambda-cold-start/FRICTIONAL.md) |
| [19–25 Oct](./2026-10-19-gps-how-it-works/) | How GPS works | [drive](https://drive.google.com/drive/folders/1pJitpxHlOK22vwyq9DDNVPpdGVnMnJp3) | [log](./2026-10-19-gps-how-it-works/FRICTIONAL.md) |
| [26 Oct – 1 Nov](./2026-10-26-face-unlock/) | How your phone recognizes your face | drive pending | [log](./2026-10-26-face-unlock/FRICTIONAL.md) |
| [2–8 Nov](./2026-11-02-ai-energy-footprint/) | AI's energy footprint | drive pending | [log](./2026-11-02-ai-energy-footprint/FRICTIONAL.md) |
| [9–15 Nov](./2026-11-09-website-load-balancing/) | How one website handles millions of users | drive pending | [log](./2026-11-09-website-load-balancing/FRICTIONAL.md) |
| [7–13 Dec](./2026-12-07-data-centre-failover/) | How apps stay up when a data centre goes down | drive pending | [log](./2026-12-07-data-centre-failover/FRICTIONAL.md) |

## Next steps

- Set up a small, reproducible Policy Decompilation baseline — a trained model on CartPole.
- Record the model's decisions across states and extract a first set of readable rules.
- Compare the rules with the model on action agreement, task performance and simplicity; document where they fail.
- Use the findings to define what this can explain about model behavior before applying it to Optimus.

## Hours and renewal

- [Weekly hours](HOURS.md)
- [Renewal request](./renewal-requests/Renewal-Request.md)
