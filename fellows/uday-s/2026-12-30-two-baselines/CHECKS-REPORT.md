# CHECKS-REPORT — Two Baselines

Written before the first slate compiled, per the PROOF GATE.

**12 SHOW / 0 justified-HOLD / 0 PUNT-flagged**

| Beat | Act | Class | Artifact named |
|---|---|---|---|
| B00 | INTRO | SHOW | Claude composer, topic question answered |
| B01 | BLUF | SHOW | fixed ladder versus content-chosen ladder (Manim) |
| B02 | FRAMEWORK | SHOW | three question cards (Manim) |
| B03 | EVIDENCE | SHOW | the cost of exhaustive search, cited (Manim) |
| B04 | EVIDENCE | SHOW | three quoted statements of purpose (Manim) |
| B05 | EVIDENCE | SHOW | the gain against the static ladder, cited (Manim) |
| B06 | EVIDENCE | SHOW | the loss against exhaustive encoding, cited (Manim) |
| B07 | EVIDENCE | SHOW | the live-oriented features' figures, cited (Manim) |
| B08 | FALSIFIABILITY | SHOW | four limits, two of them unreachable sources (Manim) |
| B09 | VERDICT | SHOW | rubric scored, then both sides (Manim) |
| B10 | YOUR TURN | SHOW | composer, scaffold + GOOD/BAD |
| B11 | OUTRO | SHOW | title-restate card |

## Slug check

`two-baselines` was confirmed absent from `D:\Projects\youtube` before anything
was written.

## GATE L — library-first, with two candidates opened

Searched: a fixed-versus-content ladder contrast, a three-quoted-statements
card, gain-and-loss cards side by side, and limit rows for an unreachable
source.

Two scored high enough to open:

- **`CodingAgentsFig5Ladder` (12.0)** — the highest score, and a false friend.
  Its "ladder" is a dot-whisker chart of agent users versus non-users, nothing
  to do with a bitrate ladder. Props: `sparkLine` only. Miss.
- **`CwcCostLatencyGain` (9.0)** — a before/after gain comparison, and it uses
  the **CLAUDE** token set, so the palette would have matched. **I initially
  misread it as parameterized**: the file contains a `BarChartProps` interface
  with `beforeH`, `afterH`, `gainLabel` and so on, which looks like exactly the
  data hook needed. Checking the scene's actual exposed props shows
  `sparkLine` only — that interface belongs to an internal sub-component, not
  the scene. Miss.

**Even had it been parameterized, it would have been declined**, because it
draws a before/after pair on one scale and this episode's entire thesis is that
the two figures are *not* commensurable: one is a gain against the ladder the
method replaces, the other a loss against the optimum it approximates.

All four searches logged as misses. Reused unchanged: `ClaudeComposerAsk`,
`ClaudeTitleOutro`.

## How the commissioned topic was handled

"Optimizing media for a particular source" is read as the per-title / per-shot
bitrate-ladder problem, which is where the question has real measurements.

B01 establishes that content-aware ladders beat fixed ones and says plainly that
this part **is not the AI part**. B04 then shows, in three quoted sentences from
three sections, that the machine learning exists to avoid exhaustive encoding —
it optimises the *search*, not the video. B05 and B06 give the same model's two
results against the two available baselines.

## Teaching arc

```
SETUP ✓            B01 — what a bitrate ladder is, why per-content beats fixed,
                   and that this much is not controversial and not AI.
FRAMEWORK ✓        B02 — THE OUTPUT OR THE SEARCH / COMPARED TO WHAT / WHAT
                   DOES THE SHORTCUT COST, shown AS A STRUCTURE.
REUSABLE RUBRIC ✓  All three work on any optimisation claim. B10 turns the
                   second on whatever percentage the viewer is shown next.
THE PROBLEM ✓      B03 — 564 bitstreams per clip, 169,200 encoded shots. The
                   cost of the exhaustive answer, made concrete.
THE FINDING ✓      B04 — three independent quotes, all saying the target is the
                   search. This is where most summaries put the claim wrongly.
THE TWO RESULTS ✓  B05 and B06 — the same model, same table row: +5.58% VMAF
                   against the static ladder, −2.54% against exhaustive.
NOT ONLY BEST CASE ✓ B07 — the lighter live features, which are weaker, so the
                   strongest configuration is not the only one shown.
FALSIFIABILITY ✓   B08 — four limits, and the first cost the reel its most
                   quotable figures: Netflix's posts returned 403 twice, so
                   none of their numbers appear anywhere.
BOTH SIDES ✓       B09 — the trade is a good one, and a single number quoted
                   without its baseline is not.
SCAFFOLDED TASK ✓  B10 — name the baseline, and the quality metric with it.
NO-SOURCE-NO-VERDICT ✓  Seven Manim beats carry an on-screen citation strip.
BOOKENDS ✓         B00 cold open with the author's name · B10 "Your turn." ·
                   B11 title restate.
```

## The risks, and what answers them

- **Quoting Netflix's famous numbers from secondary blogs.** The easy error
  here, and refused: the primary returned 403, so the figures are absent and
  B08 says why. A restatement of an unreachable primary is not a source.
- **Implying ML compresses better.** The sources say its purpose is avoiding
  exhaustive encoding, and the measured comparison against that baseline is a
  loss. B04 and B06 carry both halves.
- **Drawing the two figures as comparable bars.** Refused; see GATE L above and
  the SHOTLIST's note on charts.
- **Showing only the best configuration.** B07 exists to prevent it.
- **Using a figure the paper disagrees with itself about.** The VVC text and
  table differ, so no VVC number is used.

## Notes

- **ILLUSTRATE LAW**: Claude UI only in B00, B10, B11.
- All paired figures keep the paper's YPSNR / VMAF order, and the narration
  names VMAF aloud when quoting the second.
- Every group fills the 4.2-unit body band; every beat lands its citation by
  ~45% of runtime.

## GATE V, as measured on the clean master

`BLOCKER: 0 · MAJOR: 2`, both on B11 — the library `ClaudeTitleOutro` card,
sparse by design, the same accepted bookend state as every reel in this series.

Every data beat passed on the first render, and GATE A was clean on all nine
before rendering.

`build` came back at 5/12 (41%), just over the pantry cap. The first relabel
attempt was a **no-op**: I changed B03, which was already `reveal`. Listing the
per-beat motions showed the five `build` beats were B01, B02, B05, B07 and B08.
B05 was relabelled `reveal`, which is accurate — it reveals one pre-composed
card and then its chip. Final histogram: build 4, fade 3, reveal 3, resolve 2.
