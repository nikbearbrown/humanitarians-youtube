# Friction Log: Week 13 — Policy Decompilation: Small Copies, Exact Code

**Project:** RL_Environment — Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Dec 14 to Dec 20, 2026

---

## 1. Focus of the week

- **Why exact code won't shrink:** checking how many neurons switch on and off on the states CartPole and Acrobot agents actually visit.
- **Small copies:** training 4–16 neuron networks to make the same moves as each agent (DAgger imitation), then turning each copy into exact code with the certified method.
- **Benchmark:** re-running the full benchmark on all 9 agents with the small copies included.
- **Explorer, demo and report:** adding the small copies to the explorer and the demo, and writing the final project report.

## 2. What was tried, and what was expected

- **Counting switching neurons on visited states only.** Expectation: if many neurons stay fixed on the states that matter, folding could still shorten the code.
- **Distillation into small networks.** Expectation: exact code is about as long as the network, so a much smaller network that copies the agent should give much shorter exact code.
- **DAgger rounds instead of one round of imitation.** Expectation: labelling the states the small network reaches after its own mistakes would keep it from drifting away from the agent during a game.
- **Several sizes per game (4 to 16 neurons).** Expectation: show the trade-off between code length and how closely the copy follows the agent.

## 3. Points of resistance, and next steps taken

### Exact code for CartPole and Acrobot is already near its minimum
- **Resistance:** even on visited states, 22–24 of 24 CartPole neurons and 51–64 of 64 Acrobot neurons switch on and off, so no proof can fold them.
- **Next step:** stopped trying to shorten the original network's code, and changed the network instead: small copies trained to imitate each agent.

### Short code is exact for the copy, not the agent
- **Resistance:** the copy's code is proven equal to the copy, but the copy agrees with the original on 95–99.5% of moves, not 100%.
- **Next step:** report it as "copies the agent on X% of moves", and keep the certified exact code of the original as the only exact claim.

### The smallest copies lose whole games
- **Resistance:** 4-neuron copies still play well, but copy a whole game perfectly only rarely (for example 6/300 on CartPole).
- **Next step:** use 8 neurons for CartPole and 16 for Acrobot and MountainCar as the main results, and report every size in the benchmark.

## 4 Understood now, and still unresolved

### Understood
- **Exact code is as long as the network needs:** CartPole and Acrobot use nearly every neuron, so their exact code can't get shorter without changing the network.
- **Small copies give short code that still plays well:** CartPole 1,650 → ~390 (99.54% same move, 500 every game), Acrobot ~9,800 → ~1,210 (97.16%), MountainCar v2 ~700 (98.97%, flag reached on all agents; the depth-8 tree fails on 2 of 3).
- **A proof about a copy is not a proof about the agent:** the copy's code is exact for the copy only.

### Unresolved
- Whether training sparse or pruned networks from the start gives short exact code for the agent itself.
- Where certified methods stop scaling on bigger environments (e.g. MiniGrid, LunarLander).
- How to make exact code readable, for example by naming neurons by what they detect.
- Whether a person predicts the agent better from 4-neuron code than from a decision tree.

**Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md](README.md) · [FINAL_REPORT.md](https://github.com/maitripasale/policy-decompilation/blob/main/FINAL_REPORT.md) · [results/SUMMARY.md](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md)
