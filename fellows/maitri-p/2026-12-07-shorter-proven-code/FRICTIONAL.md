# Friction Log: Week 12 — Policy Decompilation: Shorter Proven Code and Certified Rules

**Project:** RL_Environment — Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Dec 7 to Dec 13, 2026

---

## 1. Focus of the week

- **Tighter proofs:** CROWN-style linear bounds, never looser than interval bounds, so more neurons are proven always on or always off and fold away.
- **Certified rules:** split the input space into regions. Where the network is proven to always pick one action, the program answers in one line; everywhere else it uses the exact formula.
- Adding both as new methods in the benchmark, under the same protocol and held-out final test.
- **Retraining MountainCar (v2):** same small network and settings, trained longer with longer exploration. Settings were fixed before training, and all 3 agents are reported.
- **Explorer app:** a new Region map tab (where proven rules decide vs where the formula decides, with the states the agent visits) and a MountainCar v2 tab.
- **Tests:** 25 new tests (104 in total, all passing). Re-running all 12 agents reproduced every earlier number exactly.

## 2. What was tried, and what was expected

- **Linear (CROWN-style) bounds instead of intervals.** Expectation: tighter bounds prove more neurons fixed over the whole input box, so the exact program loses those neurons and gets shorter without losing exactness.
- **Region-wise certified rules.** Expectation: in regions where the network provably always picks the same action, the whole computation collapses to a one-line answer. This would explain most moves simply, while staying exact.
- **A separate short formula per region.** Expectation: each region only needs the neurons that switch inside it, so per-region formulas should be smaller than one global formula.
- **Longer MountainCar training with settings fixed in advance.** Expectation: more training and exploration would let all three agents reach the flag, without tuning on the results.

## 3. Points of resistance, and next steps taken

### Per-region formulas made the code 40× longer
- **Resistance:** giving every region its own short formula made CartPole's code about 40× longer (1,650 → 66,000 AST nodes), because every region still needed almost every neuron.
- **Next step:** switched to one shared exact formula, with the proven one-line rules placed in front of it. Final rules programs are 3,114 / 3,754 / 3,402 nodes for CartPole.

### Tighter bounds made one Acrobot program longer
- **Resistance:** with tighter bounds, one Acrobot program grew (9,809 → 9,975 nodes). Inlining an always-on neuron copies its formula into every neuron after it.
- **Next step:** inline only when it makes the code shorter. All Acrobot exact formulas are now unchanged in size (+0%).

### CartPole and Acrobot exact code would not get shorter
- **Resistance:** tighter bounds changed nothing on CartPole and Acrobot. Even counting only the states the agent actually visits, 22–24 of 24 (CartPole) and 51–64 of 64 (Acrobot) neurons switch.
- **Next step:** recorded the finding that the exact code is already near its minimum for these networks. The next step is training sparser networks, not better folding.

## 4. AI and other contributions: accepted, changed, rejected

### Supervisors (Dev Shah, Dhruv Patel, Shilpa V G) — weekly meetings
- **Accepted:** _(fill in: anything from this week's meetings)_
- **Changed:** _(fill in, or "not applicable this week")_
- **Rejected:** _(fill in, or "not applicable this week")_

### AI assistant (Claude Code)
- **Accepted:** help implementing tighter bounds, certified rules, benchmark integration, the MountainCar v2 retraining, explorer tabs and tests, plus the Brutalist project-update video and this weekly record.
- **Changed:** _(fill in: anything you rewrote or redirected)_
- **Rejected:** _(fill in, or "none")_

## 5. Understood now, and still unresolved

### Understood
- **Tighter proofs shorten code only where neurons can be fixed:** MountainCar exact code got 34–72% shorter (6,473 → 2,930, 5,592 → 3,689, 2,692 → 750) and was just as faithful. CartPole and Acrobot did not change, because their neurons genuinely switch.
- **"Explained in one line" and "shorter" are different goals:** one proven rule decides 65–96% of MountainCar states, 30–50% on CartPole and 3–9% on Acrobot. But the rules program (rules plus formula) is longer in total.
- **Training, not decompiling, was the MountainCar problem:** with settings fixed in advance, all 3 v2 agents reach the flag (test returns −109 / −133 / −102, before −138 / −200 / −185). Certified code matches 300/300 held-out games (before 274/300).

### Unresolved (To Be Tested in Week 13)
- Whether training sparser networks (fewer switching neurons) gives exact programs that are both short and readable.
- How to make the rules program shorter in total, not just explain more moves in one line.
- Whether CartPole and Acrobot exact code can go below its current size at all with these network sizes.

**Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md](README.md) · [results/SUMMARY.md](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md)
