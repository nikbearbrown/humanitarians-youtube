# Frictional log: Week 3 progress update (simulator v1)

## 12/05/2026, retrospective entry, written 12/05/2026 about Week 3 (11/19/2026–11/25/2026)

**Backfilled** (written 12/05/2026)

> Retrospective entry: written on 12/05/2026, not during the week. Cross-checked against HOURS.md, the renewal report and the team-work records.

**What I tried and expected.** On Nov 19 I proposed Intervene to Debug, a causal debugging question: do AI agents find the root cause of a system failure faster by intervening than by reading logs? Dhruv approved it on 11/21. I set up the ArkenOS workspace and the project folder on Nov 22 (PR #29) and built simulator v1 on Nov 23 (PR #30). I expected v1 to show a gap between log-reading and experimenting.

**Where it resisted, and what I did next.** v1 was too easy. Picking the highest-latency service gave 100% accuracy (100/100), so the comparison meant nothing. I rejected that design. On Nov 25 I redesigned it with ambiguous observations, where the root cause and the affected services share the same latency and error ranges, plus restart interventions, held-out test seeds and an experimenter baseline (PR #33, 21 tests). On 100 held-out episodes the log-readers scored 54% and 59%, and the experimenter scored 100% at about twice the time (11.0 vs 5.0 time units).

**What Claude or another person contributed, and what I accepted, changed or rejected.**
- *During the week:* I chose the direction, designed the experiments and wrote the specs. Claude, via ArkenOS Optimus, drafted the simulator code and tests from those specs. I reviewed every change, ran the tests and baselines, rejected the v1 design after seeing its result, kept the redesign, and committed and opened the PRs myself.
- *PM:* Dhruv approved the proposal on 11/21.
- *This folder (written 12/05/2026):* Claude drafted the README, beat sheet, SOURCES.md and this entry from my records. I reviewed them, corrected names, roles and hours, removed an unsupported claim, cut a repeated line, and approved the final text.

**Evidence.** [PR #29](https://github.com/Nenyax-AI/team-work/pull/29), [PR #30](https://github.com/Nenyax-AI/team-work/pull/30), [PR #33](https://github.com/Nenyax-AI/team-work/pull/33); [WORK_PROGRESS.md](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md), entries 2026-11-21 to 2026-11-25.

**What is now understood or still open.** Understood: the environment has to make observation genuinely ambiguous, or interventions can't show their value. Still open: the 100% is an upper bound, because restarts were noise-free. I took that on in Week 4.
