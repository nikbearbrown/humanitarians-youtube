# Frictional log — Optimus week 2

## 2026-11-14

**What I tried and expected.** To build the closure generator in a day and move straight to
measuring models. I thought the ground truth would be the boring part.

**Where it resisted.** It reported 0.91 coverage and I nearly believed it. The filter that removed
local variables was also removing every `self.x` reference, 1,098 of them in Flask, so the tool was
hiding two-thirds of its own misses and calling the rest a success. The honest number was 0.328.

**What I did next.** Flipped the rule. Anything the tool cannot resolve is counted and shown, and
that reporting comes before any new feature. The number got much worse and the tool got usable.

**What Claude contributed and what I accepted or rejected.** Claude wrote most of the resolver and
proposed the `self.x` filter that caused the problem. I kept the resolver and threw out the filter
once the audit exposed it. What I took from it: the failure was invisible in the output and only
showed up in a count.

## 2026-11-15

**What I tried and expected.** Type inference to close the gap to something near 1.0.

**Where it resisted.** It reached 0.752, not 1.0, and it disagreed with my syntactic resolver in
places. Instead of picking a winner I asked which one was wrong each time, and found two real bugs:
namespace packages were naming three Flask modules wrongly and colliding them with real ones, and
instance attributes were indexed on the class while jedi named them by assignment site.

**What I understand now, and what is still open.** Understood: about a third of in-repo references
are beyond static inference in Python. That is a floor for the language, not a bug to fix. Open:
whether the third I can resolve is a biased sample of the codebase. That blocks everything
downstream and became Part 2.

**One more thing.** I wrote this entry on 4 Dec from the dated work log, not as the work happened.
