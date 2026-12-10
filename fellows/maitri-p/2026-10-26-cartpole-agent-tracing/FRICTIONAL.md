# Friction Log: Week 6 - Policy Decompilation: Trained CartPole Baseline and Full Activation Recording

**Project:** RL_Environment - Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Oct 26 to Nov 1, 2026

---

## 1. Focus of the week

- Designing a small, fully traceable ReLU policy network for CartPole: `4 → 16 → 8 → 2`, 234 parameters, 24 hidden neurons ([`src/policy.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/policy.py)).
- Writing REINFORCE (policy-gradient) training and training the first agent ([`src/train.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/train.py)).
- Building a rollout tracer that records the state, action and every hidden-neuron activation on every step ([`src/tracer.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/tracer.py) → `data/trajectories.npz`).
- A first neuron co-activation analysis: which neurons fire together and which never switch ([`src/correlations.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/correlations.py) → `artifacts/neuron_correlations.png`).
- Unit tests for the policy, tracer, correlation analysis and edge cases ([`tests/`](https://github.com/maitripasale/policy-decompilation/tree/main/tests)).

## 2. What was tried, and what was expected

- **A deliberately small ReLU network.** Expectation: with only 24 hidden neurons and ReLU activations, every neuron is either off or linear, so the policy is piecewise linear and its decisions can in principle be written as linear rules switched by which neurons are on.
- **REINFORCE for training.** Expectation: plain policy gradient is simple enough to read end to end, and is sufficient to train an agent that balances the pole, giving a real policy to decompile rather than a hand-made one.
- **Recording everything, not just actions.** Expectation: saving the state, action and all 24 activations per step would give one fixed dataset that any later rule-extraction method can be checked against, instead of re-running the agent for every experiment.
- **Co-activation analysis before any rule extraction.** Expectation: seeing which neurons move together, and which never switch, would show early whether the network has structure worth exploiting.

## 3. Points of resistance, and next steps taken

### Retraining did not reproduce the saved checkpoint
- **Resistance:** running `train.py` again does not produce the exact saved checkpoint. An extra fine-tuning pass was run after the main training and was not recorded, so the saved model cannot be regenerated from the script alone.
- **Next step:** logged it as a known limitation for this week and kept using the saved checkpoint so all recordings refer to the same agent. Planned fix: seeded, config-driven training so every checkpoint can be rebuilt from its configuration.

### Some neurons never switched during play
- **Resistance:** the co-activation analysis showed neurons that stayed fixed (always on or always off) throughout the recorded games. This is not an error, but it means the 24-neuron count overstates how much of the network is actually doing work.
- **Next step:** recorded it as the first sign that parts of the network can be folded away, and kept every neuron in the recordings so that any later simplification can be checked against the full data.

## 4. Understood now, and still unresolved

### Understood
- **Why ReLU makes decompilation possible:** each ReLU neuron is either off (output zero) or a straight line, so the whole network is piecewise linear; its decisions are linear rules switched by which neurons are on.
- **Why recording every activation matters:** a single recorded dataset of states, actions and all 24 activations lets any rule-extraction method be checked on exactly the same data.
- **What the recordings do and do not prove:** they show the network has structure (some neurons never switch); they do not show that readable code can copy the network, because no rules have been extracted yet.

### Unresolved (To Be Tested in Week 7)
- Whether short, readable if/else rules fitted to the recorded decisions make the same move as the agent, and how often.
- Whether a network rebuilt from those rules behaves like the original on games it has never seen.
- Reproducibility: replacing the unrecorded fine-tuning pass with seeded, config-driven training.

**Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md](README.md) · [policy-decompilation repo](https://github.com/maitripasale/policy-decompilation)
