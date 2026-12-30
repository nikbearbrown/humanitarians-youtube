# FRICTIONAL — It Only Happens At Scale

A dated record of the process behind this piece of work, kept beside the
evidence it describes. Append; never rewrite an earlier entry.

---

## 2026-12-25 — I offered a topic we had already shipped

**What I tried and expected.** The candidate list had drained to eight, and
the registry's own note says to refill it before it empties. So I offered
four options: two vetted ones from the list, and two refills I wrote myself.

**Jainil asked, before choosing: "before giving options do you check that we
dont repeat anything?"**

I had checked. I had read the do-not-repeat list — eighteen entries — and the
options table, immediately before writing. What I had not done was check my
own two refills against the **full registry of twenty-nine shipped rows**,
only against the summary list.

So I ran that check properly, and one of my four was a duplicate.
*"Two features, same information, half the credit"* is
`dae-your-feature-importance-is-lying`, shipped 2026-10-02, whose thesis reads
*"Importance measures what a model would miss, not what matters — duplicate a
signal and you hide it."* That is the same mechanism. I had even told him it
was distinct from that reel, which it is not.

**Where it resisted.** The failure is specific and worth naming: the
do-not-repeat list is a *summary*, written by me, at one line per topic. A
candidate can look clear against the summary and still be covered in the
registry row, because the row carries the measurements and the summary
carries the headline. The vetted options were safe precisely because they had
already survived this check once. The refills had never been checked at all.

**What I did.** Withdrew it before he chose, with the reason stated. Changed
the rule: **a refill is checked against all shipped registry rows before it
reaches him, not against the do-not-repeat summary.** That check now runs as
part of generating options rather than after being asked for it.

**What Claude contributed and what I accepted.** Claude proposed four
candidates; one was withdrawn as a duplicate after Jainil asked whether the
check was being done. He chose from the remaining three.

**What is now understood.** A question like "do you check?" is worth treating
as a real audit request rather than a request for reassurance. The honest
answer was "yes, but against the wrong list", and that only became visible
because I went and re-ran it instead of answering from memory.

---

## 2026-12-25 — a good library hit, declined

**What I tried and expected.** GATE L returned `RareEventGrid` as the top
landscape hit, and on the face of it this is exactly the component for a reel
about rare events: a population of cells with a handful marked.

**Why it was not used.** Its props are `truePositives` and `falsePositives`,
and its documented purpose is *"the whole base-rate argument in one picture:
the false alarms visibly swamp the real case."* That is the argument of
`ai-accuracy-is-lying-to-you`, shipped 2026-09-18 — and the adjacency to that
reel was the exact risk I flagged when offering this topic.

This reel has no classifier, no false positives and no base-rate claim.
Wiring it to that component would have dragged the old framing in visually
even though the narration never makes it. A viewer who has seen both would
have read it as the same reel twice.

**What is now understood.** A library hit is a lead, not an instruction. GATE
L exists to stop me building what already exists; it does not oblige me to
use something whose *argument* is wrong even when its *shape* is right.
Declining is not a PUNT either — nothing is missing from the library, so
there is nothing to log to `TEMPLATE-MISSES.md`.

**What is still open.** The library has no generic "population grid with a
marked minority" component free of the base-rate framing. I did not build one
because this reel did not need it — the bar chart and the paired bars carry
the argument. If a third reel wants that picture, that is the time.

---

## 2026-12-25 — the preflight earned itself back in one week

**What I tried and expected.** `check_props.py` was written last week after
two finished masters shipped past every gate with a third of the writing
missing (A29) and another channel's handle on screen (A30). I expected it to
feel like overhead.

**It was clean on the first pass.** Both `ClaudeComposerAsk` beats set
`folderLabel` explicitly, every prop key matched its schema, and no beat was
re-rendered for a prop error. Last week the same reel shape cost four
re-render cycles.

The cost of running it is about two seconds. The thing it replaces is a
fifteen-minute render followed by a contact-sheet read.

**What is still open.** Unchanged from last week: it is a text-level reader
of the zod schema, not an evaluator. Unions, refinements and computed
defaults are reported as unchecked rather than guessed at.

---

## 2026-12-25 — the screen said 0.0 where the number was 0.01

**What happened.** Everything about this reel passed. Both cuts compiled, both
GATE V reports came back 16 frames / 0 BLOCKER / 0 MAJOR, the prop preflight
was clean, the evidence reproduced byte-for-byte. Jainil asked whether we
would hit the same problems as last week. I said the three known failure modes
were each explicitly checked — and then admitted I had not actually **looked**
at this reel's frames this session, and offered to.

**What the frames showed.** B03's left-hand column read:

```
0.0   0.1   0.5   1.0   3.0
```

The first value is **0.01** — the expected number of times a 1-in-10,000
defect fires in 100 test rows. `PairedBars` prints one decimal place by
default, because it was written for percentages, so 0.01 rendered as **0.0**.

The narration over that frame says *"in a hundred test rows it is expected to
fire one hundredth of a time."* The screen said zero. For a reel whose entire
argument is that a small test cannot distinguish a rare defect from no
defect, printing the rare defect's expected count as **0.0** is the worst
available rounding.

**Why nothing caught it.** GATE V measures ink coverage and edge bleed — the
frame is well composed and the digits are legible. The prop preflight checks
that props *exist* and have the right shape, not that a formatting default
suits the quantity. The numeric reconciliation compares props against the
results file, and the prop **was** 0.01; it is the rendering that lost it.
Three automated checks, and the defect lives in the gap between all of them.

**Fixed.** `decimals: 2` on B03, in `build_sheet.py` so it survives a rebuild,
and propagated to the Short's own sheet — which had been derived before the
fix and would otherwise have shipped the defect in portrait. Both cuts
re-rendered that one beat, recompiled, and re-passed GATE V.

**What is now understood.** This is the fourth thing this week caused by a
shared component doing exactly what it was built to do for a different reel,
and the second this week that no gate could see. The pattern is now clear
enough to state: **automated checks confirm that a frame is well-formed; only
a human-equivalent read confirms it says what you meant.** Reading the contact
sheet is not a formality to be skipped when the reports are green — green
reports are precisely when it is the only check left.

I would not have looked if I had not been asked.
