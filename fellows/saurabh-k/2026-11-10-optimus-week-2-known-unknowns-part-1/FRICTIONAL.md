# Frictional log — Optimus week 2

## 2026-11-14

**What I tried and expected.** To build the closure generator in a day and move straight to
measuring models. I expected the ground truth to be the boring part.

**Where it resisted.** It reported 0.91 coverage and I nearly believed it. The filter that removed
local variables was also removing every `self.x` reference — 1,098 of them in Flask — so the tool
was hiding two-thirds of its own misses and calling the remainder a success. The honest number was
0.328.

**What I did next.** Inverted the rule: anything the tool cannot resolve is counted and surfaced,
and that reporting comes before any new feature. The number got much worse and the tool became
usable.

**What Claude contributed and what I accepted or rejected.** Claude wrote most of the resolver and
proposed the `self.x` filter that caused the problem. I accepted the resolver and rejected the
filter once the audit exposed it. The lesson I kept is that the failure was invisible in the output
and only showed up in a count.

## 2026-11-15

**What I tried and expected.** Type inference to close the gap to something near 1.0.

**Where it resisted.** It reached 0.752, not 1.0, and disagreed with my syntactic resolver in places.
Rather than picking a winner I asked which was wrong in each case, and found two real bugs:
namespace packages named three Flask modules wrongly and collided them with real ones, and instance
attributes were indexed on the class while jedi named them by assignment site.

**What is now understood, and what is still open.** Understood: roughly a third of in-repo
references are beyond static inference in Python, and that is a floor for the language rather than a
bug to fix. Open: whether the third we *can* resolve is a biased sample of the codebase, which
blocks everything downstream and became Part 2.
