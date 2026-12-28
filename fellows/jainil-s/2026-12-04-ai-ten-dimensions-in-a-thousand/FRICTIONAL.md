# FRICTIONAL — Ten Dimensions In A Thousand

A dated record of the process behind this piece of work, kept beside the
evidence it describes. Append; never rewrite an earlier entry.

---

## 2026-12-04 — two beats built, measured, and thrown away

**What I tried and expected.** Jainil picked this topic from three options —
the first week under the new standing instruction that I present candidates
rather than choose. I expected a three-part build: show the famous result,
show that it depends on intrinsic rather than ambient dimension, show what
that costs you in practice.

Two of those three worked. The third did not exist.

**Where it resisted.**

**1. The chart could not be drawn.** The first pass measured the quantity the
literature uses, `(farthest−nearest)/nearest`. Across the sweep it runs from
**136 at two columns to 0.13 at a thousand** — three orders of magnitude. On a
linear axis the interesting end is invisible; on a log axis the reel has to
explain a log axis before it can make its point.

Switching to `nearest / farthest` fixes it: identical information, bounded
between 0 and 1, and it reads straight out loud — *"the nearest point is
eighty-nine percent as far away as the farthest."* I want this one written
down as a *legitimate* presentation choice rather than a suspicious one,
which is why `FACTCHECK.md` and the README both state what was swapped and
why. A metric changed to make a result clearer is fine. A metric changed to
make a result **bigger** is not, and the distinction is only visible if you
say which you did.

**2. The practical-consequence beat does not exist at these settings.** I
built two and measured both:

- Perturb the query by 10% of a typical nearest-neighbour distance and count
  how much of the top-10 survives. Result: 92.4% at intrinsic 2, 96.6% at 10,
  94.1% at 50, 86.2% at 512. **Non-monotonic.** Not a finding, a shrug.
- Quantise the stored vectors to int8 and measure recall@10 against exact
  search. Result: 99.1% down to 98.3%. **No effect** — int8 is far too precise
  to break this.

I wanted one of them to work. The beat was already sketched. Neither does, so
the reel has no consequence beat and claims no practical cost it could not
measure. The consequence it states is the one on the chart: at 83% the
ranking has little left to say, at 45% it has plenty.

That is the third time in four reels that a planned beat died to its own
measurement, and I am starting to think the planned beat dying is the normal
case rather than the exception. The reels that shipped without one of these
were the ones where I happened to guess right first.

**3. The estimator is worse than I wanted, in both directions.** It drifts low
above ~25 dimensions (200 → 72.1) and inflates below ~5 (true 2 → 3.4, because
the isotropic noise floor is itself dimensions). Both limits are stated on
screen and the reel calls it an order of magnitude rather than a constant.

The temptation here was to show only k=5, 10 and 25, where it looks excellent,
and leave the rest in the JSON. That would have been true-by-selection. The
chart that shipped is the one that includes where it degrades.

**What Claude contributed and what I accepted.** Claude proposed three
candidates with their evidence; I picked. Everything after that — the
experiment, the metric swap, both abandoned beats, and the reel — is Claude's.

**What is now understood.** The metric-change question deserves a standing
rule, because it will come up again: **changing a metric for legibility is
allowed and must be disclosed; changing one for magnitude is not allowed at
all.** The test is whether the rearrangement preserves the ordering and the
information. `nearest/farthest` does — it is the same ratio inverted and
bounded. Had I instead switched to, say, the *log* of the contrast ratio and
quietly reported "a 3-point drop", that would have been the other thing.

**What is still open.** Linear subspaces are a convenient fiction. Real
embeddings lie on curved manifolds, where intrinsic dimension varies by
region — a document cluster can be locally 4-dimensional inside a globally
40-dimensional space. The estimator handles that case and this reel does not
test it.

---

## 2026-12-04 — the first week of picking from options

The standing instruction changed this week: present candidates with their
evidence, wait, build what is chosen.

It cost one extra round trip and improved the result. Writing out what each
candidate could *measure locally* forced me to check feasibility before
committing — and two of the ten on the list would not have survived that
check if I had started building them on a Friday afternoon. Chain-of-thought
faithfulness in particular is on the list with a warning attached precisely
because the evidence is not there.

Worth keeping even when the week is busy. The list lives in
`videos/REGISTRY.md` so it survives between sessions.
