# Progress Week 9

**Project:** Verifier Frontier (vertical: Intelligence Measurement)
**Project Manager:** Shilpa V., under Dhruv and Dev supervision
**Week covered:** Friday 2026-12-25 to Thursday 2026-12-31
**Status:** written on 2026-12-29. It will be updated if more work happens this week.
**Reviewer who merges pull requests:** Dhruv

## What I worked on

Part 8, which asks what happens to Part 7's recipe (exact-check a cheap checker's accepts before training, and retry after a rejection) when the cheap checker also rejects correct answers. Also, getting Parts 5 to 7 onto main.

## What I completed

- 2026-12-28: found that the Parts 5 to 7 commits are not on main. Pull request #56 was merged on 2026-12-24 into its base branch (the Part 4 branch) twelve minutes after that branch had been merged into main. The Part 8 branch starts from the last Part 7 commit, so its pull request carries Parts 5 to 7 to main as well; a test merge has no conflicts.
- 2026-12-28: before drafting, I used the round-1 samples of the Part 7 starting models (no training, no results) to estimate how many problems a retrying filter would lose: about 7 to 9 percent of solvable problems at a 30 percent false-reject rate, 20 to 25 percent at 60 percent.
- 2026-12-28: drafted Part 8 (`METHOD_J.md`). An independent audit found 6 blocking problems. The main one: exact-checking every rejected answer of an empty problem stores exactly what the exact checker stores in two of the three domains, so that rule would only have restated another. I replaced it with a bounded rescue (at most two extra exact checks per empty problem) and a second test of which problems are lost, at an 80 percent false-reject rate. The audit also pointed to Part 4 runs that share the retrying filter's training process; the plan now discloses them.
- 2026-12-28: a code review found no blocking problems; its 11 smaller findings were fixed. I froze the plan (`METHOD_J.md` 1.0, commit 099999a) before the first registered run. The 720 runs ran from 20:14 that evening to 00:12 on 2026-12-29.
- 2026-12-29: all 720 runs have integrity ok (19.1 process-hours against a pinned 22). I ran the frozen analysis once, and a separate reviewer reimplemented it without reading my code. Every registered number matched to four decimals. With cheap checkers that accept 20 percent of wrong answers:
  - At a 30 percent false-reject rate the retrying filter fell short of the exact checker: 0.16 below it on the floor-adjusted scale (interval 0.09 to 0.23), while losing only 6 percent of the problems the learner could solve. At 60 percent it fell 0.32 short, at 80 percent 0.54.
  - The lost problems are mostly ones the learner only just solves. Losing them cost more than losing as many problems at random: 0.15 more at 60 percent (interval 0.08 to 0.22) and 0.15 at 80 percent (0.08 to 0.22).
  - Exact-checking up to two rejected answers per empty problem recovered half the lost problems and 0.10 of the gain (interval 0.04 to 0.16), at 57 percent of the exact checker's checks against 36 percent. The value passes the line I set by 0.0001, so I read it as "helps, by about 0.10".
  - Checking every rejected answer restores the exact checker's data but costs 88 to 100 percent of its checks.
- 2026-12-29: wrote `J_REPORT.md`, added Part 8 to the practitioner guide and the dashboard, and opened the Part 8 pull request (#64).

## Running now

Nothing is running. No Part 9 is registered.

## Evidence

All items are in the team repository (Nenyax-AI/team-work, private; the project manager has access).

- Part 8 plan, code, results, report and independent check: pull request #64; files `METHOD_J.md`, `J_REPORT.md`, `signoff_j.md`, `scripts/reimpl_j.py`, `results/j/`, `results/tables/j_headline.md`.
- Dated entries in `WORK_PROGRESS.md` for 2026-12-28 and 2026-12-29.

## Hours

A dated hour record will be added in a follow-up commit.

## Videos

The links will be added in a follow-up commit.

## Slides

No deck saved for this week yet. It will be added as `slides.html` in a follow-up commit if one was presented.

## What was not done

- Nothing was done from 2026-12-25 to 2026-12-27.
- One Part 8 rule passed its line by 0.0001; I report it as registered and say how close it was.

## Frictional log

See [FRICTIONAL.md](FRICTIONAL.md).
