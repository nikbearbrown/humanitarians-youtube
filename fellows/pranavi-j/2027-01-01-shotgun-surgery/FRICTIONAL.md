# FRICTIONAL — contemporaneous build-time friction log, Shotgun Surgery

Dated, honest, in-the-moment notes on where this build actually caught friction — kept separate
from `BUILD-LOG.md`'s more structured account.

**2027-01-01, planning.** Quick check at the start: a sibling folder,
`../2027-01-01-the-score-that-didnt-get-the-memo/`, already existed under a different title and a
different `beat_sheet.json` schema (`"builder": "work-report"`, `"report_type":
"weekly-work-report"`). Confirmed by direct metadata read that this is the separate companion Work
video for this week, not a wrong-slug attempt at this build, and left it untouched.

**2027-01-01, demo design.** The obvious move for the falsifiability demo (B05) would have been to
just re-run L1's real 9/408 numbers again — but that would only repeat the companion Work video's
own verification, not add an independent falsifiability test. Built a genuinely separate concern
instead: not just "floor effect vs. merely rare" (last week's shape) but "same concept scattered
vs. code that coincidentally shares a number" — a distinction specific to this smell, since the
whole point of shotgun surgery is that it's about CONCEPTUAL identity, not textual similarity.
Took a beat to land on the right contrast case (a retry-count default and a pagination-size default
that happen to both equal 5 today) that wouldn't just be a restatement of the keyword-list example.

**2027-01-01, the GATE B overlap scare.** The single most interesting catch of this build. B05
failed GATE B with a reported 93% text-on-text overlap between the title and a panel label — and
the instinct was to assume this was some kind of audit fluke, since the EXACT same
`to_edge(UP)`/`to_edge(UP, smaller buff)`/`next_to(top_rule, ...)` arrangement is copied verbatim
from the sibling `floor-effects` reel, which reportedly rendered with zero GATE B errors. Rather
than trust that assumption, built a standalone Manim probe (construct just those three mobjects,
print their y-extents, no rendering) — and confirmed the overlap was REAL, and that the identical
numbers from `floor-effects`' own B05 text ALSO overlap by the same geometry, just never sampled at
a bad moment by that run's own GATE B pass. That's a genuinely uncomfortable finding: a shipped,
previously-"clean" reel has the same latent defect, just not caught. Fixed this build's instances at
the root (`next_to(title, DOWN, ...)` instead of a second independent `to_edge`), which is strictly
more robust regardless of title height — and did not go back to modify `floor-effects` itself,
since that reel is out of scope for this build.

**2027-01-01, the B03 scale-factor near-miss.** A second, separate latent issue in the same copied
pattern: `floor-effects`' B03 uses `cards.scale(1.42)` and its own body text happened to compute to
just under the safe-width cap (12.29 vs. 12.6). This build's body text for the same scale factor
computed to 13.58 — a real, measurable edge-bleed, not a flaky gate. Caught by GATE V (not GATE B)
on the first true overlay-free candidate test, which is exactly the discipline this build was told
to follow: never trust the review slate's own number in either direction. Fixed by reducing the
scale to 1.25 (verified via the same kind of standalone geometry probe before re-rendering, rather
than guessing-and-checking against full 4K renders each time — much faster iteration).

**2027-01-01, vertical layout, five small iterations instead of one big one.** Bumping every 2-line
portrait title's `to_edge(UP)` buff from ~0.48 to 0.65 (to fix B02's real top-edge overflow) had a
domino effect: B03's citation block and B05/B06/B07's standalone closing lines were all positioned
relative to elements that shifted down by the same 0.17 units, and two of them (B03, B05) then
pushed past the BOTTOM safe edge instead. Each was verified independently via the standalone probe
before re-rendering — resisting the temptation to "fix one, assume the rest are now fine by
analogy," which is exactly the mistake the sibling reel's own BUILD-LOG flags for its own vertical
B02 miss. B06 then surfaced a genuine trade-off: tightening `fit()` caps to fix a borderline
(exactly-at-the-limit) horizontal edge-bleed shrank the visible content enough to fail the 55%
fill-minimum MAJOR check on the VERY NEXT overlay-free test — caught only because that test was run
again after the horizontal fix, not assumed clean because "it passed GATE B this time." Recovered
the lost fill honestly (bigger fonts, bigger badge, more real vertical spacing) rather than by
re-widening past the safe edge that had just been fixed.

**What this confirms:** the review-slate burn-in false positive is real and exactly matches the
documented pattern from the sibling reel — but treating ANY gate result (review-slate OR a prior
reel's "it passed") as proof of correctness, instead of re-deriving the actual geometry when
something looks borderline, would have shipped at least three real, visible defects in this build
alone. The standalone Python/Manim geometry probe (construct the mobjects, print positions, no
render) turned out to be far faster and more reliable for iterating on layout fixes than
re-rendering the full 4K scene each time just to see if a number moved.
