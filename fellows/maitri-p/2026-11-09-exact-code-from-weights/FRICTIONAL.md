# Friction Log: Week 8 — Policy Decompilation: Exact Code from the Weights with Certified Folding

**Project:** RL_Environment — Policy Decompilation
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Nov 9 to Nov 15, 2026

---

## 1. Focus of the week

- Building a second, weight-based decompiler that reads the network instead of copying its behaviour. It sorts each ReLU neuron as dead, always on or switching, folds dead and always-on neurons away, and turns each switching neuron into one line of code ([`src/exact_decompiler.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/exact_decompiler.py)).
- Adding certified mode: interval bound propagation (IBP) proves a neuron is dead or always on for every input in a box, not only for the states seen in play.
- Building one shared evaluation protocol: decompile on game seeds `500–529`, test on unseen seeds `1000–1099`, and measure same move, perfect games, closed-loop score and program size in AST nodes ([`src/evaluate.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/evaluate.py)).
- A benchmark that runs every method under that protocol ([`benchmark.py`](https://github.com/maitripasale/policy-decompilation/blob/main/benchmark.py) → [`results/CartPole-v1_legacy-reinforce/`](https://github.com/maitripasale/policy-decompilation/tree/main/results/CartPole-v1_legacy-reinforce)).
- Rounding coefficients and simplifying neuron by neuron, to measure the trade-off between program size and faithfulness.

## 2. What was tried, and what was expected

- **Reading the weights instead of copying behaviour.** Expectation: a ReLU network is piecewise linear, so writing out its computation (rather than fitting a tree to its moves) should give code that makes the same move at every step, closing last week's gap of 0 of 100 perfect games.
- **Empirical folding from recorded play.** Expectation: neurons that never switched in recorded play could be removed safely, giving a smaller exact program.
- **Certified folding with interval bounds.** Expectation: proving a neuron's state over a whole input box would guarantee that folding never changes a decision, even in states that training never reached.
- **One protocol for every method.** Expectation: fixed decompile and test seeds, and the same four measures, would make the tree, weight-based and simplified programs directly comparable.
- **Rounding and neuron-by-neuron simplification.** Expectation: shrinking the exact program step by step would trace a smooth curve between size and faithfulness.

## 3. Points of resistance, and next steps taken

### Empirical folding removed a neuron that was only "always on" in recorded play
- **Resistance:** folding by play removed 1 dead and 5 always-on neurons. One of those always-on neurons switches off when the cart goes further left than training ever went, so the folded program differed from the network on 2 of 100 unseen games (98/100 perfect, 99.964% same move).
- **Next step:** added certified folding, which removes a neuron only if interval bound propagation proves it safe for every input in the box. On CartPole, no neuron could be proven dead or always on, so all 24 are kept. The program is larger (1,640 vs 1,354 AST nodes) but matches on **100/100 games, 100.000% of moves**: the first full match.

### The input box rests partly on assumptions
- **Resistance:** the proof only holds inside the box. Cart position and pole angle use the game's exact termination limits, but CartPole does not bound the speeds, so cart velocity `[-3, 3]` and pole angular velocity `[-3.5, 3.5]` are assumed.
- **Next step:** recorded the bounds and which are assumed in `results.json` (`bounds_note`), so the certificate's scope is stated next to the result.

### Rounding coefficients breaks exactness quickly
- **Resistance:** rounding the certified program's coefficients to 3 digits kept the size (1,640 nodes) but dropped perfect games to 88/100 (99.975% same move); 4 digits gave 97/100.
- **Next step:** kept full-precision coefficients for the exact program, and reported rounding as a measured trade-off rather than a free simplification.

### Neuron-by-neuron simplification is erratic
- **Resistance:** removing neurons one at a time does not shrink the program smoothly. Perfect games jump up and down as size falls (for example 46/100 after removing 3 neurons, but 86/100 after removing 9). Simplified all the way to one linear rule, it is 60 nodes, 95.96% same move and 0/100 perfect games.
- **Next step:** identified better simplification as the main open problem. Exact code is not yet readable code.

## 4. Understood now, and still unresolved

### Understood
- **Copying behaviour and reading the computation are different:** a decision tree copies what the agent does and tops out at about 97% of moves with 0 perfect games. Reading the weights rebuilds what the network computes.
- **Why exactness needs a proof:** a neuron that never switched in recorded play can still switch in states that play never reached. Only folding that is proven over the whole input box gives code that is exactly the network.
- **What 100/100 does and does not prove:** it shows the certified program and the network make the same move on 100 unseen games. It does not make the program readable (1,640 nodes), and it covers one environment and one agent.

### Unresolved (To Be Tested in Week 9)
- Whether the method generalises beyond CartPole: more environments, and networks whose correct rule is known in advance (planted programs).
- How to simplify the exact program into something readable without the erratic loss of perfect games.
- Whether tighter or proven speed bounds would let certification fold some neurons safely.

**Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md](README.md) · [results.json](https://github.com/maitripasale/policy-decompilation/blob/main/results/CartPole-v1_legacy-reinforce/results.json)
