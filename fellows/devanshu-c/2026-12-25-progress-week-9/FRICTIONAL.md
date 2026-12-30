# Frictional log: progress week 9 (2026-12-25 to 2026-12-31)

## 2026-12-28 to 2026-12-29, Part 8 (written 2026-12-29)

**What I tried and expected.** I expected Part 8 to show how far Part 7's recipe degrades when the cheap checker also rejects correct answers, and whether exact-checking the rejected answers brings it back.

**Where it resisted and what I did next.** Two things. First, the Parts 5 to 7 pull request had been merged into a branch that was already merged, so that work never reached main; I only noticed when I checked main for the Part 7 report. Second, the audit showed that my planned "full rescue" could not lose in two of the three domains, because it rebuilds the exact checker's data, so testing it would have told me nothing new. I made its cost bookkeeping and spent the runs on a bounded rescue and a second test of which problems are lost. The results were worse than predicted at 30 and 60 percent (0.16 and 0.32 short, against predictions of 0.08 to 0.12 and 0.25 to 0.30), and the bounded rescue passed its line by 0.0001.

**What AI tools or other people contributed.** AI agents drafted the plan and code, a separate agent audited the plan, another reviewed the code, and another reimplemented the analysis from the raw files. They worked under my standing instruction to plan and run the next phases, which the plan discloses.

**What is understood and what is open.** Understood, in this testbed: a cheap pre-filter must rarely reject correct answers, because the answers it throws away are on the problems the learner most needs, and getting them back by exact-checking costs nearly as much as the exact checker. Open: false rejects that depend on the problem rather than on a coin (a judge that fails on hard problems), rates between 0 and 30 percent, and a larger learner.
