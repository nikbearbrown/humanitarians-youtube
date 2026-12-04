# Frictional log — Optimus week 3

## 2026-11-23

**What I tried and expected.** To check the bias quickly, find it small, and get on with measuring
models. I expected a single number and a footnote.

**Where it resisted.** The single number was +0.115 — negligible by every conventional threshold —
and it was wrong. Splitting by repository showed +0.616 in click against −0.549 in requests. The
pooled figure was two large effects cancelling, and reporting it would have been the most
defensible-looking mistake in the project so far.

**What I did next.** Banned pooling. Every figure from here is per repository, and any aggregate is
an average over repository results rather than over closures.

**A second thing I did not expect.** Half the closures the bar kept were near-empty — a median of 2
definitions passing on a 2-of-2 fraction — because coverage is a fraction and a small denominator
makes it coarse. The bar was not behaving like a threshold at all for small closures. Fixed by
pairing it with a minimum resolvable-reference count.

**What Claude contributed and what I accepted or rejected.** The census and comparison scripts, and
the choice of Cliff's delta over a mean once the distributions turned out bimodal. I set the
question and the stopping rule, and I rejected the first pooled summary as the headline.

**What is now understood, and what is still open.** Understood: a quality filter is a sampling
decision and has to be audited like one. Open: whether the grader that scores a model's answer
against this ground truth has its own error — which it does, and that became Part 3.

**Reporting note.** Written on 4 Dec from the dated work log rather than contemporaneously, and
marked as such.
