# CHECKS-REPORT — Fifty Either Way

Written before the first slate compiled, per the PROOF GATE.

**12 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, the week's ask answered |
| B01 | PROBLEM | SHOW | the pipeline, ending in one number (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | CLI | SHOW | composer, the measurement ask |
| B04 | CODE | SHOW | the aggregator's two fallbacks, verbatim |
| B05 | OUTPUT | SHOW | three cases with their real output (Manim) |
| B06 | OUTPUT | SHOW | both corpora reading 50 (Manim) |
| B07 | OUTPUT | SHOW | the silent 15→12→10 cascade (Manim) |
| B08 | OUTPUT | SHOW | the defect catalogue and its due steps (Manim) |
| B09 | FALSIFIABILITY | SHOW | the recount and two corrections (Manim) |
| B10 | NEXT STEPS | SHOW | composer, scaffold + GOOD/BAD |
| B11 | OUTRO | SHOW | title-restate card |

## GATE L — library-first

Searched before authoring: an identical-outputs side-by-side comparison, a
silent filtering cascade with counts, a defect catalogue with due steps, and a
pipeline chip flow ending in a single number. Genuine miss on all four — the
nearest candidates are topic-locked to other seasons and expose only
`sparkLine`, and one is flagged `[derived text — open the file]`. The seven
Manim beats are authored as data animations and the miss is logged. Reused
unchanged: `ClaudeComposerAsk`, `ClaudeCodeBeat`, `ClaudeTitleOutro`.

## Teaching arc

```
PREMISE ✓          B01 — a recipe nobody had begun, and the decision to run
                   the original's own code before replacing any of it.
FRAMEWORK ✓        B02 — MEASUREMENT OR DEFAULT / WHAT IF A SOURCE VANISHES /
                   WERE THE DEFECTS WRITTEN FIRST, shown AS A STRUCTURE first.
REUSABLE RUBRIC ✓  All three work on any pipeline that ends in one number.
                   B10 turns the first on the viewer's own dashboard.
WORKED EXAMPLE ✓   B04 shows the two real lines; B05 runs them on three cases
                   and shows that two of them are byte-identical.
THE FINDING ✓      B06 proves it is not a toy case: the real corpora collide
                   at 50 with 14 posts and a whole source between them.
SECOND ORDER ✓     B07 — the cascade that produced those ten posts is silent
                   too, and the type damage ("1.2k" → null) is silent as well.
METHOD ✓           B08 is the part worth copying: 15 defects, each naming the
                   step and field that must catch it, written BEFORE the code.
FALSIFIABILITY ✓   B09 corrects the author's own commit message twice — the
                   six-breaks/seven-assertions distinction, and the "82" that
                   is bounded at 91 rather than reproduced.
SELF-IMPLICATION ✓ Both corrections are to this author's own commit, and the
                   subject recipe is this author's own week of work.
SCAFFOLDED TASK ✓  B10 — starve a metric and look. GOOD/BAD included.
NO-SOURCE-NO-VERDICT ✓  Six Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B10 "Your turn." ·
                   B11 title restate.
```

## The risks, and what answers them

- **Reading as a criticism of another contributor.** The original workflow is
  another author's and is quarantined; the reel reports what its code does on
  invented data, never edits it, and makes the point about the *pattern* (a
  default inside the valid range) rather than the person. The recipe text is
  explicitly left untouched and stays `DRAFT`.
- **Sounding like a claim about markets or Reddit.** Every post in the corpus
  is invented and the tickers are fictional (FAKEA–FAKEE). No claim is made
  about real sentiment, real tickers, or any investment decision. SOURCES.md
  states this.
- **Overclaiming the reproduction.** B05 is my own copy of two lines, run
  standalone; the citation strip says so. The corpora figures in B06–B08 come
  from the manifest, which records the original's behaviour.
- **Overclaiming the counts.** B09 shows exactly which figures I could
  reproduce and which I could only bound.

## Read-only discipline

Two things were executed, both after checking they could not touch the tree:
the recipe's self-test (temp directory outside the repo; `git status` verified
clean afterwards) and my own copy of two lines in a scratch file. `npm run
verify`, `snickerdoodle run` and `snickerdoodle gate` were all left unrun, and
the commit's verify result is attributed rather than shown.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B03, B04, B10, B11.
- Panel lines are kept short so each fitted group stays near a 2.9:1 aspect and
  `fit_src()` scales it up; every beat lands its citation by ~45%.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B11 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as episodes 12–15.

Every data beat passed on the first render, and GATE A was clean on all seven
before rendering. Motion histogram: fade 4, build 4, reveal 2, resolve 2 —
`fade` at 33%, under the cap, with no relabelling needed.
