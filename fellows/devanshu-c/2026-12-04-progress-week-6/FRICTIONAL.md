# Frictional log: progress week 6 (2026-12-04 to 2026-12-10, in progress)

Entries are appended, never rewritten. The entry below covers work to 2026-12-07 and was written on 2026-12-07 from the project work log.

## 2026-12-07, Part 4 plan, freeze and Phase A (written 2026-12-07)

**What I tried and expected.** I expected to design four experiments (C, F, T, Z) that answer questions a practitioner would ask next, pre-register them once, and run them in two stages: a control phase, then the experiments. I expected all three domains to keep room to learn for both learner sizes.

**Where it resisted and what I did next.**

- A design audit of the first draft found nine blocking problems. A review of the analysis code against the text found five more (among them the classification of non-monotone curves, the interval at an undefined break-even point, and a headline wording fault). I addressed all of them before freezing.
- The large learner did not work as a testbed. Its warm start already reached 0.85 and 0.73 accuracy on ADD and MODADD, ADD saturated at 0.995, and SAT gained only 0.017. Only one domain passed, and the frozen rules need two. I ran the staged design the way I wrote it and did not run the Z Phase B runs. That saves 144 small-learner runs and about 100 large-learner runs. The scale question stays open. A separately pre-registered check with a larger learner and a weaker warm start is a possible follow-up. It is not part of this registration.
- I fetched an EvalPlus leaderboard snapshot to check whether W is feasible. One model's four pass values showed in a terminal preview. I disclosed it in the log, and I did not compute anything from it. I kept W parked.
- Phase B for C, F and T is running. I have no outcome for it and I am not forming one.

**What AI tools or other people contributed.** I used AI coding assistants to draft the plan, the pre-registration, the runner, the analysis code and the tests. I used two independent review agents to audit the design and check the analysis code against the text. I made the design decisions, confirmed the pre-registered choices in chat and signed the hashes. I accepted the review findings and fixed them. I did not use any pilot result in a decision.

**What is understood and what is open.** Understood: the staged design saves compute exactly when the control phase shows a comparison cannot be concluded. Open: all C, F and T outcomes, and whether a larger learner changes the picture.

## 2026-12-10, runner clock fault (written 2026-12-12)

**What I tried and expected.** I expected to pause and resume the runs without any effect on the budget count.

**Where it resisted and what I did next.** Pausing with a stop signal did not stop the clock of a run in flight. Six runs logged their paused time, the budget check read about 286 hours against a stop line of 72, and it killed all four shards. I found it when the runs stopped. I capped counted time per run at 30 minutes, added a pause switch (a flag file, checked between runs), wrote the fault into the work log with the six affected rows, confirmed the analysis does not read run time, and restarted. I did not change the signed files.

**What AI tools or other people contributed.** An AI coding assistant helped find the cause and wrote the fix. I decided to cap the time instead of editing the stored values, and to disclose it.

**What is understood and what is open.** Understood: a stop signal is the wrong way to pause timed work. Open: the C, F and T results, which wait for the runs to finish.
