# CHECKS-REPORT — Compared To What?

Written before the first slate compiled, per the PROOF GATE.

**11 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, topic question answered |
| B01 | BLUF | SHOW | the four problems, the fourth marked (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | EVIDENCE | SHOW | the benchmark's four models with a persistence baseline, cited (Manim) |
| B04 | EVIDENCE | SHOW | the win quantified beside the winning score, cited (Manim) |
| B05 | EVIDENCE | SHOW | the three W.I.S.E. scenarios, cited (Manim) |
| B06 | EVIDENCE | SHOW | the hindsight, quoted and attributed (Manim) |
| B07 | FALSIFIABILITY | SHOW | three limits, including an unreadable source (Manim) |
| B08 | VERDICT | SHOW | the rubric scored, then both sides (Manim) |
| B09 | YOUR TURN | SHOW | composer, scaffold + GOOD/BAD |
| B10 | OUTRO | SHOW | title-restate card |

## GATE L — library-first, and one hit declined with a reason

Searched before authoring: a four-item split column, model-comparison bars with
a baseline, a quoted-assumption card with a selection flow, and unticked limit
rows.

**`BarChart` (Codex interface template library) is a genuine HIT, not a miss.**
It is marked RENDERABLE, its props are generic — `title, data, accentIndex,
unit` — it auto-scales to the data's maximum, and it supports exactly the
single-accent treatment B03 and B05 need. It was read before anything was
authored, as the rule requires.

**It is declined for one stated reason: palette.** `BarChart` draws from the VOX
token set and accents with `VOX.TEAL`. This reel is `brand_key: claude-hai` with
the Claude palette — CREAM ground, INK text, TERRA accent — and every other beat
in it uses that language. Dropping a teal-accented chart into the middle would
break the reel's only visual rule for the sake of reusing a component.

That is a decline, not a PUNT: the component works and the search found it, so
nothing is logged to TEMPLATE-MISSES.md for it. The other three searches were
genuine misses and are logged.

Reused unchanged from the library: `ClaudeComposerAsk`, `ClaudeTitleOutro`.

## How the commissioned topic was handled

The brief was **"How AI is used to predict forest fires"**. A tour of techniques
would be filler. B01 splits the phrase into four genuinely different problems —
fire danger, ignition, detection, next-day spread — states that only the last is
what these sources measure, and narrows the reel to it explicitly. Every figure
that follows is about next-day spread and nothing else.

## Teaching arc

```
PREMISE SPLIT ✓    B01 — "predict forest fires" is four problems, not one, and
                   the reel says which one it is answering.
FRAMEWORK ✓        B02 — WHICH PREDICTION IS THIS / COMPARED TO WHAT / WHAT
                   DOES THE SCORE MEAN WHEN FIRE IS RARE, shown AS A STRUCTURE
                   before any figure.
REUSABLE RUBRIC ✓  All three work on any rare-event prediction claim. B09 turns
                   them on a claim the viewer finds themselves.
WORKED EXAMPLE ✓   B03 gives a full results table including a non-learned
                   baseline; B04 reads it both ways honestly.
BOTH READINGS ✓    B04 is the balance beat: the win is real AND the winner
                   scores 28.4. Neither half is dropped.
SECOND SOURCE ✓    B05 moves to an operational system assessed over 19,848 burn
                   days, so the reel is not resting on one paper.
FALSIFIABILITY ✓   B07 carries three limits, and the first one COST the reel
                   two claims: the W.I.S.E. conclusion could not be read, so
                   material that would have strengthened the argument is absent
                   and said to be absent.
SOURCE CORRECTION ✓ B07 shows the benchmark paper's "at least 6%" against its
                   own table's 5.9.
HONEST GAP ✓       B07 states that the base rate is not in the readable text, so
                   no coin-flip comparison is offered.
FRICTION ✓         B06 tells a viewer that the better-looking score was chosen,
                   per day, against the outcome that actually happened.
SCAFFOLDED TASK ✓  B09 — find the baseline, then ask whether it existed at
                   forecast time. GOOD/BAD included.
NO-SOURCE-NO-VERDICT ✓  Six Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B09 "Your turn." ·
                   B10 title restate.
```

## The risks, and what answers them

- **Calling W.I.S.E. an AI model.** It is a fire-behaviour simulation engine.
  The reel uses it as the operational comparison and never calls it machine
  learning. This is the central error available in the topic.
- **Generalising from spread to all wildfire prediction.** B01 exists to stop
  it, and FACTCHECK.md records that no figure here speaks to ignition, danger
  rating or detection.
- **Sounding like a debunk.** B04 quantifies the win before reading it
  sceptically, and B08's excitement line is specific: a public benchmark that
  ships a persistence baseline, and an operational assessment across nearly
  20,000 burn days instead of a few case studies, is the field getting more
  honest, not less.
- **Putting two metrics on one axis.** B03 is AUC-PR and B05 is F1, on different
  tasks. They are drawn as separate bar sets with their own references and are
  never placed on a shared axis.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B09, B10.
- Each bar set draws its empty scale track first; bars are proportional and each
  carries its own number.
- Every group is sized to fill the 4.2-unit body band, and every beat lands its
  citation by ~45% of runtime.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B10 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as every reel in this series.

**Every data beat passed on the first render**, as did the previous two reels.
The two layout rules — size each group to fill the 4.2-unit body band, and land
the citation strip by ~45% of runtime — are now applied during authoring rather
than discovered by the gate.

Motion histogram on the master: fade 3, build 3, reveal 3, resolve 2 — `fade` at
27%, comfortably under the pantry cap, with no relabelling needed.
