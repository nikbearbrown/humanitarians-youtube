# Friction Log: Week 13 STEM — How Reinforcement Learning Learns by Trial

**Topic:** Machine learning — reinforcement learning, Q-learning, exploration vs exploitation  
**Video:** [beat_sheet.json](beat_sheet.json) · [README.md](README.md) · [demo code](code/qlearn_grid.py)  
**Report Week:** Dec 14 to Dec 20, 2026

---

## 1. Focus of the week

- A short STEM explainer (under 1:20) for a general audience: how an agent learns without being given the answers.
- Showing it working, not just explaining it: a small Q-learning grid world, run locally, with every number in the video taken from its output ([code/results.json](code/results.json)).
- Producing it in 16:9 and native 9:16 with the Brutalist toolkit, and checking each claim against the demo output and the standard textbook ([FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md)).

## 2. What was tried, and what was expected

- **A working demo instead of theory:** a 5×5 grid, 3 walls, +10 at the goal, −1 for a wall, −0.1 per step, seeded so it reproduces exactly. Expectation: real before-and-after numbers would show learning more convincingly than a diagram.
- **One loop for the whole algorithm:** see state → pick move → get reward → update table. Expectation: the viewer would hold the full method in four steps.
- **Explore, then exploit:** random moves at first, fewer over time. Expectation: the drop from 71.9 steps to 8.6 would read as the payoff of that shift.
- **Rewards spreading backwards** with two real table values (10.0 next to the goal, 4.26 at the start). Expectation: it would answer the obvious question of how a reward at the end teaches the first move.

## 3. Points of resistance, and next steps taken

### The first cut was too long
- **Resistance:** the first script ran about 2:10, with a separate card for the four RL terms.
- **Next step:** stopped the render, cut it to 1:20 as requested, and folded the vocabulary into the demo card. The narration measured 73.0 s before any rendering.

### The last games are not exactly the shortest path
- **Resistance:** the last 10 games average 8.6 steps, not 8, because 5% of moves are still random exploration.
- **Next step:** the video states both numbers separately: 8.6 steps on average, and a learned (best) path of 8 steps, the shortest possible. The reason is noted in the fact-check.

### Rounding in narration
- **Resistance:** spoken numbers like "seventy one point nine" slow the narration down.
- **Next step:** narration rounds (71.9 → "seventy two"), and the cards show the exact values from the output.

**Evidence:** [beat_sheet.json](beat_sheet.json) · [FACTCHECK.md](FACTCHECK.md) · [code/results.json](code/results.json)
