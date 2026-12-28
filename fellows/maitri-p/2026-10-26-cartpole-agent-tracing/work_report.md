# Week 6: Policy Decompilation — CartPole Baseline: Policy Network, Training, Decision Recording and Neuron Analysis

- **Week:** 26 Oct – 1 Nov 2026
- **Group:** RL Environment
- **Project:** Policy Decompilation
- **Primary systems investigated:** ReLU Policy Network Design, REINFORCE Training on CartPole, Rollout Tracer, Neuron Co-activation Analysis, Unit Tests
- **Code:** [maitripasale/policy-decompilation](https://github.com/maitripasale/policy-decompilation)
- **Progress video:** [Progress Video](https://drive.google.com/file/d/1g368eNM78AG_MzWLOeG5Qq20uoddbQ4R/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## 1. Introduction

The week turned the scope into a working baseline on CartPole. A small ReLU policy (4 inputs → 16 → 8 → 2 actions, 234 parameters) was trained with REINFORCE, and a tracer now records every state, action and hidden-neuron activation per step. A co-activation analysis showed which neurons fire together and that some never switch during play, the first sign that parts of a network can be removed without changing its behaviour. Retraining did not reproduce the saved checkpoint exactly, which was logged as a limitation.

1. A small ReLU policy network for CartPole, designed to be fully traceable ([`src/policy.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/policy.py)).
2. REINFORCE training of the first agent ([`src/train.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/train.py)).
3. A rollout tracer that saves the state, action and every hidden activation at each step ([`src/tracer.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/tracer.py)).
4. A first neuron co-activation analysis ([`src/correlations.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/correlations.py)), plus unit tests.

The main outcome is deliberately narrow: **a trained agent and a complete recording of its internals now exist.** No rules have been extracted yet, so nothing has been measured about how well code can copy the network.

## 2. Policy Network

- **Shape.** `InterpretablePolicy` has 4 inputs (cart position, cart velocity, pole angle and pole angular velocity), two ReLU hidden layers of 16 and 8 neurons, and 2 action logits (push left or push right).
- **Size.** 234 parameters (`4·16+16` + `16·8+8` + `8·2+2`) and 24 hidden neurons.
- **Why ReLU.** Each neuron is either off (zero) or linear in its input, so the network is piecewise linear. Each decision is a linear rule, and which neurons are on picks the rule. This is what makes it possible to extract readable rules.
- **Traceability.** `forward_with_activations()` returns the values before and after ReLU for both hidden layers, along with the logits, so the tracer can see everything inside the network.

## 3. REINFORCE Training

[`train.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/train.py) implements batched policy gradient (REINFORCE):
- Episodes are collected in batches of 8 (`batch_episodes=8`).
- Returns are discounted with `gamma=0.99`.
- The policy is updated with Adam (`lr=3e-3`), starting from seed 42.
- During training, the policy is evaluated deterministically on held-out reset seeds.

Status: the first agent is trained and saved. **Limitation:** an extra fine-tuning pass was run after training and was not recorded. Re-running `train.py` therefore does not reproduce the saved checkpoint exactly (see [FRICTIONAL.md](FRICTIONAL.md)).

## 4. Rollout Tracer

[`tracer.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/tracer.py) plays games with the trained agent and records, for every step:

| Field | Content |
| :--- | :--- |
| State | 4 CartPole observations |
| Action | push left / push right |
| Activations | all 24 hidden neurons (16 + 8), before and after ReLU |

The dataset is saved as a compressed file, `data/trajectories.npz`. It is the shared ground truth for every later rule-extraction method, since any extracted rule set can be checked against the same recorded steps.

## 5. Neuron Co-activation Analysis

[`correlations.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/correlations.py) computes how strongly each pair of neurons moves together, and how strongly each neuron moves with the chosen action. It plots both to `artifacts/neuron_correlations.png`.

Finding: **some neurons never switched during recorded play** (they were always on or always off). This is the first sign that parts of the network can be folded away when it is turned into rules. So far it is an observation, not yet a simplification.

## 6. Tests

Unit tests in [`tests/`](https://github.com/maitripasale/policy-decompilation/tree/main/tests) cover the policy (shapes and activation outputs), the tracer (recorded fields), the correlation analysis, and edge cases.

## 7. Status and Next Steps

| Item | Status |
| :--- | :--- |
| Policy network (234 params, 24 neurons) | Done |
| First trained agent | Done (checkpoint not exactly reproducible) |
| Full activation recording | Done: `data/trajectories.npz` |
| Co-activation analysis | Done: some neurons never switch |
| Rules extracted / fidelity measured | **Not started** |

**Next week (Nov 2–8):**
- Fit readable if/else rules to the recorded decisions.
- Rebuild a network from those rules, and test it against the original on unseen games (the CartPole demo).
- Replace the unrecorded fine-tuning pass with seeded, config-driven training.

