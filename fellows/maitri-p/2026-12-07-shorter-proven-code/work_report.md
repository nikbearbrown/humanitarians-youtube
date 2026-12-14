# Week 12: Policy Decompilation — Shorter Proven Code: Tighter Bounds, Certified Rules, MountainCar Retrain and a Region Map

- **Week:** 7 – 13 Dec 2026
- **Group:** RL Environment
- **Project:** Policy Decompilation
- **Primary systems investigated:** CROWN-style Linear Bound Propagation, Certified Decision Regions (Input-Space Splitting), Size-Aware Neuron Folding, MountainCar DQN Retraining (v2), Region Map and Versioned Agents in the Explorer
- **Code:** [maitripasale/policy-decompilation](https://github.com/maitripasale/policy-decompilation)
- **Results:** [results/SUMMARY.md](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md)
- **Progress video:** link pending
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## 1. Introduction

Last week (30 Nov – 6 Dec) ended with a clear gap: certified code matched the network on **300/300** held-out games in CartPole and Acrobot and **274/300** in MountainCar, but the exact programs were long: **1,650** (CartPole), **9,837** (Acrobot) and **6,473** (MountainCar) AST nodes. Two of the three MountainCar agents had also barely learned the task. "Exact" was solved; "short and exact" was not.

This week attacked that gap without giving up the proof. Five streams:

1. **Tighter bounds:** a CROWN-style linear bound method that proves more neurons are always on or always off, so they fold out of the code.
2. **Certified rules:** split the input space into regions, and wherever the network provably always picks one action, answer with a one-line rule.
3. **MountainCar retrain (v2):** longer training with the same network, all three agents reported.
4. **Explorer:** a Region map tab and a MountainCar v2 tab.
5. **Testing and reproducibility:** 25 new tests (104 total) and a full re-run of all 12 agents.

Main outcomes:
- **MountainCar exact code got 34–72% shorter** and stays exact.
- **A single proven rule decides 65–96% of MountainCar states**, 30–50% on CartPole and 3–9% on Acrobot.
- **MountainCar v2 agents all reach the flag, and certified code now matches 300/300 held-out games** (was 274/300).
- **Negative result:** CartPole and Acrobot exact code could not be shortened. These agents use nearly every neuron even on the states they visit, so their exact code is already close to its minimum.

## 2. Tighter Bounds (CROWN-style)

Certified mode folds a neuron only when it is **proven** dead or always on for every input in the box. Interval bounds are simple but loose in the second layer, so many neurons look "switching" when they are not.

- **Method:** backward linear relaxation (CROWN / DeepPoly style). Each unstable ReLU is replaced by a linear upper and lower bound, and the bounds are pushed back to the input box.
- **Safety:** the result is intersected with the interval bounds, so it is **never looser**. A test checks this on random networks.
- **Size-aware folding:** inlining an always-on neuron copies its formula into every neuron after it, which can make code *longer*. It happened on Acrobot seed 2 (9,809 → 9,975 nodes). Now a proven neuron is inlined only if that shortens the code, so the new code is never longer than before.

**Switching neurons and exact code size (interval bounds → tighter bounds):**

| Environment | Seed | Switching neurons | Exact code, AST nodes | Change |
| :--- | :---: | :---: | :---: | ---: |
| MountainCar | 0 | 52 → 31 | 6,473 → 2,930 | **−55%** |
| MountainCar | 1 | 45 → 36 | 5,592 → 3,689 | **−34%** |
| MountainCar | 2 | 28 → 15 | 2,692 → 750 | **−72%** |
| CartPole | 0 / 1 / 2 | 24 → 24 | 1,650 / 1,650 / 1,656 | 0% |
| Acrobot | 0 / 1 / 2 | 64 → 64 (seed 2: 62) | 9,837 / 9,805 / 9,809 | 0% |

Tighter bounds help where neurons are stable over the whole box (MountainCar's 2-input box). On CartPole and Acrobot every neuron still switches somewhere in the box.

## 3. Certified Rules

**Idea:** most states are not close calls. In a large part of the input space, the network always picks the same action, and if that can be *proven* for a region, the program can answer there in one line.

- **Splitting:** the input box is split step by step. The region holding the most visited states is cut next, at its midpoint or at the quartiles of the states inside it, along the feature that leaves the fewest states undecided.
- **Proof per region:** the linear bounds give an upper bound on every gap "score of action b minus score of action a". If action a wins by more than a safety margin (1e-4) everywhere in the region, the region becomes `return a`. The margin keeps float32 rounding from turning a proven win into a tie.
- **Program shape:** an if/else tree of proven rules in front of one shared exact formula. Anything not covered by a rule falls through to the formula.
- **Same guarantee:** exact on the whole input box, as in certified mode. Visited states only choose *where* to split; they never decide correctness.

**Results (test seeds; decided = share of visited states answered by a rule):**

| Environment | Seed | Proven rules | Regions | Program, AST nodes | Decided (test) | Decided (final test) |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| MountainCar | 0 | 144 | 222 | 5,298 | **96.0%** | 95.8% |
| MountainCar | 1 | 43 | 103 | 4,877 | 65.1% | 65.1% |
| MountainCar | 2 | 92 | 162 | 2,536 | 86.0% | 85.6% |
| CartPole | 0 | 46 | 124 | 3,114 | 35.6% | 36.5% |
| CartPole | 1 | 82 | 186 | 3,754 | 49.6% | 49.6% |
| CartPole | 2 | 54 | 149 | 3,402 | 29.6% | 30.2% |
| Acrobot | 0 | 8 | 46 | 10,401 | 2.5% | 2.8% |
| Acrobot | 1 | 20 | 94 | 10,941 | 9.1% | 8.1% |
| Acrobot | 2 | 10 | 55 | 10,483 | 5.6% | 5.9% |

**Held-out final test (3 agents × 100 games):** the rules programs match the network exactly as certified code does: CartPole **300/300**, Acrobot **300/300**, MountainCar **274/300** (the same 26 float32-tie games as last week).

**What this does NOT show:** the rules program is longer *in total* (rules plus formula). "Most moves are explained by one proven line" is not the same as "the code is shorter". Acrobot's 6 inputs make regions hard to prove.

**What did not work first:** giving each region its *own* short formula, instead of one shared formula. On CartPole the code grew from **1,650 to 66,000** nodes at 64 regions, because each region still needed nearly every neuron. Replaced by shared formula + rules.

## 4. Can CartPole and Acrobot Exact Code Get Shorter?

Two tests, both negative:

1. **Fold only where the formula is used** (outside the proven rules). Those leftover regions cover **86%** of CartPole's box and **100%** of Acrobot's. **0** neurons are fixed across them.
2. **Certify only over the states the agent visits** (no safety margin):
   - CartPole: 22–24 of 24 neurons still switch (1,650 → ~1,556 nodes at best).
   - Acrobot: 51–64 of 64 still switch. Only seed 2 drops, 9,809 → 7,192, and only with no margin.

**Finding:** these agents use nearly every neuron on the states they actually visit, so their exact code is already close to its minimum size, about the network's parameter count. Shorter code for them needs either a lossy step (rounding, simplification) or a network **trained to be sparse**.

## 5. MountainCar Retrain (v2)

**Why:** v1 agent 1 never reached the flag (−200 on every game) and agent 2 only partly (−185). The reward is sparse (−1 every step until the flag), so random exploration finds the goal only by luck. The RL Zoo settings were tuned for a 256×256 network, and ours is 32×32.

**What changed:** same 32×32 network and same RL Zoo settings, but **400k training steps instead of 150k**, and exploration over the first 100k steps (fraction 0.25) instead of 30k. Settings were fixed **before** training, and all three seeds are reported whatever the outcome. v1 is kept unchanged.

| Agent | v1 test return | v2 test return | v2 certified, held-out |
| :---: | ---: | ---: | ---: |
| 0 | −138.3 | **−109.2** | 100 / 100 |
| 1 | −200.0 | **−132.7** | 100 / 100 |
| 2 | −185.3 | **−102.4** | 100 / 100 |
| **Pooled** | | | **300 / 300** (v1: 274 / 300) |

- All three v2 agents reach the flag.
- The float32-tie misses disappear: they came from the poorly trained agents.
- Decision tree (depth 8) on v2, held-out: 61.46%, 26/300 perfect.
- **Caveat:** training is still bumpy (evaluation scores jump between checkpoints), and the best checkpoint is chosen on the training-evaluation seeds (2000–2019), never on test seeds.

## 6. Explorer App

`python cli.py app` now adds:

- **Region map tab:** colours the input space by which action is taken. Solid colour means a proven one-line rule decides there; faint colour means the exact formula decides (showing the network's choice). Dots are the states the agent visits.
  - Any two features can be picked as axes. The others are held at their median, so this is a 2D slice for CartPole and Acrobot.
  - MountainCar has exactly 2 inputs, so its map is the full picture.
  - The map is read straight from the saved, benchmarked program, so it always shows exactly the code that was tested.
- **MountainCar v2 tab:** the retrained agents, with replay, results, region map and code. Any retrained version saved in its own results folder appears as its own tab automatically.
- **Results and chart:** the two new methods appear next to the old ones.

## 7. Testing and Reproducibility

- **25 new tests, 104 in total, all passing.** They check:
  - the linear bounds are sound (checked on 20,000 random points) and never looser than interval bounds
  - the action-gap bounds are sound
  - every proven rule region really always gives that action
  - rules and tight programs match the network everywhere in the box
  - the tight formula is never longer than before
  - the region map parser and API, and the v2 tab
- **Full re-run of all 12 agents** (9 original + 3 v2): every earlier number reproduced exactly (0 changed rows), compared against a backup of last week's results.

## 8. Status and Next Steps

| Item | Status |
| :--- | :--- |
| Tighter (CROWN-style) bounds, never looser | Done |
| Size-aware folding (never longer) | Done |
| Certified rules + exact fallback | Done |
| MountainCar retrain (v2), all agents reach the goal | Done |
| Region map + v2 in the explorer | Done |
| Shorter exact code on MountainCar | **Done (34–72%)** |
| Shorter exact code on CartPole / Acrobot | **Open:** near minimum for these networks |

**Next week (14 – 20 Dec):**
- Train **sparser networks** (pruning or L1 penalty during training), so the exact code can be short from the start, and measure the trade-off with agent performance.
- Compare sparse training with rounding and simplification on size vs faithfulness.
- Start a larger environment (MiniGrid) to test whether the method scales.