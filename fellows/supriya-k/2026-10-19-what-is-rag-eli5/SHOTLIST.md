# SHOTLIST — what-is-rag-eli5

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (12/12 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_FromMemory` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/rag_v1.py` lines 3–16) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_WrongPage` | portrait class |
| B05 | CLI (revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B06 | CODE (revised) | `ClaudeCodeBeat` (`py/rag_v2.py` lines 3–12) | `ClaudeCodeBeat916` |
| B07 | OUTPUT (revised) | Manim `B07_RightPage` | portrait class |
| B08 | PROOF | Manim `B08_SwapPage` | portrait class |
| B09 | SUMMARY | Manim `B09_FindAddAnswer` | portrait class |
| B10 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B11 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every score and answer from `py/*.out` at render time. Code beats show `py/*.py`
excerpts verbatim. Pages carry a "TOY EXAMPLE" tag.
