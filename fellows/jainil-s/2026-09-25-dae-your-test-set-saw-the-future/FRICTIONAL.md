# FRICTIONAL — Your Test Set Saw the Future

*Draft written from the build session. Edit into your own voice before relying
on it; the facts are accurate, the framing is a starting point.*

---

## 2026-09-25 — moving the research track toward ML

**What I tried and expected.** The brief put this slot on data-analytics
engineering. I asked to move it toward data science and ML instead, and to open
it as a learning log — "this week I learned…" rather than "here is a thing."

**Where that needed care.** Claude flagged that pure ML might drift from what
was actually asked for, and proposed topics sitting on the boundary instead:
real ML problems whose cause is a data pipeline. That was the right correction
and I took it. Temporal leakage qualifies — it is an evaluation failure caused
entirely by how the data was split.

**What resisted — finding evidence that could not be argued with.** The claim
is that the standard tool is wrong for this data. The strongest possible
support is the standard library saying so about itself, and scikit-learn does:
its `TimeSeriesSplit` documentation states plainly that other cross-validation
methods "are inappropriate, as they would lead to training on future data and
evaluating on past data." Quoted verbatim on screen with attribution.

**What I cut.** Every figure for how much offline accuracy inflates under
temporal leakage. Blog posts quote dramatic numbers; they are dataset-specific
and I could not trace one to a source that would survive a question. The reel
argues direction and mechanism, and says so.

**Where the build resisted.** The portrait cut failed title-safe checks on the
title line — long titles overflowed because the component sizes its type off
frame *height* alone, which on a narrow canvas is roughly 1.8× the relative
size it has at 16:9. "The Numbers Aren't Final Yet" overflowed where a shorter
title did not. Fixed by capping the size against width as well, which leaves
landscape untouched.

Also notable: the same scene component renders both the broken split and the
correct one. Only the data changes. That turned out to be the clearest way to
show it — the two beats are visually identical apart from where the dots sit,
so the difference *is* the argument.

**What Claude contributed, and what I accepted or rejected.** Claude pushed
back on my framing before building, which saved a reel that would have drifted
from the assignment. I accepted the boundary-topic reframing. I accepted
cutting all magnitudes. I rejected shortening the video's title to dodge the
overflow — fixing the component was the right call, since the next long title
would have hit it too.

**What is understood now.** A gate that only runs on one aspect ratio is only
testing half the work. Three of this week's bugs existed for weeks and only
surfaced when a 9:16 cut was built.

**Still open.** The reel mentions that grouped rows — same user, same device —
leak the same way under a random split. That is true and follows from the same
mechanism, but unlike the temporal case I did not find a library documenting
it in its own words, so it is stated as an extension rather than evidenced.
