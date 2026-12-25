# Frictional log: progress week 8 (2026-12-18 to 2026-12-24)

## 2026-12-18, Part 6 results (written 2026-12-18)

**What I tried and expected.** I expected the remaining Part 6 runs to finish after the break and the analysis to run once. The plan predicted that the 10 percent rule would most likely end "not resolved".

**Where it resisted and what I did next.** Nothing broke on the resume. The 10 percent rule resolved after all, because the checker did better than predicted (+0.18 against a predicted +0.07). The size of the "accepting nothing" baseline also moved between Part 5 and Part 6 (0.60 against 0.53 of the exact checker's gain, on different seeds), so I measure every comparison against its own baseline runs.

**What AI tools or other people contributed.** AI agents ran the analysis commands, and an independent agent reimplemented the analysis from the raw files. AI agents drafted the Part 7 plan and code under my standing instruction to plan and run the next phases, and a separate agent audited the draft.

**What is understood and what is open.** Understood, in this testbed: a cheap checker above about a 15 percent false-accept rate does worse than accepting nothing if its examples are kept, and limiting how long they stay in training changes that. Open: what an exact check after the cheap checker buys, and at what cost (Part 7).

## 2026-12-18 to 2026-12-19, Part 7 (written 2026-12-19)

**What I tried and expected.** I expected Part 7 to show that filtering a cheap checker's output with an exact checker would come close to the exact checker, and to rank the cheaper options.

**Where it resisted and what I did next.** The audit pointed out that, with a cheap checker that never rejects correct answers, a filter that retries after an exact rejection is identical to the exact checker, so my main question was really about the cost of not retrying. I reframed it and recorded the retrying filter's cost in the exact runs. The audit also showed that checking one round late mixes two effects, so I added an arm that separates damage left after removal from the last round's exposure. One rule (one round against two) missed its line by 0.001, and I left it as "not resolved".

**What AI tools or other people contributed.** AI agents drafted the plan and code, a separate agent audited the plan, another reviewed the code, and another reimplemented the analysis from the raw files. They worked under my standing instruction, which each plan discloses.

**What is understood and what is open.** Understood, in this testbed: check before training and retry, and the exact checker's result costs 38 percent of its checks; wrong data trained on once leaves damage after removal. Open: a cheap checker that also rejects correct answers, and a larger learner.
