# CHECKS-REPORT — One Defect Behind Another

Written before the first slate compiled, per the PROOF GATE.

**12 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, the week's ask answered |
| B01 | PROBLEM | SHOW | the hidden-defect cascade (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | CLI | SHOW | composer, the validation ask |
| B04 | CODE | SHOW | the `row_withheld` flags, verbatim |
| B05 | OUTPUT | SHOW | five defects at their named fields (Manim) |
| B06 | OUTPUT | SHOW | withheld versus kept, and D06 (Manim) |
| B07 | OUTPUT | SHOW | the deferred list and the audit's refusal (Manim) |
| B08 | OUTPUT | SHOW | five independently verified rows (Manim) |
| B09 | FALSIFIABILITY | SHOW | two of my own errors (Manim) |
| B10 | NEXT STEPS | SHOW | composer, scaffold + GOOD/BAD |
| B11 | OUTRO | SHOW | title-restate card |

## Slug check

`mycroft-weekly-one-defect-behind-another` was confirmed absent from
`D:\Projects\youtube` before anything was written to it. That check exists
because the previous episode's build overwrote source files in a delivered
September episode by reusing its slug; see that folder's `LOST-SOURCES.md`.

## GATE L — library-first

Searched: defect-catalogue tick rows, a withheld-versus-kept decision, a
deferred-checks list with a quote, and independent-verification tick rows.
Genuine miss on all four — every candidate is topic-locked to another season and
exposes only `sparkLine`. The seven Manim beats are authored as data animations
and the miss is logged. Reused unchanged: `ClaudeComposerAsk`, `ClaudeCodeBeat`,
`ClaudeTitleOutro`.

## Teaching arc

```
PREMISE ✓          B01 — once a stage may remove rows, it can manufacture a
                   clean result downstream. That is a new failure mode, not
                   present in episode 17's carry-everything step.
FRAMEWORK ✓        B02 — CATCH ITS OWN AND ONLY ITS OWN / WHAT DID IT REMOVE /
                   WHAT DOES CLEAN MEAN, shown AS A STRUCTURE first.
REUSABLE RUBRIC ✓  All three work on any validation stage. B10 turns the second
                   on the viewer's own.
CONTRACT KEPT ✓    B05 closes the loop opened in episode 16: the catalogue
                   named five defects for step 3, with their fields, before the
                   code existed — and step 3 hits exactly those five.
THE FINDING ✓      B06 is the hero: same finding type, opposite decision, and
                   the reason is what the NEXT stage needs.
WHAT CLEAN MEANS ✓ B07 — the step names its own blind spots in a field, and the
                   audit refuses the word "pass" even on a set with no findings.
INDEPENDENT CHECK ✓ B08 — 24 of 24 promoted posts compared field for field
                   against their raw source, by me, with zero differences.
FALSIFIABILITY ✓   B09 carries TWO of my own errors, not the commit's: counting
                   a word instead of reading it, and guessing a schema twice.
                   Both nearly produced a false finding.
HONEST GAP ✓       B09 also names what was not reproduced — the mutation run
                   and `npm run verify` — and attributes both.
SCAFFOLDED TASK ✓  B10 — what does your validator drop, and does the next check
                   need it. GOOD/BAD included.
NO-SOURCE-NO-VERDICT ✓  Six Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B10 "Your turn." ·
                   B11 title restate.
```

## The risks, and what answers them

- **Sounding like "never drop bad rows".** B10's discriminator is explicit: drop
  what nothing can use, keep what something downstream still needs. Two posts
  *were* withheld here and the reel says why.
- **Implying the step passed.** B07 exists to prevent it; the audit's own words
  are quoted rather than paraphrased.
- **Overclaiming reproduction.** The mutation run and `npm run verify` were not
  reproduced; B09 says so on screen and SOURCES.md records it.
- **Market or Reddit implications.** Every post is invented, tickers fictional.

## Read-only discipline

One thing was executed — the recipe's self-test, which works in a temp directory
outside the repository, with `git status` verified clean afterwards. Everything
else was read with `git show` or computed locally from what `git show` returned.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B03, B04, B10, B11.
- Panel lines kept short so each fitted group stays near 2.9:1; every beat lands
  its citation by ~45%.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B11 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as episodes 12–17.

Every data beat passed on the first render, and GATE A was clean on all seven
beforehand. Motion histogram: fade 4, reveal 4, build 3, resolve 1 — `fade` at
33%, under the cap, with no relabelling needed.
