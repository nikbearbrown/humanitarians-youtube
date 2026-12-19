# Frictional log: progress week 8 (2026-12-18 to 2026-12-24)

## 2026-12-18, Part 6 results (written 2026-12-18)

**What I tried and expected.** I expected the remaining Part 6 runs to finish after the break and the analysis to run once. The plan predicted that the 10 percent rule would most likely end "not resolved".

**Where it resisted and what I did next.** Nothing broke on the resume. The 10 percent rule resolved after all, because the checker did better than predicted (+0.18 against a predicted +0.07). The size of the "accepting nothing" baseline also moved between Part 5 and Part 6 (0.60 against 0.53 of the exact checker's gain, on different seeds), so I measure every comparison against its own baseline runs.

**What AI tools or other people contributed.** AI agents ran the analysis commands, and an independent agent reimplemented the analysis from the raw files. AI agents drafted the Part 7 plan and code under my standing instruction to plan and run the next phases, and a separate agent audited the draft.

**What is understood and what is open.** Understood, in this testbed: a cheap checker above about a 15 percent false-accept rate does worse than accepting nothing if its examples are kept, and limiting how long they stay in training changes that. Open: what an exact check after the cheap checker buys, and at what cost (Part 7).
