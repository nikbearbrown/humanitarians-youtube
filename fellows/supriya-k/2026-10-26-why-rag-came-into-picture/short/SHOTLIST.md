# SHOTLIST — why-rag-came-into-picture

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (12/12 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_StoppedReading` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/memory_only.py` lines 1–3) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_OutOfDate` | portrait class |
| B05 | CLI (revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B06 | CODE (revised) | `ClaudeCodeBeat` (`py/rag.py` lines 14–30) | `ClaudeCodeBeat916` |
| B07 | OUTPUT (revised) | Manim `B07_WithPage` | portrait class |
| B08 | PROOF | Manim `B08_SwapPage` | portrait class |
| B09 | SUMMARY | Manim `B09_ThreeProblems` | portrait class |
| B10 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B11 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every model answer from `py/*.out` at render time. Code beats show `py/*.py`
excerpts verbatim. Dates come from the Llama 3.2 model card and the inauguration sources; the B08
bars and the B09 quotes come from Lewis et al. 2020 (see `FACTCHECK.md`).
