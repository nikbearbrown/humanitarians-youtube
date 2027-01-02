# SHOTLIST — why-two-ai-chats-never-give-the-same-answer-twice

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (16/16 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_Problem` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/runs.py` lines 5–17, lang python) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_TenSentences` | portrait class |
| B05 | CLI (the check) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B06 | CODE | `ClaudeCodeBeat` (`py/peek.py` lines 6–16) | `ClaudeCodeBeat916` |
| B07 | OUTPUT | Manim `B07_TheFork` | portrait class |
| B08 | TEMPERATURE | Manim `B08_Temperature` | portrait class |
| B09 | CLI (the revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B10 | CODE (revised) | `ClaudeCodeBeat` (`py/runs.py` line 5 + `py/runs_t0.py` lines 5–14) | `ClaudeCodeBeat916` |
| B11 | OUTPUT | Manim `B11_SameEveryTime` | portrait class |
| B12 | WHICH QUESTIONS WOBBLE | Manim `B12_WhichWobble` | portrait class |
| B13 | SUMMARY | Manim `B13_Summary` | portrait class |
| B14 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B15 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every sentence, odds value and tally from `py/*.out` (llama3.2 via Ollama) at render time, with
asserts that stop the render if a number drifts from the signed script. B08's bars are `py/reshape.out`, computed from
the model's real odds and labelled as computed. Code beats show `py/runs.py`, `py/peek.py` and `py/runs_t0.py`
excerpts verbatim. The source line (Thinking Machines Lab) is a constant traced in `FACTCHECK.md`. B01's die and
stamps are the only non-data visuals.
