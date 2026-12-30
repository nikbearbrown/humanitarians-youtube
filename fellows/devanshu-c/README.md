# Devanshu C.

**Role:** Research fellow
**Project:** Verifier Frontier (Intelligence Measurement)
**GitHub:** [@DevanshuNEU](https://github.com/DevanshuNEU)

Project Manager: Shilpa V., under Dhruv and Dev supervision

Verifier Frontier tests one hypothesis: how fast AI improves at a skill is predicted by how cheap and sound its verifier (its automatic checker) is. I run pre-registered experiments on small learners and on public benchmark series, and I report the result whether or not it supports the hypothesis. The team repository for the project is private, so each claim below gives the plain result with its key numbers and names the file or pull request that holds the evidence.

## What is in this folder

Each dated folder is one week of work, Friday to Thursday. Weeks 1 to 5 are backfills written on 2026-12-07 from dated project files. Week 6 was written late, on 2026-12-13.

- [2026-10-30-progress-week-1/](2026-10-30-progress-week-1/README.md): backfill, 2026-10-30 to 2026-11-05. Project folder, README and work log created.
- [2026-11-06-progress-week-2/](2026-11-06-progress-week-2/README.md): backfill, 2026-11-06 to 2026-11-12. Part 1 (controlled test, verdict Supported in a toy testbed) and Part 2 (14 real domains, inconclusive).
- [2026-11-13-progress-week-3/](2026-11-13-progress-week-3/README.md): backfill, 2026-11-13 to 2026-11-19. No new work recorded in the files; one pull request merged.
- [2026-11-20-progress-week-4/](2026-11-20-progress-week-4/README.md): backfill, 2026-11-20 to 2026-11-26. Part 3 plan, W design audits, experiment S pilot, a matching defect found before any run.
- [2026-11-27-progress-week-5/](2026-11-27-progress-week-5/README.md): backfill, 2026-11-27 to 2026-12-03. Experiment S frozen, run and analysed (verdict Refuted at the 0.20 level).
- [2026-12-04-progress-week-6/](2026-12-04-progress-week-6/README.md): 2026-12-04 to 2026-12-10, written 2026-12-13. Part 4 frozen, run and analysed: experiments C, F and T have results, Z was not concluded. The Part 4 pull request was merged on 2026-12-13.
- [2026-12-11-progress-week-7/](2026-12-11-progress-week-7/README.md): 2026-12-11 to 2026-12-17. Part 4 results analysed and independently checked (pull request #55). Part 5 designed, audited, frozen, run and independently checked (pull request #56): early noise costs more mainly because wrong examples stay in training. Part 6 designed and frozen.
- [2026-12-18-progress-week-8/](2026-12-18-progress-week-8/README.md): 2026-12-18 to 2026-12-24. Part 6 results, independently checked: a cheap checker above about a 15 percent false-accept rate did worse than accepting no new data, and limiting how long its examples stay in training changed that. Part 7 results, independently checked: exact-checking a cheap checker's output before training, with retries, gives the exact checker's result at 38 percent of its exact checks, and wrong data trained on once leaves damage after removal.
- [2026-12-25-progress-week-9/](2026-12-25-progress-week-9/README.md): from 2026-12-25, in progress. Part 8 designed, audited, frozen, run and independently checked: when a cheap checker also rejects correct answers, the Part 7 recipe falls short (0.16 below the exact checker at a 30 percent false-reject rate), and at 60 percent about half the shortfall comes from which problems are lost: mostly the ones the learner only just solves. Parts 5 to 7 go to main with the Part 8 pull request (#64).
- [2026-12-07-weekly-presentation/](2026-12-07-weekly-presentation/README.md): the weekly deck (`slides.html`) is not saved yet and will be added in a follow-up commit.

## Frictional note

Every work folder has its own `FRICTIONAL.md`. For the backfilled weeks, each entry says it was written on 2026-12-07 from the project work log and not at the time. I used AI coding assistants and independent review agents to draft and check code and analysis. For Parts 1 to 4 I made the design decisions, confirmed the pre-registered decisions and signed the pre-registration hashes. For Parts 5 to 7, AI agents drafted, audited and signed the plans under my instruction to plan and run the next phases, and each plan discloses this. Where the project log does not show who made a decision, the entry says so.
