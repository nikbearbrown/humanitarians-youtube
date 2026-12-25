# CHECKS-REPORT — Faster At What, Exactly?

Written before the first slate compiled, per the PROOF GATE.

**12 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, topic question answered |
| B01 | BLUF | SHOW | the brief's two claims, separated (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | EVIDENCE | SHOW | 55.8% with its interval and its task, cited (Manim) |
| B04 | EVIDENCE | SHOW | ~21% with a coefficient interval crossing zero, cited (Manim) |
| B05 | EVIDENCE | SHOW | the population against +19% time, cited (Manim) |
| B06 | EVIDENCE | SHOW | forecast, belief and clock side by side, cited (Manim) |
| B07 | EVIDENCE | SHOW | the three trials as one gradient (Manim) |
| B08 | FALSIFIABILITY | SHOW | four limits, two of them mine (Manim) |
| B09 | VERDICT | SHOW | rubric scored, then both sides (Manim) |
| B10 | YOUR TURN | SHOW | composer, scaffold + GOOD/BAD |
| B11 | OUTRO | SHOW | title-restate card |

## GATE L — library-first

Searched: a two-claims card pair, a figure-with-confidence-interval card, an
interval crossing zero, and gradient bars with a sign change below the baseline.

Three genuine misses — the candidates are topic-locked to other seasons and
expose only `sparkLine`; "interval crossing zero" returned almost nothing.

**`BarChart` surfaced again for the gradient and is declined for two reasons.**
It was read in full two reels ago: it draws from the VOX token set and accents
with teal, which does not match this reel's palette. Independently of that, it
draws bars rising from a baseline at 80% frame height with no negative support,
and B07's whole point is a bar that crosses to the other side of zero. A
component that cannot express the finding is not a candidate for it.

Reused unchanged: `ClaudeComposerAsk`, `ClaudeTitleOutro`.

## How the commissioned topic was handled

The brief asserts a chain: AI coding efficiency → faster game development →
browser gaming. Accepting that chain would make the reel an advertisement.

**B01 splits it.** The first link is measurable and three randomised trials have
measured it, so the body of the reel is those measurements. The second is a
platform-capability question — what browsers can run — for which **no source was
gathered**, so the reel states plainly that it is not answering it. B09 closes by
naming which kind of question it is rather than guessing.

## Teaching arc

```
PREMISE SPLIT ✓    B01 — the brief is two claims; one is measured here and the
                   other is declined, out loud.
FRAMEWORK ✓        B02 — WHO ON WHAT CODE / MEASURED OR REMEMBERED / HOW MUCH
                   OF SHIPPING IS TYPING, shown AS A STRUCTURE first.
REUSABLE RUBRIC ✓  All three work on any productivity claim. B10 turns the
                   second on the viewer themselves.
STEELMAN FIRST ✓   B03 gives the largest positive result in full, with its
                   interval, before any scepticism — and names its task as the
                   most AI-favourable setting that exists.
ESCALATION ✓       B03 → B04 → B05 walk from greenfield to mature code, and the
                   effect shrinks, loses significance, then changes sign.
THE FINDING ✓      B05 is the hero: 16 maintainers on repos they have owned for
                   59% of those repos' lifetimes took 19% MORE time.
FRICTION ✓         B06 is the uncomfortable one — the same developers believed
                   they had been 20% faster, and every expert group polled
                   predicted a large speed-up.
SYNTHESIS ✓        B07 argues the three are one gradient, not a contradiction,
                   and names the moderator: how much code already existed.
FALSIFIABILITY ✓   B08 carries four limits, and two of them are mine rather
                   than the papers': a CI I could not read and therefore did not
                   show, and the inference from software to games.
HONEST GAP ✓       B02 asks what fraction of shipping is typing; no source
                   answers it, so the reel asks and does not quantify.
BOTH SIDES ✓       B09's excitement line is specific to prototyping, where the
                   interval stays well above zero.
SCAFFOLDED TASK ✓  B10 — write the guess down first, then check the clock.
NO-SOURCE-NO-VERDICT ✓  Seven Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B10 "Your turn." ·
                   B11 title restate.
```

## The risks, and what answers them

- **Answering the browser half by implication.** The biggest error available
  here. B01 declines it explicitly and FACTCHECK records that no WebGPU or
  WebAssembly source was gathered.
- **Presenting the trials as contradicting.** B07 exists to prevent it; the
  ordering is the argument.
- **Over-reading the slowdown.** METR's own introduction says the results do not
  imply current AI systems are unhelpful in realistic settings. The reel's claim
  is narrower and B09 states it as such.
- **Hiding the attrition behind 55.8%.** B08 shows 35 of 95 completed.
- **Passing off my inference as a finding.** B08's fourth row says on screen
  that no trial here is a game and that the step to games is mine.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B10, B11.
- B07 is the only beat with a shared axis, deliberately; B03–B05 present each
  trial on its own terms first.
- Every group fills the 4.2-unit body band; every beat lands its citation by
  ~45% of runtime.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B11 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as every reel in this series.

**Every data beat passed on the first render**, and GATE A was clean on all nine
before rendering. Motion histogram: build 4, fade 3, resolve 3, reveal 2 — no
language over the pantry cap, and no relabelling needed.

At 310.9s (5:11) this is the longest reel in the series, driven by B08's four
limits and B09's verdict; both earn their length because two of the four limits
are the reel's own reasoning rather than the papers'.
