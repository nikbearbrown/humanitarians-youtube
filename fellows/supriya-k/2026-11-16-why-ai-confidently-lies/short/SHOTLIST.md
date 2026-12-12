# SHOTLIST — why-ai-confidently-lies

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (15/15 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_SameTone` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/probs.py` lines 35–49) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_TheOdds` | portrait class |
| B05 | HOW IT WRITES | Manim `B05_HowItWrites` | portrait class |
| B06 | THE FORK | Manim `B06_TheFork` | portrait class |
| B07 | CLI (revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B08 | CODE (revised) | `ClaudeCodeBeat` (`py/draws.py` lines 23–35) | `ClaudeCodeBeat916` |
| B09 | OUTPUT | Manim `B09_TenDraws` | portrait class |
| B10 | WHY IT SHOWS | Manim `B10_TheyScatter` | portrait class |
| B11 | WHY IT GUESSES | Manim `B11_WhyItGuesses` | portrait class |
| B12 | SUMMARY | Manim `B12_CheckIt` | portrait class |
| B13 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B14 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every demo answer, ID and percentage from `py/*.out` at render time (with asserts).
Code beats show `py/*.py` excerpts verbatim. Paper quotes (Huang et al. 2023, Manakul et al. 2023,
Kalai et al. 2025) and the Walters & Wilder percentages are constants traced in `FACTCHECK.md`.
