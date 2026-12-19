# SHOTLIST — A Label Is Not A Fix

11 beats · measured Kokoro `am_onyx` · 257.1s (4:17) · 3840x2160

| Beat | Act | Source | Measured | Frame |
|---|---|---|---|---|
| B00 | INTRO | remotion `ClaudeComposerAsk` | 13.70s | composer; the topic question answered in three lines; author's name spoken |
| B01 | BLUF | manim | 20.03s | six on-call jobs as chips; "diagnose" terracotta and marked as the measured one, "mitigate" marked as what "address" means |
| B02 | FRAMEWORK | manim | 17.17s | three numbered question cards, the second in terracotta |
| B03 | EVIDENCE | manim | 32.19s | 0.766 as a figure card labelled Micro-F1 on CATEGORY, beside the dataset's scope and the human-review chip |
| B04 | EVIDENCE | manim | 29.39s | **HERO** — "a classifier predicts seen categories" against 163 of 653 (24.96%) never seen before |
| B05 | EVIDENCE | manim | 26.79s | two proportional bars, 39% and 35%, over the free-text task definition |
| B06 | EVIDENCE | manim | 34.08s | three hallucination bars (40 / 12 / 4), then the quoted trade and the 66% abstention |
| B07 | FALSIFIABILITY | manim | 37.16s | four unticked limit rows; the first two show wording mismatches inside the papers |
| B08 | VERDICT | manim | 33.59s | three ticked rubric rows over BE EXCITED / BE SCEPTICAL |
| B09 | YOUR TURN | remotion `ClaudeComposerAsk` | 10.90s | the scaffolded prompt with a GOOD/BAD discriminator |
| B10 | OUTRO | remotion `ClaudeTitleOutro` | 2.13s | title restate |

## Bars

Both bar sets draw their **empty scale track first**, so each bar is read
against a visible common reference.

- **B05** is manual-labelling accuracy in percent; the reference is 39.
- **B06** is hallucination rate in percent; the reference is 40.

The two sets are **never** placed on a shared axis: one is "how often it was
right", the other "how often it was factually wrong", and on B06 a *shorter* bar
is the better result. B06's narration says so explicitly.

## Composition

Every Manim group is sized to fit inside the 4.2-unit body band that `fit_src()`
reserves, so it scales up rather than down, and every beat lands its citation
strip by ~45% of runtime so the midpoint QC frame reaches the bottom of the safe
area. Every label is composed INTO the fitted group before fitting.

## Claude UI appears only in B00, B09, B10

Per the ILLUSTRATE LAW. All eight evidence beats are data animations.
