# SHOTLIST — Faster At What, Exactly?

12 beats · measured Kokoro `am_onyx` · 310.9s (5:10) · 3840x2160

| Beat | Act | Source | Measured | Frame |
|---|---|---|---|---|
| B00 | INTRO | remotion `ClaudeComposerAsk` | 15.06s | composer; the topic question answered in three lines; author's name spoken |
| B01 | BLUF | manim | 21.46s | the brief's two claims separated — coding speed in terracotta, browser gaming in soft ink and declined |
| B02 | FRAMEWORK | manim | 18.97s | three numbered question cards, the first in terracotta |
| B03 | EVIDENCE | manim | 31.59s | 55.8% with its 21–89% interval, beside the task and the recruitment |
| B04 | EVIDENCE | manim | 35.17s | ~21% beside the coefficient interval that crosses zero, with the authors' non-significance phrase |
| B05 | EVIDENCE | manim | 33.79s | **HERO** — the population panel against a terracotta +19% TIME card |
| B06 | EVIDENCE | manim | 28.94s | forecast 24% → believed 20% → the clock's +19%, with the expert predictions beneath |
| B07 | EVIDENCE | manim | 33.06s | the three trials as an ordered gradient, the third arrow reversed, the ordering variable named |
| B08 | FALSIFIABILITY | manim | 40.87s | four unticked limit rows, first and last in terracotta |
| B09 | VERDICT | manim | 37.58s | three ticked rubric rows over BE EXCITED / BE SCEPTICAL |
| B10 | YOUR TURN | remotion `ClaudeComposerAsk` | 12.10s | the scaffolded prompt with a GOOD/BAD discriminator |
| B11 | OUTRO | remotion `ClaudeTitleOutro` | 2.30s | title restate |

## No shared numeric axis — a correction made during the build

The shot list originally called for B07 to draw the three trials as bars on one
axis, with the slowdown below the baseline. **That was dropped while building
it.** Two of the figures are time *reductions* and one is a time *increase*;
they are not the same quantity, and putting them on a single scale would invite
a numeric comparison none of the three papers supports.

B07 is an ordered card gradient instead: each study keeps its own wording, the
third direction arrow is reversed, and the ordering variable — how much code the
work already carries — is named beneath rather than drawn as a measured axis.

B03, B04 and B05 each present their trial on its own terms first, because the
three measure different populations.

## Composition

Every Manim group is sized to fit inside the 4.2-unit body band that `fit_src()`
reserves, so it scales up rather than down, and every beat lands its citation
strip by ~45% of runtime so the midpoint QC frame reaches the bottom of the safe
area. Every label is composed INTO the fitted group before fitting.

## Claude UI appears only in B00, B10, B11

Per the ILLUSTRATE LAW. All nine evidence beats are data animations.
