# Frictional log: Week 4 progress update (noisy interventions)

## 12/05/2026, retrospective entry, written 12/05/2026 about Week 4 (11/26/2026–12/02/2026)

**Backfilled** (written 12/05/2026)

> Retrospective entry: written on 12/05/2026, not during the week. Cross-checked against HOURS.md, the renewal report and the team-work records.

**What I tried and expected.** I added noisy interventions to make the environment realistic. A restart of the true root cause works with probability p=0.8, recovery can be partial, and restarting the wrong service causes a brief false improvement with probability q=0.1. I expected the experimenter's accuracy to drop, but to stay ahead of the log-readers.

**Where it resisted, and what I did next.** It did drop: from 100% to 88%, with average time up from 11.0 to 11.9. The log-readers stayed at 54% and 59%. When I looked at the 12 misses, 10 were a single failed restart of the root cause, and 2 were false improvements the experimenter accepted. 30 tests pass, and the 21 earlier tests are unchanged. My work log entry is dated 12/02. The commit and the PR #40 merge are dated 12/05.

**What Claude or another person contributed, and what I accepted, changed or rejected.**
- *During the week:* I designed the noise model and wrote the spec, including the requirement that p=1, q=0 must reproduce the old episodes exactly. Claude drafted the code and tests from that spec. I reviewed the changes, ran the tests and the demo in both settings, analysed the misses, and committed and opened the PR.
- *This folder (written 12/05/2026):* Claude drafted the README, beat sheet, SOURCES.md and this entry from my records. I reviewed them, corrected names, roles and hours, removed an unsupported claim, cut a repeated line, and approved the final text.

**Evidence.** [PR #40](https://github.com/Nenyax-AI/team-work/pull/40); [WORK_PROGRESS.md](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md), entry 2026-12-02.

**What is now understood or still open.** Open question I raised: can a smarter experimenter recover under noise, and what does each extra test cost in time? That led to Week 5.
