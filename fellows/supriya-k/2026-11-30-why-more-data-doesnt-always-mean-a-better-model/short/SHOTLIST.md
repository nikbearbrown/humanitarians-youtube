# SHOTLIST — why-more-data-doesnt-always-mean-a-better-model

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (15/15 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_PerfectThenWrong` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/models.py` lines 14–30) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_ThePicture` | portrait class |
| B05 | WHY (NOISE) | Manim `B05_Noise` | portrait class |
| B06 | THE HONEST TEST | Manim `B06_HonestTest` | portrait class |
| B07 | CLI (revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B08 | CODE (revised) | `ClaudeCodeBeat` (`py/more_data.py` lines 11–24) | `ClaudeCodeBeat916` |
| B09 | OUTPUT | Manim `B09_MoreData` | portrait class |
| B10 | THE CATCH | Manim `B10_TheCatch` | portrait class |
| B11 | WHY, AND THE FIX | Manim `B11_TheFix` | portrait class |
| B12 | SUMMARY | Manim `B12_JudgeOnNew` | portrait class |
| B13 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B14 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every number, every patient point and both fitted curves from `py/*.out` at render time (with
asserts). Code beats show `py/*.py` excerpts verbatim. Quotes (ISLR, scikit-learn User Guide) are constants traced in
`FACTCHECK.md`.
