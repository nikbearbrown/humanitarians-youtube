# Frictional log — Optimus week 4

## 2026-11-30

**What I tried and expected.** To build the task harness and the grader in a day or two and spend
the rest of the week measuring models. I expected the grader to be a string comparison.

**Where it resisted, first.** My own task constructor was handing back the evidence it had
withheld. A class's source text contains its methods, so withholding a method and rendering its
class returned the method verbatim. It did not error. No score looked wrong. It showed up only
because I had built a leak detector before I trusted the tasks — the same reflex Part 1 forced on
me — and the detector said 13.3%.

**What I did next.** Elided separately-indexed nested definitions when rendering, and made the
elision marker name-free, because naming what was cut would hand the answer over one layer up.
Re-measured at 0.000.

**Where it resisted, second, and could not be fixed.** Class-level assignments and instance
attributes have no source of their own. There is no rendering trick; they simply cannot be
withheld. That costs 39% of each closure. I recorded it as a limit on what the benchmark can ask
rather than as a bug, because that is what it is.

**The thing I did not see coming.** A static resolver scores 1.000 on the task I had just built.
The ground truth is defined by that resolver, so in hindsight it is obvious, and it means three of
my four strata measure whether a model can emulate a language server. I spent the rest of the week
building the one stratum where that is impossible.

**What Claude contributed and what I accepted or rejected.** It wrote the harness, the grader and
the matcher evaluation. I rejected its first framing of the resolver baseline as a competitor — it
is the ground-truth generator pointed at the task's own context, which is a different and more
honest thing to call it.

**What is now understood, and what is still open.** Understood: the grader is a free parameter
worth more than most effects anyone is trying to measure, and constraining the response format is
the fix. Open: whether a model can answer the occluded stratum at all. That is Part 4.

**Reporting note.** Written on 4 Dec from the dated work log rather than contemporaneously, and
marked as such.
