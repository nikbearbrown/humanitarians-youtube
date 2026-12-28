# Frictional log: progress week 7 (2026-12-11 to 2026-12-17)

## 2026-12-13, Part 4 results (written 2026-12-17)

**What I tried and expected.** I expected the remaining Part 4 runs to finish cleanly and the analysis to run once.

**Where it resisted and what I did next.** Stopping the runners on 2026-12-10 had left one run with a complete run row but only 3 of 6 round rows, because the runner wrote the run row first. The frozen rule dropped that unit, and I disclosed it instead of rerunning. Process time ended at 60.8 hours against the 60 I had pinned, inside the 72 hour stop line.

**What AI tools or other people contributed.** AI agents ran the analysis commands I specified and an independent agent reimplemented the analysis from the raw files. The reviewer merged the plan pull request.

**What is understood and what is open.** Understood: in this testbed noisy checking does not catch up with exact checking at any volume, and early noise costs most. Open: why early noise costs most.

## 2026-12-17, Part 5 design (written 2026-12-17)

**What I tried and expected.** I expected to turn the timing result into a mechanism test and to retry the scale test with a larger learner that starts weaker.

**Where it resisted and what I did next.** The audit of the first draft showed that my mechanism test mixed two effects (how much wrong data is trained on and how recently), that an audit alone confuses lasting damage with lost examples, and that the larger learner saturates ADD at every head start I piloted. I renamed the outcomes, added a filter arm and a floor arm, and changed the pilot rule so a saturating domain is removed before the freeze.

**What AI tools or other people contributed.** I asked AI agents to draft the pre-registration, write the runner and the analysis, and audit both, and I gave them permission to freeze and run the next phase overnight. This is disclosed in the pre-registration itself.

**What is understood and what is open.** Open: all Part 5 outcomes.
