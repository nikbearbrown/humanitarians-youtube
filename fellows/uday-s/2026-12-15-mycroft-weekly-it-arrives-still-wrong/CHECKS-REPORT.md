# CHECKS-REPORT — It Arrives Still Wrong

Written before the first slate compiled, per the PROOF GATE.

**12 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, the week's ask answered |
| B01 | PROBLEM | SHOW | transport against repair (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | CLI | SHOW | composer, the transport ask |
| B04 | CODE | SHOW | the output's recount fields, verbatim |
| B05 | OUTPUT | SHOW | the three transport checks (Manim) |
| B06 | OUTPUT | SHOW | the seven-connection ledger (Manim) |
| B07 | OUTPUT | SHOW | the credential finding and its reason (Manim) |
| B08 | OUTPUT | SHOW | determinism and the frozen clock (Manim) |
| B09 | FALSIFIABILITY | SHOW | a convention and a non-finding (Manim) |
| B10 | NEXT STEPS | SHOW | composer, scaffold + GOOD/BAD |
| B11 | OUTRO | SHOW | title-restate card |

## Title and slug

The working title was **"Transport, Do Not Repair"**. That title and slug belong
to the delivered 2026-09-03 episode. Building into that folder overwrote three
of its regenerable source files before the collision was caught; this episode
was moved to its own slug and retitled, and
`mycroft-weekly-transport-do-not-repair/LOST-SOURCES.md` records exactly what
was lost and what survived. No two episodes on the channel share a title.

## GATE L — library-first

Searched: a transport-versus-repair two-card contrast, a source ledger with
states, a credential finding that is reported without escalation, and
determinism tick rows. Genuine miss on all four — every candidate is
topic-locked to another season and exposes only `sparkLine`. The seven Manim
beats are authored as data animations and the miss is logged. Reused unchanged:
`ClaudeComposerAsk`, `ClaudeCodeBeat`, `ClaudeTitleOutro`.

## Teaching arc

```
PREMISE ✓          B01 — the step's job is to refuse to help, because the
                   checks that need the defects are not built yet.
FRAMEWORK ✓        B02 — DOES IT FIX WHAT IT CARRIES / WHAT DID IT RECORD ABOUT
                   WHAT IT CANNOT DO / SAME BYTES TWICE, shown AS A STRUCTURE.
REUSABLE RUBRIC ✓  All three work on any loader. B10 turns the first on the
                   viewer's own.
WORKED EXAMPLE ✓   B04 shows the refusal written into the output; B05 proves it
                   three ways, independently, out of git.
THE EVIDENCE ✓     B05 is the hero: a listing that declares 8 and holds 7
                   arrives still declaring 8, with recount_performed false.
SECOND DUTY ✓      B06 — the step also writes down every outside connection it
                   is not allowed to make, and records credentials as set or
                   unset, never by value.
JUDGEMENT ✓        B07 is the subtle one: a real finding, cited to the rule it
                   touches, and deliberately NOT escalated to a stop, with the
                   reason recorded in the output rather than in someone's head.
FALSIFIABILITY ✓   B09 carries a counting convention (six assertions from five
                   numbered breaks, second week running) and a NON-finding: a
                   defect I went looking for and found to be deliberate.
SELF-CORRECTION ✓  FACTCHECK records that my first transport comparison was
                   wrong — whole-file instead of the `records` field — and that
                   I nearly reported it as a contradiction.
SCAFFOLDED TASK ✓  B10 — find what your loader silently fixes. GOOD/BAD
                   included, and it allows two honest designs, not one.
NO-SOURCE-NO-VERDICT ✓  Six Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B10 "Your turn." ·
                   B11 title restate.
```

## The risks, and what answers them

- **Reading as criticism of another contributor.** The hardcoded credential is
  in another author's quarantined workflow. B07 reports it, cites the rule, and
  shows why it was not escalated — a placeholder, never called in sample mode.
  The recipe text is untouched and stays `DRAFT`.
- **Sounding like "never normalise data".** B10's discriminator allows two
  honest designs: carry it untouched, or normalise and record what changed. The
  failure named is fixing *quietly*.
- **Overclaiming the reproduction.** The mutation run was not reproduced and
  FACTCHECK says so; `npm run verify` was not run and its result is attributed.
- **Market or Reddit implications.** Every post is invented, tickers fictional.

## Read-only discipline

Two things were executed, both after checking they could not touch the tree: the
recipe's self-test (temp directory; `git status` verified clean afterwards) and
`snickerdoodle check`. Everything else was read with `git show`.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B03, B04, B10, B11.
- Panel lines kept short so each fitted group stays near 2.9:1; every beat lands
  its citation by ~45%.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B11 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as episodes 12–16.

Every data beat passed on the first render, and GATE A and GATE W were clean on
all seven beforehand. Motion histogram: fade 4, build 3, reveal 3, resolve 2 —
`fade` at 33%, under the cap, with no relabelling needed.
