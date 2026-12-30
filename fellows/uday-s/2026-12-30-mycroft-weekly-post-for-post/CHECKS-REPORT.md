# CHECKS-REPORT — Post For Post

Written before the first slate compiled, per the PROOF GATE.

**12 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, the week's ask answered |
| B01 | WHAT WAS BUILT | SHOW | the two ported nodes and what they emit (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | CLI | SHOW | composer, the port ask |
| B04 | CODE | SHOW | `original_fields`, verbatim |
| B05 | OUTPUT | SHOW | the parity counts (Manim) |
| B06 | OUTPUT | SHOW | the reference harness and its hashes (Manim) |
| B07 | OUTPUT | SHOW | flag-don't-fix and the eight issues (Manim) |
| B08 | OUTPUT | SHOW | the mutation test (Manim) |
| B09 | FALSIFIABILITY | SHOW | verified vs attributed, and my own error (Manim) |
| B10 | NEXT STEPS | SHOW | composer, scaffold + GOOD/BAD |
| B11 | OUTRO | SHOW | title-restate card |

## Title policy — changed this week

The user asked that the weekly reel stop being titled after defects: it is a
report on **what was built**. Episodes 13–18 were named for flaws ("It Never
Ran", "The Fourth Gate", "One Defect Behind Another"). This one is named for the
result — a port that matches the original post for post.

Concretely, that changed three things:

1. **B01 is "what was built"**, not a problem statement. It describes the two
   nodes and the record they produce.
2. **The hero is the achievement** (B05, parity verified) rather than a defect.
3. **The verification ledger is one beat, B09, near the end.** The rigour is
   unchanged — the parity and all seven hashes were still reproduced
   independently — but it supports the story instead of being it.

The defects that do appear (B07) are framed as the engineering decision that
handles them: reproduce the original's behaviour, and report it.

## Slug check

`mycroft-weekly-post-for-post` was confirmed absent from `D:\Projects\youtube`,
and checked against all 17 existing episode slugs, before anything was written.

## GATE L — library-first

Searched: a pipeline flow ending in a record, two parity figure cards, hash
verification tick rows, and a mutation test with an improvement. Genuine miss on
all four — every candidate is topic-locked to another season and exposes only
`sparkLine`. The seven Manim beats are authored as data animations and the miss
is logged. Reused unchanged: `ClaudeComposerAsk`, `ClaudeCodeBeat`,
`ClaudeTitleOutro`.

## Teaching arc

```
WHAT WAS BUILT ✓   B01 — the two cleaning nodes ported, and the record they
                   emit. The week's work, stated first.
FRAMEWORK ✓        B02 — SAME OUTPUT? / PROVE IT AGAIN TOMORROW / WHAT IF THE
                   ORIGINAL IS WRONG, shown AS A STRUCTURE.
REUSABLE RUBRIC ✓  All three work on any rewrite of working code. B10 turns the
                   second on the viewer's own.
THE RESULT ✓       B05 — 24 of 24 and 10 of 10, same order, all nine fields,
                   compared by me out of git rather than quoted.
REPEATABILITY ✓    B06 — the harness, seven hashes I recomputed, and the chain
                   back to step 1 so the baseline cannot drift unnoticed.
JUDGEMENT ✓        B07 — a faithful port inherits bugs, so reproduce the
                   behaviour and report it. The design decision, not a
                   complaint.
GUARDRAIL ✓        B08 — the planted "improvement" that would have broken
                   parity is the most interesting of the eight, because it is
                   what a careful engineer would actually do.
FALSIFIABILITY ✓   B09 splits verified from attributed and names my own
                   schema-guessing error for the third week running.
SCAFFOLDED TASK ✓  B10 — record the old behaviour, hash the inputs. GOOD/BAD
                   included.
NO-SOURCE-NO-VERDICT ✓  Six Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B10 "Your turn." ·
                   B11 title restate.
```

## The risks, and what answers them

- **Sliding back into a defect reel.** B07 and B08 both involve defects, and
  both are framed as the engineering that handles them. The hero beat is the
  parity result.
- **Overclaiming the reproduction.** The mutation run and `npm run verify` were
  not reproduced; B08 and B09 say so on screen.
- **Taking the parity claim on trust.** It was reproduced independently out of
  git, and B05's chip says so.
- **Market or Reddit implications.** Every post is invented, tickers fictional.

## Read-only discipline

One thing was executed — the recipe's self-test, which works in a temp directory
outside the repository, with `git status` verified clean afterwards. Everything
else was read with `git show` or computed locally from what it returned.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B03, B04, B10, B11.
- Panel lines kept short so each fitted group stays near 2.9:1; every beat lands
  its citation by ~45%.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B11 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as episodes 12–18.

Every data beat passed on the first render, and GATE A was clean on all seven
beforehand. Motion histogram: fade 4, build 4, reveal 3, resolve 1 — nothing
over the pantry cap, no relabelling needed.
