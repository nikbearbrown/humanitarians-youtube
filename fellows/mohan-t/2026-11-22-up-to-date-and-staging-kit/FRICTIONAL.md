# FRICTIONAL — Timesheet Redesign – Week 4: Up to Date, and a Staging Kit

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned — appended as the work goes, never rewritten.
What an entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-11-25 — Retrospective entry

> **Written 2026-11-25, after the work.** Reconstructed from my weekly notes, the project code and GitHub
> history, and this folder's fact-check — then drafted with Claude from that record. **Sections marked
> `[NOT RECORDED]` are gaps only I can fill.**

**Where it resisted, and what I did next.**

- The main site reverted its Grant opportunities feature on 24 Nov; my branch conflicted in 3 files. I followed main: removed the grants routes, the /ledger link and the 2 grants tests. The branch is 0 commits behind.
- Found along the way: main's own Developer access regression check had been failing since that revert, because 2 tests still used the deleted files. PR #16 removes them.
- Asked for staging-only database access, explaining each permission, and committed to sharing hosting variable names and the branch, never secret values.
- Built the staging kit: 13 steps, a limited staging_app login, 7 fake accounts with unusable passwords, a guard that refuses any real account, 17 permission checks run as the limited login, and a two-session test of the 24-hour limit. 90/90 and 23/23 pass. Not yet run on staging itself.

**What Claude contributed — accepted, changed, rejected.**

- Claude Code helped write the code for this work under my direction; I reviewed and tested the
  changes. `[NOT RECORDED]` — which suggestions I accepted, changed or rejected.
- Claude built this video from my notes using the brutalist.art toolkit and fact-checked each on-screen
  claim against the code and GitHub. I chose the voice, the length and the 1080 format, and kept the
  Your Turn beat after first asking to drop it.

**Understand now / still don't.**

- `[NOT RECORDED]`
