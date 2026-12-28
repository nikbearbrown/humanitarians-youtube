# SHOTLIST — what-makes-an-ai-agent-different-from-a-chatbot

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (13/13 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_SameModel` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`py/llm.py` lines 12–19 + `py/chatbot.py` lines 5–9, lang python) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_ChatbotGuesses` | portrait class |
| B05 | CLI (the change) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B06 | CODE (revised) | `ClaudeCodeBeat` (`py/agent.py` lines 40–55) | `ClaudeCodeBeat916` |
| B07 | OUTPUT | Manim `B07_AgentTrace` | portrait class |
| B08 | THE LOOP | Manim `B08_WhoDoesWhat` | portrait class |
| B09 | THE LIMIT | Manim `B09_TheLimit` | portrait class |
| B10 | SUMMARY | Manim `B10_Summary` | portrait class |
| B11 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B12 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every answer, tool call, tool result and tally from `py/*.out` (llama3.2 via Ollama) at render
time, with asserts that stop the render if a number drifts from the signed script. The true answers are computed
from the question's own numbers. Code beats show `py/llm.py`, `py/chatbot.py` and `py/agent.py` excerpts verbatim.
Quotes (ReAct, Anthropic, `ollama show`) are constants traced in `FACTCHECK.md`. B01's "agent" stamps are the only
non-data visual (generic words, no product names).
