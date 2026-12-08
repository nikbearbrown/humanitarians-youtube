# Friction Log: Week 11 — Policy Decompilation: Rigorous Evaluation, Baselines and an Interactive Explorer

**Project:** RL_Environment — Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Nov 30 to Dec 6, 2026

---

## 1. Focus of the week

- A stricter evaluation protocol with four separate seed sets: decompiling (`500–529`), testing (`1000–1099`), training evaluation (`2000–2019`) and a held-out final test used once (`3000–3099`). It adds 95% intervals (episode bootstrap, Wilson) and records the git commit and library versions with every result ([`src/evaluate.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/evaluate.py), [`benchmark.py`](https://github.com/maitripasale/policy-decompilation/blob/main/benchmark.py)).
- Training 2 more independent agents per environment (9 in total) and benchmarking all of them (`models/*_s1.pt`, `*_s2.pt` → `results/<env>/seed<k>/`).
- Baselines: one-line hand-written rules written before seeing any result, plus a random policy ([`src/baselines.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/baselines.py)).
- Disagreement analysis: every mismatch is classed as a float32 tie, rare state, close call, switch moment or other ([`analyze.py`](https://github.com/maitripasale/policy-decompilation/blob/main/analyze.py), [`src/disagreement.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/disagreement.py)).
- An explorer app where the network and program play the same game side by side, with a mismatch timeline and live rounding and code editing checked against the real network ([`app/`](https://github.com/maitripasale/policy-decompilation/tree/main/app), `python cli.py app`), plus a published [interactive demo page](https://raw.githack.com/nikbearbrown/humanitarians-youtube/main/fellows/maitri-p/2026-11-30-fair-evaluation-explorer/slides.html).
- Tests: 79 passing.

## 2. What was tried, and what was expected

- **A held-out final test used once.** Expectation: keeping one seed set untouched until the end would stop results from being shaped by repeated looking, so the final numbers are a fair estimate.
- **Independent agents.** Expectation: if certified exactness is a property of the method, not of one lucky agent, it should hold for every independently trained agent in each environment.
- **Baselines written before results.** Expectation: one-line hand rules fixed in advance, plus a random policy, would show how much of the agreement is easy, without any temptation to tune the comparison.
- **Classifying every mismatch.** Expectation: knowing *where* programs disagree (close calls, rare states, switch moments) would explain the failures of approximate programs and expose any real error in the certified ones.

## 3. Points of resistance, and next steps taken

### Certified code dropped below 100% on MountainCar agents 1 and 2
- **Resistance:** on MountainCar, certified code was perfect for agent 0 (100/100) but only 85/100 for agents 1 and 2. On the held-out final test it scored 99.95% same move and 274/300 perfect games.
- **Next step:** traced every miss. All 35 are **float32 ties**: the network's two best outputs are exactly equal in 32-bit floats, so the network takes the first one, while the program computes in 64-bit. I added a float-tie category to the disagreement analysis. This is a precision tie in the network, not a decompiler error.

### MountainCar agents did not all learn the task
- **Resistance:** MountainCar agent 1 never learned the task (mean return −200), and agent 2 only partly did (−183.3).
- **Next step:** kept both. Decompilation must work whatever the network does, so a policy that fails the task is still a valid test of whether the code matches the network.

### The Acrobot hand rule failed
- **Resistance:** the one-line Acrobot hand rule (energy pumping) made the same move only 13.10% of the time on the final test, and scored −500 on its own.
- **Next step:** reported it as is. The rules were written before any result and must not be tuned afterwards, or the baseline loses its meaning.

## 4. Understood now, and still unresolved

### Understood
- **One good result is a hypothesis:** it becomes evidence only when it holds across independent agents on a held-out test, against baselines fixed in advance. On the final test, certified code was perfect on 300/300 games in CartPole and Acrobot. The best tree got 0 and 28, and the hand rules got 0.
- **Approximate programs fail at close calls:** tree mistakes are 4.6–5.6× more common at close calls (the 10% of steps where the network was least sure) on CartPole and Acrobot. Rounding errors are almost all close calls too.
- **Precision matters at ties:** when two outputs are exactly equal in float32, the network and a 64-bit program can choose differently even when computing the same formula.
- **Exact and short are separate goals.**

### Unresolved (To Be Tested in Week 12)
- **Short and exact:** exact programs are still thousands of AST nodes long.
- **Tighter bounds:** whether methods such as CROWN can prove more neurons foldable and shorten exact programs without losing exactness.
- **Rounding vs pruning:** comparing the two as ways to shorten programs.

**Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md](README.md) · [results/SUMMARY.md](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md)