# SHOTLIST — from-rules-to-rag

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (14/14 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_SixAnswers` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/eliza_rule.py` lines 1–17) | `ClaudeCodeBeat916` |
| B04 | OUTPUT (era 1) | Manim `B04_RuleBreaks` | portrait class |
| B05 | CLI (revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B06 | CODE (revised) | `ClaudeCodeBeat` (`py/bigram.py` lines 1–17) | `ClaudeCodeBeat916` |
| B07 | OUTPUT (era 2) | Manim `B07_CountsBreak` | portrait class |
| B08 | ERA 3 | Manim `B08_WordVectors` | portrait class |
| B09 | ERA 4 | Manim `B09_Attention` | portrait class |
| B10 | ERA 5 | Manim `B10_Scale` | portrait class |
| B11 | SUMMARY (era 6) | Manim `B11_TheChain` | portrait class |
| B12 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B13 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every demo number from `py/*.out` at render time. Code beats show `py/*.py` excerpts
verbatim. Paper numbers and quotes (Kaplan, GPT-3, Brown 1990) are constants traced in `FACTCHECK.md`;
the B11 callback reads `why-rag-came-into-picture`'s real outputs.
