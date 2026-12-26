# Week 13: Policy Decompilation — Small Copies, Exact Code: Why Exact Code Won't Shrink, Distillation, and the Final Report

- **Week:** 14 – 20 Dec 2026
- **Group:** RL Environment
- **Project:** Policy Decompilation
- **Primary systems investigated:** Neuron Switching on Visited States, Distillation into Small Networks (DAgger Imitation), Certified Decompilation of the Small Networks, Full Benchmark Re-run (9 agents), Explorer and Demo Update, Final Project Report
- **Code:** [maitripasale/policy-decompilation](https://github.com/maitripasale/policy-decompilation)
- **Results:** [results/SUMMARY.md](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md)
- **Progress video:** link pending
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

**Status:** Project complete. This week closed out the last open question and wrapped up the full project.

---

## 1. Where the project stood at the start of the week

- Exact code worked on every game: on held-out games, the code made the same move as the agent at every step.
- Tighter proofs had already made MountainCar's code much shorter.
- CartPole and Acrobot code was still long: about 1,650 and 9,800 pieces of code (AST nodes).
- One question was left: can the code also be short and readable, not just exact?

## 2. What I did this week

### 2.1 Found why exact code can't get shorter for CartPole and Acrobot

- Exact code only gets shorter when some neurons can be proven to be always off or always on.
- I checked how many neurons still switch on and off, using only the states the agent actually visits during play:
  - CartPole: 22–24 of 24 neurons still switch.
  - Acrobot: 51–64 of 64 neurons still switch.
- Almost nothing can be removed, so the exact code for these agents is already close to its shortest possible length.

### 2.2 Built smaller copies of each agent (distillation)

- For each agent I trained small networks with 4, 8 or 16 neurons to make the same moves as the agent.
- Each copy is trained on the states it reaches when it plays by itself, with the original agent labelling the right move. This keeps the copy from drifting into situations it was never trained on.
- Each copy was turned into code with the same certified method used for the original agents. The code matches its copy exactly.
- That made 27 copies in total: 3 sizes for each of the 9 agents.
- The copies were trained and chosen on their own game seeds. The final test games were never used for that.

### 2.3 Re-ran the full benchmark

- I re-ran all 9 agents (3 games × 3 agents) with the copies included.
- Every earlier number stayed the same.

### 2.4 Updated the explorer app and the demo

- The results table and the size chart in the app now include the smaller copies.
- The demo page has been rebuilt with all four games and the final findings.

### 2.5 Wrote the final report and documentation

- Final project report: goal, what was built, all results, what works and what doesn't, and limitations.
- I updated the README with the new method, the results table and how to run it.
- I added 4 new tests. All 108 tests pass.

## 3. Results

All numbers come from the held-out final test: 300 games per game (100 for each of the 3 agents). These games were never used for training or tuning.

### 3.1 Small copies

The code matches its small copy on 100% of test steps in every case. "Same move" means how often the copy makes the same move as the original agent.

| Game | Code length of the original's exact code | Small copy | Code length | Same move as the original | Fully matched games | Plays as well? |
|---|---|---|---|---|---|---|
| CartPole | 1,650 | 8 neurons | ~390 | 99.54% | 85 / 300 | Yes, 500 every game |
| | | 6 neurons | ~300 | 99.42% | 112 / 300 | Yes |
| | | 4 neurons | ~210 | 94.74% | 6 / 300 | Almost (486 on one agent) |
| Acrobot | ~9,800 | 16 neurons | ~1,210 | 97.16% | 50 / 300 | Yes |
| | | 8 neurons | ~630 | 96.27% | 39 / 300 | Yes |
| | | 4 neurons | 345 | 95.38% | 5 / 300 | Yes |
| MountainCar v2 | 2,022–7,623 | 16 neurons | ~700 | 98.97% | 114 / 300 | Yes |
| | | 8 neurons | ~405 | 98.71% | 98 / 300 | Yes |
| | | 4 neurons | ~230 | 96.37% | 88 / 300 | Yes |

### 3.2 Compared with the decision tree

A depth-8 decision tree has code of a similar size to the small copies.

| Game | Decision tree, same move | Best small copy, same move |
|---|---|---|
| CartPole | 93.20% | 99.54% |
| Acrobot | 94.84% | 97.16% |
| MountainCar v2 | 61.46% | 98.97% |

On MountainCar v2, the tree never reaches the flag for two of the three agents. Every small copy reaches it.

### 3.3 What this does not prove

- The short code is exact for the small copy, not for the original agent.
- The copy makes the same move as the original on 95–99.5% of steps, but rarely matches a whole game perfectly.

## 4. What didn't work

- No method makes the exact code of the original CartPole and Acrobot agents shorter.
- The smallest CartPole copy (4 neurons) matched only 6 of 300 games completely, and on one agent it scored 486 instead of 500.

## 5. Final project outcome

| Part | Final result |
|---|---|
| Exact code | Makes the same move as the agent at every step of every held-out game on CartPole, Acrobot and MountainCar v2. On MountainCar v1 it matched 274 of 300 games; the 35 steps it missed are rounding ties inside the network itself (32-bit floats), not decompilation errors. |
| Shorter exact code | Tighter proofs made MountainCar's code up to 72% shorter. They made no difference on CartPole and Acrobot. |
| Proven one-line rules | On MountainCar, 96–99% of visited states are decided by a single proven rule. |
| Small copies | Code 4–30 times shorter, the same move as the original on 95–99.5% of steps, and they play as well as the original. |
| Decision trees | Never exact, and weaker than the small copies at the same size. |
| Explorer app | Network and code play side by side, plus the results table, size chart, region map, failure analysis and live editing. |
| Evaluation | Separate game seeds for training, tuning and testing; uncertainty ranges on every number; a held-out final test run once. |
| Tests | 108 tests, all passing. |