# SHOTLIST — Two Baselines

12 beats · measured Kokoro `am_onyx` · 294.1s (4:54) · 3840x2160

| Beat | Act | Source | Measured | Frame |
|---|---|---|---|---|
| B00 | INTRO | remotion `ClaudeComposerAsk` | 14.42s | composer; the topic question answered in three lines; author's name spoken |
| B01 | BLUF | manim | 29.54s | the fixed ladder beside a content-chosen ladder, with the "not the AI part" line |
| B02 | FRAMEWORK | manim | 17.58s | three numbered question cards, the second in terracotta |
| B03 | EVIDENCE | manim | 31.16s | 564 / 300 / 169,200 as figure cards over the quoted "vast parameter space" |
| B04 | EVIDENCE | manim | 28.43s | **HERO** — the three quoted statements of purpose, then optimising-the-video crossed against optimising-the-search |
| B05 | EVIDENCE | manim | 27.17s | the gain card: +5.99% / +5.58% over the static ladder, with the accuracy pair |
| B06 | EVIDENCE | manim | 31.89s | the same model against exhaustive encoding: −1.77% / −2.54%, beside the gain card |
| B07 | EVIDENCE | manim | 27.62s | the live-oriented features' four figures across software and hardware |
| B08 | FALSIFIABILITY | manim | 35.98s | four unticked limit rows; the first, in terracotta, is the Netflix 403 |
| B09 | VERDICT | manim | 34.92s | three ticked rubric rows over BE EXCITED / BE SCEPTICAL |
| B10 | YOUR TURN | remotion `ClaudeComposerAsk` | 14.14s | the scaffolded prompt with a GOOD/BAD discriminator |
| B11 | OUTRO | remotion `ClaudeTitleOutro` | 1.28s | title restate |

## No bar charts, and why

There is **no bar set in this reel**, which is deliberate given the subject. The
two headline figures are a *gain* and a *loss* measured against two different
baselines; drawing them as bars on any shared axis would imply they are
commensurable magnitudes, which is precisely the error the episode is about.

B05 and B06 are therefore cards, shown in sequence and then side by side, with
the baseline named on each. Every paired figure keeps the paper's YPSNR / VMAF
convention and the narration names the metric aloud.

## Composition

Every Manim group is sized to fit inside the 4.2-unit body band that `fit_src()`
reserves, so it scales up rather than down, and every beat lands its citation
strip by ~45% of runtime so the midpoint QC frame reaches the bottom of the safe
area. Every label is composed INTO the fitted group before fitting.

## Claude UI appears only in B00, B10, B11

Per the ILLUSTRATE LAW. All nine evidence beats are data animations.
