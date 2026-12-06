# SHOTLIST — the-99-percent-accuracy-trap

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (15/15 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_NeverSaysFraud` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/baseline.py` lines 9–14) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_FourBoxes` | portrait class |
| B05 | WHY ACCURACY HIDES IT | Manim `B05_WhyItHides` | portrait class |
| B06 | WHAT TO MEASURE | Manim `B06_TwoQuestions` | portrait class |
| B07 | CLI (revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B08 | CODE (revised) | `ClaudeCodeBeat` (`py/model.py` lines 17–30) | `ClaudeCodeBeat916` |
| B09 | OUTPUT | Manim `B09_FourCutoffs` | portrait class |
| B10 | THE TWIST | Manim `B10_TheTwist` | portrait class |
| B11 | THE TRADE-OFF | Manim `B11_TradeOff` | portrait class |
| B12 | SUMMARY | Manim `B12_TwoQuestionsAgain` | portrait class |
| B13 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B14 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every count and percentage from `py/*.out` at render time (with asserts). Code beats show
`py/*.py` excerpts verbatim. Quotes (Google ML Crash Course, ULB Fraud Detection Handbook) are constants traced in
`FACTCHECK.md`.
