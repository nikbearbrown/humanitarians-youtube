# FRICTIONAL.md -- Week 18: Why More Data Doesn't Always Mean a Better Model

**Date:** 2026-11-30
*(Written retrospectively on 2026-12-05.)*

**What I worked on:** Overfitting: why a model can look excellent on the
data it learned from and fail on new data, explained by the actual
mechanism. Same brief as the last four weeks: no unexplained jargon, no
dumbed-down ideas. The demo had to be a real model on real data, with
overfitting that actually happens rather than an illustration, and
ideally a picture made from real fitted curves.

**What I tried, and what I expected:** Expected the title to be the
story: that a model can overfit, and that more data won't fix it. I also
expected the classic picture -- a curve that wiggles through every
training point -- to come straight out of a high-degree polynomial.

**Where it resisted:** The title resisted first, before anything was
built. For most overfitting, more data does help, and scikit-learn's own
guide says so. So the title's claim had to be tested, not assumed, and
stated precisely. The polynomial resisted next: it did overfit, but its
errors on new patients ran into the billions, because the curve shoots
off at the edges of the data. That's real but impossible to explain on
screen, so the demo switched to a decision tree, which can memorise every
training patient while its predictions stay in the real range. The real
dataset was the diabetes data that ships with scikit-learn: 442 patients
from a 2004 statistics paper, ten measurements each and a disease score a
year later. On 30 patients' BMI, the unlimited tree became a staircase
through every training point (average miss 10.7) and missed new patients
by 70.5, while a straight line missed them by 52.1. The data even showed
its own noise: three patients with exactly the same BMI scored 277, 67
and 109. Then the honest finding about more data. With all ten
measurements, the tree scored a perfect 0.0 on its own patients at every
size, and ten times the data improved it on new patients by only about 2
points (65.8 to 63.4), so it still missed by more than a straight line
trained on 30 (55.1). More data did help the straight line a lot (55.1
to 44.6). One more catch: on the single split used for the picture, the
tree happened to improve far more with data than it typically does, so
every "more data" claim uses the middle result of 50 random splits
instead. In the build, one code panel was clipped and had to be
shortened, and a few labels were moved inside the frame.

**What Claude contributed:** Flagged the tension between the title and
the usual effect of more data before anything was built, and tested
whether the title could be made true rather than assuming it. Tried the
polynomial first and explained why its numbers would mislead, then found
a model whose failure is clear and bounded. Checked the result over 50
random splits and caught that the picture's split overstated the tree's
improvement. Found the three same-BMI patients in the real data. Read
the sources at the source and quoted them word for word, with page
numbers -- the ISLR textbook and the scikit-learn user guide. Changed
its own wording from "just memorizes more" to "mostly memorizes more",
because the tree did improve slightly. I made the calls: use the
diabetes data, keep the title with narration that says "barely" and
gives the real numbers, use the 50-split medians for every claim and the
single split only for the picture, and accept the flags with the
suggested handling.

**What I understand now, and what I still don't:** I understand now that
real outcomes mix a pattern with noise, and a model flexible enough to fit
every training case learns the noise as if it were a rule -- so its
score on its own training data measures memory, not skill. More data
helps a model that has to find the pattern, but a model that can
memorise everything mostly memorises more. The fix is to limit it, not
just to feed it. I still don't understand how to choose that limit well
in practice -- how far to restrict a model before it starts missing the
real pattern instead of the noise.
