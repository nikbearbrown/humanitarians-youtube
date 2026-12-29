# Progress Week 8

**Project:** Verifier Frontier (vertical: Intelligence Measurement)
**Project Manager:** Shilpa V., under Dhruv and Dev supervision
**Week covered:** Friday 2026-12-18 to Thursday 2026-12-24
**Status:** written on 2026-12-18, updated on 2026-12-19 after the Part 7 runs finished and were checked, and closed on 2026-12-28.
**Reviewer who merges pull requests:** Dhruv

## What I worked on

Finishing Part 6, which asks whether a cheap, error-prone checker is better or worse than accepting no new data at all, and planning Part 7, which asks what to do with such a checker's output.

## What I completed

- 2026-12-18: the Part 6 runs finished (810 runs, all with integrity ok, 19.8 process-hours against a pinned 24). I had stopped them for a break on 2026-12-17 at 456 of 810 and resumed them on 2026-12-18; the stop is logged and the runner resumes from the last saved round. I ran the frozen analysis once, and a separate reviewer reimplemented it from the plan and the raw files without reading my code. Every number matched.
  - A checker matched to accept 20 percent of the wrong answers it checks, keeping everything it accepts, left the learner worse off than accepting nothing (floor-adjusted share -0.174, 95 percent interval -0.259 to -0.095). "Accepting nothing" means the learner spends the same training steps on its starting examples only.
  - At 10 percent the checker did better than accepting nothing (+0.184, interval 0.108 to 0.263).
  - Training on each round's accepted examples in that round only lifted the 20 percent checker above that baseline (+0.340 against keeping everything).
  - The break-even false-accept rate in this testbed is about 0.15 (interval 0.13 to 0.17).
  - All of this is for small learners on exact-answer tasks.
- 2026-12-18: wrote `V_REPORT.md`, added Part 6 to the practitioner guide (`VERIFIER_GUIDE.md`) and to the dashboard, and added the Part 6 results to pull request #56.
- 2026-12-18: drafted Part 7 (`METHOD_K.md`). An independent audit of the first draft found 7 blocking problems. The most useful: because the cheap checker never rejects a correct answer, a filter that retries after an exact rejection gives exactly the exact checker's data, so the filter question had to be reframed as "what does not retrying cost". I fixed all 7 in draft 0.2 and added an arm that separates damage left after wrong data is removed from the effect of the last round.

- 2026-12-18: a code review of the Part 7 code against draft 0.2 found no blocking problems; its 7 smaller findings were fixed. I froze the plan (`METHOD_K.md` 1.0) and committed it before the first registered run.

- 2026-12-19: the Part 7 runs finished (720 runs, all with integrity ok, 18.2 process-hours against a pinned 22). I ran the frozen analysis once, and a separate reviewer reimplemented it without reading my code. Every number matched. With a cheap checker that accepts 20 percent of wrong answers and every correct one:
  - Exact-checking what the cheap checker accepts, before training, and sampling again when the exact check says no, gives exactly the exact checker's training data, at 38 percent of its exact checks. This follows by construction; the cost is measured.
  - Without the retry, the filter reached 0.77 of the exact checker's gain above the floor, at 28 percent of its exact checks ("falls short", interval -0.29 to -0.17 against the exact checker).
  - Wrong examples trained on for one round and then removed, with a clean last round, left the learner 0.18 lower than never training on them (interval 0.13 to 0.24).
  - Checking one round late cost 0.26 (interval 0.20 to 0.33).
  - Keeping data for two rounds instead of one came out "not resolved": -0.099 against a -0.10 line. Shorter retention was better in every domain.
- 2026-12-19: wrote `K_REPORT.md`, added Part 7 to the practitioner guide and the dashboard, and added the Part 7 results to pull request #56.
- 2026-12-24: the reviewer merged pull request #55 (Part 4) into main. Pull request #56 (Parts 5 to 7) was merged the same day into its base branch, the Part 4 branch, after that branch had already been merged, so the Parts 5 to 7 commits did not reach main. I found this on 2026-12-28; the Part 8 pull request carries them to main.

## Running at the end of the week

Nothing ran from 2026-12-20 to 2026-12-24. No Part 8 was registered in this week.

## Evidence

All items are in the team repository (Nenyax-AI/team-work, private; the project manager has access).

- Part 6 plan, results, report and independent check: pull request #56; files `METHOD_V.md`, `V_REPORT.md`, `signoff_v.md`, `scripts/reimpl_v.py`.
- Part 7 results, report and independent check: pull request #56; files `K_REPORT.md`, `signoff_k.md`, `scripts/reimpl_k.py`.
- Part 7 pre-registration and code: `METHOD_K.md`, `scripts/train_p7.py`, `scripts/run_k.py`, `scripts/analyze_k.py` on the same branch; dated entries in `WORK_PROGRESS.md` for 2026-12-17 and 2026-12-18.

## Hours

A dated hour record will be added in a follow-up commit.

## Videos

The links will be added in a follow-up commit.

## Slides

No deck saved for this week yet. It will be added as `slides.html` in a follow-up commit if one was presented.

## What was not done

- One Part 7 rule ended "not resolved" by 0.001; I report it as registered.

## Frictional log

See [FRICTIONAL.md](FRICTIONAL.md).
