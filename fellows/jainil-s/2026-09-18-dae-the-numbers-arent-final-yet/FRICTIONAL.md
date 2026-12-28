# FRICTIONAL — The Numbers Aren't Final Yet

*Draft written from the build session. Edit into your own voice before relying
on it; the facts are accurate, the framing is a starting point.*

---

## 2026-09-18 — picking a topic that is actually mine

**What I tried and expected.** The brief was an independent research video on a
data-analytics-engineering topic. My first instinct was something generic about
dashboards or statistics.

**What changed my mind.** My role is building validation tooling and reporting
for a YouTube content pipeline. The strongest position available is that the
pipeline *is* the subject matter — I have first-hand material nobody else has.
Data freshness came out of that: platform metrics are revised after you first
read them, so comparing a fresh number against a settled one measures the
settling rather than performance.

**Where it resisted — sourcing.** Plenty of blog posts quote precise per-metric
delay tables ("views 2–3 hours, retention 24–48 hours"). None of them trace to
anything Google published. I cut all of them. What survived is YouTube's own
Help documentation, quoted verbatim — eight rows in `SOURCES.md`, including the
platform stating outright that it "may temporarily slow down, freeze, or change
your metric count."

I also cut every magnitude. The reel argues direction and mechanism only,
because I could not source a defensible number for how much a value moves. The
one chart that shows numbers carries a caption on screen saying the direction
is documented and the size is not.

**What Claude contributed, and what I accepted or changed.** Claude proposed
the topic list and I picked from it; it did the sourcing and flagged which
claims would not survive scrutiny. I accepted the discipline of cutting rather
than softening — it would have been easy to say "often drops significantly" and
keep the punch. I rejected building the reel around the revenue-delay figure
YouTube *does* publish, because this video is about view metrics and importing
a revenue number would misrepresent it.

**Where it resisted — the portrait cut.** Deriving the 9:16 Short exposed
things the landscape master never did. The channel-title chip was positioned a
fixed 40 pixels from the bottom while its height scales with the canvas, so on
a taller frame it sat outside title-safe on every single beat. And the Short's
auto-generated endcard was hardcoded to sign off with a different channel's
handle — it would have ended a Humanitarians AI video on someone else's name.

**What is understood now.** Building both aspect ratios is not two
deliverables, it is a second test of the pipeline. Four real bugs only appeared
because a 9:16 cut exercised code paths 16:9 never touched.

---

## 2026-09-25 — the citation that was never mine

**Where it resisted.** The pull-quote scene used in this reel had a citation
hardcoded into its body — a paper this video never used, rendering small and
grey in the corner where provenance normally goes. Found while building the
next pair. This video had already been staged.

**What I did.** The line became a prop defaulting to empty; re-rendered and
re-mastered; verified by cropping the frame rather than trusting the change.

**Still open.** Twenty-one other components in the library carry the same
string. They are named for the specific figures they reproduce, so the citation
is probably correct in those — but that is a judgement, not a check I ran.

---

## 2026-09-28 — parity check

A cross-date comparison found this folder still holding a pre-fix archive copy
of the master under `mp4/`, carrying the old citation. Deleted. The lesson is
recorded: re-mastering a video does not update every copy of it on disk.
