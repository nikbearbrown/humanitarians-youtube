# SHOTLIST — why-ai-cant-count-letters

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (15/15 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_SaysTwo` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/tokens.py` lines 14–29) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_WhatItSees` | portrait class |
| B05 | WHY CHUNKS | Manim `B05_WhyChunks` | portrait class |
| B06 | HOW IT SPELLS | Manim `B06_HowItSpells` | portrait class |
| B07 | CLI (revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B08 | CODE (revised) | `ClaudeCodeBeat` (`py/count38.py` lines 17–30) | `ClaudeCodeBeat916` |
| B09 | OUTPUT | Manim `B09_ThreeWays` | portrait class |
| B10 | THE TWIST | Manim `B10_TheTwist` | portrait class |
| B11 | WHAT HELPED | Manim `B11_SlowDown` | portrait class |
| B12 | SUMMARY | Manim `B12_UseATool` | portrait class |
| B13 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B14 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every demo number and token from `py/*.out` at render time (with asserts). Code
beats show `py/*.py` excerpts verbatim. Paper quotes (Fu et al. 2024) and citations are constants
traced in `FACTCHECK.md`.
