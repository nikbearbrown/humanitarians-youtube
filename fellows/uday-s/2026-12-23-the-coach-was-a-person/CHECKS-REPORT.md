# CHECKS-REPORT — The Coach Was A Person

Written before the first slate compiled, per the PROOF GATE.

**10 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, topic question answered |
| B01 | BLUF | SHOW | the three interventions, separated (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | EVIDENCE | SHOW | four dollar outcomes with their context, cited (Manim) |
| B04 | EVIDENCE | SHOW | the quoted definition of coaching (Manim) |
| B05 | EVIDENCE | SHOW | the AI paper assessed and declined (Manim) |
| B06 | FALSIFIABILITY | SHOW | four limits, including a 403 (Manim) |
| B07 | VERDICT | SHOW | rubric scored, then both sides (Manim) |
| B08 | YOUR TURN | SHOW | composer, scaffold + GOOD/BAD |
| B09 | OUTRO | SHOW | title-restate card |

## Slug check

`the-coach-was-a-person` was confirmed absent from `D:\Projects\youtube` before
anything was written. That check is now routine after a previous build reused a
delivered episode's slug.

## GATE L — library-first, with one candidate opened

Searched: three stacked intervention chips, dollar-outcome figure rows, a quoted
definition with chips, and a source-assessment red-flags layout.

**`LinkedInRedFlags` scored 8.5 and was flagged `[derived text — open the
file]`, so it was opened**, as the rule requires. It is RENDERABLE and — unlike
`BarChart`, declined two reels ago — it draws from the **CLAUDE** token set, so
the palette would have matched.

**It is still a miss.** Its props are `sparkLine` only, and its three cards come
from a hardcoded module constant `FLAGS`. It would render LinkedIn's claims
under this reel's narration, which a citation-carrying beat must never do.
Same shape as `TeachClaudeFig2` two reels ago: right structure, no data prop.

All four searches are logged as misses. Reused unchanged: `ClaudeComposerAsk`,
`ClaudeTitleOutro`.

## How the commissioned topic was handled

The brief assumes AI is the instrument. The honest finding is that the
instrument with randomised, dollar-level evidence is a **human coach**, and that
the AI-specific literature currently amounts to a registered design in a venue
that could not be established as sound.

B01 splits information, tools and coaching so the viewer can see which one the
evidence is about. B05 shows the AI paper and the reasoning for declining it
rather than leaving a silent gap. B07 is genuinely two-sided: the reach-and-cost
case for a model is made in earnest, because coaching does not scale and the
average client in this trial earned $22,110.

## Teaching arc

```
PREMISE SPLIT ✓    B01 — information, a tool, and coaching are three different
                   interventions with three different evidence bases.
FRAMEWORK ✓        B02 — WHO OR WHAT DELIVERED IT / BEHAVIOUR OR DOLLARS /
                   RESULTS FOR THE THING BEING SOLD, shown AS A STRUCTURE.
REUSABLE RUBRIC ✓  All three work on any behaviour-change product. B08 turns
                   the first on whatever the viewer is being sold.
HARD OUTCOMES ✓    B03 — bank balances, collections debt and credit scores
                   under random assignment, not a satisfaction survey.
THE FINDING ✓      B04 is the hero: the report's own words describe asking,
                   co-developing, and holding accountable — a relationship,
                   and the thing an app most obviously is not.
SOURCE HYGIENE ✓   B05 shows the single paper that matches the brief and the
                   two independent reasons it is not evidence: no results, and
                   a venue with no publisher, no indexing, an author-paid fee
                   and injected spam.
FALSIFIABILITY ✓   B06 carries four limits, including that a 403 removed the
                   app evidence entirely and that the resulting asymmetry is
                   about reach, not about fact.
ATTRIBUTION ✓      B06 names the Urban Institute as the trial's author; CFPB is
                   the summary this reel read.
BOTH SIDES ✓       B07's excitement line is specific and economic: reach and
                   cost for people who will never get a human coach.
SCAFFOLDED TASK ✓  B08 — what does it do when you ignore it. GOOD/BAD included.
NO-SOURCE-NO-VERDICT ✓  Five Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B08 "Your turn." ·
                   B09 title restate.
```

## The risks, and what answers them

- **Dressing someone else's result in AI language.** The central error available
  here. B01 and B04 make the delivery mode explicit, and FACTCHECK records that
  no figure in this reel is about AI.
- **Implying apps don't work.** The app trial was unreadable (403), so no app
  claim is made in either direction, and B06 says the asymmetry is mine.
- **Citing a paper because it matches the title.** B05 exists to show the
  opposite discipline.
- **Sounding like financial advice.** No product, bank or app is named; no
  recommendation is made to any individual; the population is stated.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B08, B09.
- **No bar charts anywhere**: the figures are a percentage, two dollar amounts
  and a credit-score delta from two programmes; a shared scale would be false.
- Every group fills the 4.2-unit body band; every beat lands its citation by
  ~45% of runtime.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B09 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as every reel in this series.

Every data beat passed on the first render, and GATE A was clean on all seven
before rendering. Motion histogram: build 4, fade 3, resolve 2, reveal 1 —
`build` at 40%, on the pantry cap rather than over it, so no relabelling was
needed.
