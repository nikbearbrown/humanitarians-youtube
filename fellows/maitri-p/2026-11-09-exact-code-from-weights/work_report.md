# Week 8: Policy Decompilation — Exact Code from the Weights: Neuron Folding, Interval Bounds and a Shared Benchmark

- **Week:** 9–15 Nov 2026
- **Group:** RL Environment
- **Project:** Policy Decompilation
- **Primary systems investigated:** Weight-Based (Mechanistic) Decompiler, Dead / Always-On / Switching Neurons, Interval Bound Propagation, Certified vs Empirical Folding, Shared Evaluation Protocol, Rounding and Simplification
- **Code:** [maitripasale/policy-decompilation](https://github.com/maitripasale/policy-decompilation)
- **Progress video:** [Progress Video](https://drive.google.com/file/d/193mdNzL4ST5JFf3lXA_tfi_-2rA6iPBy/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## 1. Introduction

Last week (Nov 2–8), decision-tree code fitted to the CartPole agent's behaviour made the same move as the agent on 95.91% of unseen steps. But **0 of 100 games matched at every step**, and that full match is the project's goal.

This week took a different route: instead of copying behaviour, a second decompiler **reads the weights** and writes the network's computation out as code. The week covered four streams:

1. A weight-based decompiler with empirical folding ([`src/exact_decompiler.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/exact_decompiler.py)).
2. Certified folding with interval bound propagation (same file).
3. One shared evaluation protocol and a benchmark of every method ([`src/evaluate.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/evaluate.py), [`benchmark.py`](https://github.com/maitripasale/policy-decompilation/blob/main/benchmark.py)).
4. Experiments with coefficient rounding and neuron-by-neuron simplification.

The main outcome: **certified weight-based decompilation matches the agent on 100 of 100 unseen games, at every step (100.000%)**, the first full match. The exact program is 1,640 AST nodes, so exact is not yet readable, and this is one environment and one agent.

## 2. Weight-based Decompiler

The policy is a `4 → 16 → 8 → 2` ReLU network (24 hidden neurons). Because each ReLU neuron is either off or linear, the decompiler sorts every neuron into one of three classes:

| Class | Meaning | What the decompiler does |
| :--- | :--- | :--- |
| Dead | never fires | removed |
| Always on | always in its linear part | merged into the next layer as a plain linear term |
| Switching | sometimes on, sometimes off | becomes one line of code (an `if` on its pre-activation) |

**Empirical folding** decides the classes from recorded play (decompile seeds `500–529`). It folded 1 dead and 5 always-on neurons, leaving 18 switching neurons and a 1,354-node program.

## 3. Certified Folding

Empirical folding only knows the states it has seen. **Certified mode** uses interval bound propagation (IBP): it pushes the whole input box through the network and folds a neuron only if it is *proven* dead or always on for every input in that box.

- **Box:** cart position and pole angle use CartPole's exact termination limits. Cart velocity `[-3, 3]` and pole angular velocity `[-3.5, 3.5]` are **assumed**, because the game does not bound them (recorded in `results.json`).
- **Result on CartPole:** no neuron could be proven dead or always on, so all 24 are kept. The program grows to 1,640 nodes, but it is exactly the network.

## 4. Evaluation Protocol and Benchmark

Every method is decompiled on game seeds `500–529` and tested on **100 unseen games, seeds `1000–1099`** (47,799 steps). It is measured on:
- same move (% of steps)
- perfect games (out of 100)
- closed-loop agreement and score
- program size in AST nodes

Selected results ([full table](https://github.com/maitripasale/policy-decompilation/blob/main/results/CartPole-v1_legacy-reinforce/results.json)):

| Method | AST nodes | Same move | Perfect games |
| :--- | ---: | ---: | ---: |
| Decision tree, depth 6 | 191 | 96.98% | 0 / 100 |
| Weights, empirical folding | 1,354 | 99.964% | 98 / 100 |
| **Weights, certified folding** | **1,640** | **100.000%** | **100 / 100** |
| Certified, 4-digit coefficients | 1,640 | 99.994% | 97 / 100 |
| Certified, 3-digit coefficients | 1,640 | 99.975% | 88 / 100 |
| Simplified to one linear rule | 60 | 95.96% | 0 / 100 |

The original agent scores 477.99 on these games, and the certified program also scores 477.99.

## 5. Rounding and Simplification

- **Rounding** coefficients keeps the size the same but loses exactness quickly: 97/100 perfect games with 4 digits, 88/100 with 3 digits.
- **Neuron-by-neuron simplification** is erratic. Perfect games do not fall smoothly as the program shrinks (46/100 after removing 3 neurons, 86/100 after removing 9, 6/100 after removing 21). At one linear rule (60 nodes), it is back to tree-like faithfulness: 95.96% same move and 0 perfect games.

## 6. Status and Next Steps

| Item | Status |
| :--- | :--- |
| Weight-based decompiler (empirical) | Done: 98/100 perfect |
| Certified folding (IBP) | Done: **100/100 perfect, 100.000%** |
| Shared evaluation protocol + benchmark | Done |
| Readable exact program | **Open:** 1,640 nodes; simplification is erratic |
| Other environments / known-rule networks | **Not started** |

**Next week (Nov 16–22):**
- Check that the method is not CartPole-specific by running it on more environments, and on networks whose correct rule is known in advance.
- Work on better simplification, the main open problem.
