# SHOTLIST — Compared To What?

11 beats · measured Kokoro `am_onyx` · 276.6s (4:36) · 3840x2160

| Beat | Act | Source | Measured | Frame |
|---|---|---|---|---|
| B00 | INTRO | remotion `ClaudeComposerAsk` | 12.52s | composer; the topic question answered in three lines; author's name spoken |
| B01 | BLUF | manim | 28.32s | four problem chips — danger, ignition, detection, spread — the fourth terracotta and marked as the one the benchmarks score |
| B02 | FRAMEWORK | manim | 20.25s | three numbered question cards, the second in terracotta |
| B03 | EVIDENCE | manim | 31.25s | four proportional bars: NN 28.4, RF 22.5, LR 19.8, persistence 11.5, with the dataset's scale on a chip |
| B04 | EVIDENCE | manim | 33.10s | the win quantified beside the winning score, with the precision near-tie underneath |
| B05 | EVIDENCE | manim | 28.18s | three proportional bars for the W.I.S.E. scenarios, 0.259 / 0.498 / 0.539 |
| B06 | EVIDENCE | manim | 36.73s | **HERO** — the two assumption quotes, then the 204-candidate selection flow and the "potential upper-bound" phrase |
| B07 | FALSIFIABILITY | manim | 37.01s | three unticked limit rows, the first terracotta: a source I could not finish reading |
| B08 | VERDICT | manim | 37.63s | three ticked rubric rows over BE EXCITED / BE SCEPTICAL |
| B09 | YOUR TURN | remotion `ClaudeComposerAsk` | 10.24s | the scaffolded prompt with a GOOD/BAD discriminator |
| B10 | OUTRO | remotion `ClaudeTitleOutro` | 1.32s | title restate |

## Bars

Both bar sets draw their **empty scale track first**, so every bar is read
against a visible common reference instead of against whichever bar is longest.

- **B03** is AUC-PR in percent; the 100% reference is 28.4, the largest value.
- **B05** is F1; the reference is 0.539.

Lengths are proportional to the stated values and encode nothing else, and every
bar carries its own number beside it. The two sets are **never** placed on a
shared axis, because AUC-PR and F1 are different metrics on different tasks and
a shared axis would invite a comparison neither paper supports.

## Composition

Every Manim group is sized to fit inside the 4.2-unit body band that `fit_src()`
reserves, so it scales up rather than down, and every beat lands its citation
strip by ~45% of runtime so the midpoint QC frame reaches the bottom of the safe
area. Every label is composed INTO the fitted group before fitting.

## Claude UI appears only in B00, B09, B10

Per the ILLUSTRATE LAW. All eight evidence beats are data animations.
