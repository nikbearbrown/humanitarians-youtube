# CHECKS-REPORT — A Label Is Not A Fix

Written before the first slate compiled, per the PROOF GATE.

**11 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, topic question answered |
| B01 | BLUF | SHOW | the six on-call jobs, two marked (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | EVIDENCE | SHOW | 0.766 with its metric and scope, cited (Manim) |
| B04 | EVIDENCE | SHOW | 163 of 653 never-seen categories, cited (Manim) |
| B05 | EVIDENCE | SHOW | 39% / 35% on free-text root cause, cited (Manim) |
| B06 | EVIDENCE | SHOW | hallucination rates and the abstention behind them (Manim) |
| B07 | FALSIFIABILITY | SHOW | four limits, two internal to the papers (Manim) |
| B08 | VERDICT | SHOW | rubric scored, then both sides (Manim) |
| B09 | YOUR TURN | SHOW | composer, scaffold + GOOD/BAD |
| B10 | OUTRO | SHOW | title-restate card |

## GATE L — library-first, with one high-scoring hit read and rejected

Searched: a six-item split column with two marked, a figure card with a metric
qualifier, a seen-versus-unseen split, and hallucination-rate bars where lower
is better.

**`TeachClaudeFig2` scored 14.0 — the highest a search in this series has
returned — and was read in full.** It is RENDERABLE and structurally exactly
what B06 needs: a three-bar "lower = better" rate chart with a staged reveal.

**It is rejected as a genuine miss, not a decline.** Its props are `sparkLine,
phase` only; the values (22% → 15%, from Anthropic's "Teaching Claude why") are
baked into the component. There is no `data` prop, so it cannot carry 40 / 12 /
4. Rendering it would put another source's figures on screen under this reel's
narration, which is the one thing a citation-carrying beat must never do.

This is the opposite case to the previous reel's `BarChart`, which was generic
and reusable but carried the wrong palette and was therefore *declined*. A
component that cannot take the data is a miss and is logged as one. All four
searches are logged.

Reused unchanged: `ClaudeComposerAsk`, `ClaudeTitleOutro`.

## How the commissioned topic was handled

The brief asked about AI on-call **instantly addressing** customer issues. B01
splits on-call into six jobs — detect, triage, diagnose, mitigate, verify,
communicate — and shows that "address" means diagnose *and* mitigate, while both
papers measure diagnosis alone. Everything after B01 is scoped to diagnosis, and
the title states the conclusion.

## Teaching arc

```
PREMISE SPLIT ✓    B01 — on-call is six jobs; "instantly address" names two of
                   them, and the evidence covers one.
FRAMEWORK ✓        B02 — WHAT IS BEING SCORED / THE ONE NOBODY HAS SEEN / WHO
                   ACTS ON IT, shown AS A STRUCTURE before any figure.
REUSABLE RUBRIC ✓  All three work on any incident-response claim. B09 turns the
                   second on the viewer's own last ten incidents.
WORKED EXAMPLE ✓   B03 gives the quoted figure with its real metric and scope.
THE BOUND ✓        B04 is the hero: the same paper reports that 24.96% of its
                   incidents had a category never seen before, which bounds
                   what any history-trained classifier can reach.
SECOND SOURCE ✓    B05 moves to the harder free-text task on a different, much
                   larger dataset, so the reel does not rest on one paper.
FRICTION ✓         B06 shows that the lowest hallucination rate is bought with
                   lower overall accuracy and 66% abstention — uncomfortable,
                   quoted, and the right thing for an on-call tool to do.
FALSIFIABILITY ✓   B07 carries four limits, two of which are wording
                   mismatches INSIDE the sources: "RCA accuracy" vs "Micro-F1",
                   and "a large IT corporation" vs "Microsoft".
HONEST GAP ✓       B07 states that no category count is given, so no guessing
                   baseline can be offered.
BOTH SIDES ✓       B08's excitement line is specific and real: the diagnostic
                   collection module has been deployed for over four years.
SCAFFOLDED TASK ✓  B09 — ask about the unseen ones. GOOD/BAD included, and the
                   GOOD outcome is the tool admitting ignorance.
NO-SOURCE-NO-VERDICT ✓  Six Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B09 "Your turn." ·
                   B10 title restate.
```

## The risks, and what answers them

- **Reading 0.766 as "fixes 76.6% of incidents".** The single biggest error
  available in this topic, and the reason B03 names the metric and the task on
  screen and the reel is titled as it is.
- **Sounding anti-AI.** B08 names the genuinely deployed component and credits
  it; B06 treats abstention as a virtue rather than a failure.
- **Implying either system acts autonomously.** Neither does. B03 and B08 both
  state that the output reaches an engineer.
- **Using an unverifiable figure.** The preprint claiming 80–85% accuracy and
  "90 minutes to under 5" is excluded entirely; SOURCES.md records why.
- **Putting two different rates on one axis.** B05 (right) and B06 (wrong) are
  separate sets with separate references, and B06 says lower is better out loud.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B09, B10.
- Each bar set draws its empty scale track first; bars are proportional and
  carry their own numbers.
- Every group fills the 4.2-unit body band; every beat lands its citation by
  ~45% of runtime.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B10 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as every reel in this series.

Every data beat passed on the first render. GATE A caught one thing during
authoring: B05's longer bar labels pushed the value column past the safe x-edge,
fixed by narrowing that set's track to 4.6 units rather than shortening labels
that carry the distinction between the two model families.

`build` came back at 5/11 (45%), over the pantry cap. B06 was relabelled
`reveal`, which is accurate: it reveals three pre-composed bars against a scale
track drawn before them. Final histogram: build 4, fade 3, reveal 3, resolve 1.
