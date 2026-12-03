# CHECKS-REPORT — One Defect, Ninety-Five Times

Written before the first slate compiled, per the PROOF GATE.

**12 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, the week's ask answered |
| B01 | PROBLEM | SHOW | the three-episode progression from reading to rule (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | CLI | SHOW | composer, the detection ask |
| B04 | CODE | SHOW | the four shapes, verbatim from `3afab8c` |
| B05 | OUTPUT | SHOW | two mechanisms with measured exit codes (Manim) |
| B06 | OUTPUT | SHOW | the totals and the tool's own reframe (Manim) |
| B07 | OUTPUT | SHOW | two promoted recipes flagged, and why they stand (Manim) |
| B08 | FALSIFIABILITY | SHOW | an independent recount, and two misses (Manim) |
| B09 | SUMMARY | SHOW | why nothing broke, and this repo's own `\|\| true` (Manim) |
| B10 | NEXT STEPS | SHOW | composer, scaffold + GOOD/BAD |
| B11 | OUTRO | SHOW | title-restate card |

## GATE L — library-first

Searched before authoring: a three-stage progression with arrows, a defect tally
with a reframe card, an independent-reimplementation comparison, and a two-
variant exit-code comparison. Genuine miss on all four — every candidate is
topic-locked to another season and exposes only `sparkLine`. The seven Manim
beats are authored as data animations and the miss is logged. Reused unchanged:
`ClaudeComposerAsk`, `ClaudeCodeBeat`, `ClaudeTitleOutro`.

## Teaching arc

```
PREMISE ✓          B01 — a defect you can only find by reading is not a
                   control. Two episodes of hand-finding become one rule.
FRAMEWORK ✓        B02 — CAN THE CHECK FAIL / N DEFECTS OR ONE DEFECT N TIMES /
                   WHAT DOES IT DO TO THE RECORD, shown AS A STRUCTURE first.
REUSABLE RUBRIC ✓  All three transfer to any codebase that adds a new linter.
                   B10 turns them on the viewer's own repository.
WORKED EXAMPLE ✓   B04 shows the four shapes; B05 runs two of them against
                   planted defects and reports measured exit codes.
THE COUNTING IDEA ✓ B06 is the title: 494 findings are not 494 problems. The
                   tool prints the reframe itself, which is the best idea in
                   the commit and is quoted rather than paraphrased.
GOVERNANCE ✓       B07 answers the hard question a new check always raises —
                   it flags two already-promoted recipes, and the statuses
                   stand because neither sign-off relied on the tests.
FALSIFIABILITY ✓   B08 is the strongest in the series so far: the detector was
                   REIMPLEMENTED independently, in a different language, from
                   the prose description, and reproduced 473 exactly with the
                   same split — and it still carries two misses, including
                   arithmetic that contradicts the commit's own framing.
ORIGINAL FINDING ✓ B09 — this repository's `package.json` ends a script in
                   `\|\| true`, the exact shape the new checker reports, outside
                   the checker's reach.
SCAFFOLDED TASK ✓  B10 — search, then count properly. GOOD/BAD included.
NO-SOURCE-NO-VERDICT ✓  Six Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B10 "Your turn." ·
                   B11 title restate.
```

## The risk, and what answers it

- **Sounding like the repository is in bad shape.** The opposite is the point:
  494 findings are one template defect, the checker is deliberately unwired so
  it could not break a build, and the two promoted recipes stand on sign-offs
  that never relied on the tests. B06, B07 and B09 all carry that weight.
- **Overclaiming the reproduction.** B08 states plainly that two things did not
  reproduce, including that the commit's own "15 to 494" framing does not add
  up against a figure the same commit produces.
- **Overclaiming the false positive.** The bare-`[TODO]` trap is labelled
  "latent — none in the repo today" on screen, because that is what it is.

## Read-only discipline

`snickerdoodle check --all` was run only after reading the CLI source and
confirming both of its write calls live in `cmdGate`. `npm run verify`,
`snickerdoodle gate` and `snickerdoodle run` were all left unrun; the commit's
claim that verify passes is attributed and never shown as a figure.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B03, B04, B10, B11.
- Panel lines are kept short so each fitted group's natural aspect stays near
  2.9:1 and `fit_src()` scales it up; every beat lands its citation by ~45%.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B11 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as episodes 12–14.

Every data beat passed on the first render. Motion histogram: fade 4, build 3,
reveal 3, resolve 2 — `fade` at 33%, under the cap, with no relabelling needed.
