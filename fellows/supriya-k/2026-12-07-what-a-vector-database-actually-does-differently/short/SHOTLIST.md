# SHOTLIST — what-a-vector-database-actually-does-differently

GATE F requires this file before `run.sh` renders. Every beat resolves through an existing Remotion
pattern or a purpose-written Manim scene. There are no `pantry/`, archive, or AI-image slots.

## Beat routing (16/16 planned, 0 open)

| Beat | Act | 16:9 | 9:16 |
|------|-----|------|------|
| B00 | INTRO | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B01 | PROBLEM | Manim `B01_NoSharedWords` | portrait class, `short/scenes.py` |
| B02 | CLI | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B03 | CODE | `ClaudeCodeBeat` (`sql/q1_hamster.sql` + `sql/q2_question.sql` lines 1–8, lang sql) | `ClaudeCodeBeat916` |
| B04 | OUTPUT | Manim `B04_LettersNotMeaning` | portrait class |
| B05 | EMBEDDING | Manim `B05_Embedding` | portrait class |
| B06 | CLI (revision) | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B07 | CODE (revised) | `ClaudeCodeBeat` (`py/vector_search.py` lines 13–19 + 27–32) | `ClaudeCodeBeat916` |
| B08 | OUTPUT | Manim `B08_Ranking` | portrait class |
| B09 | CLOSENESS | Manim `B09_Closeness` | portrait class |
| B10 | THE LIMIT | Manim `B10_TheLimit` | portrait class |
| B11 | SCALE | Manim `B11_Scale` (dot field labelled SCHEMATIC) | portrait class |
| B12 | RAG | Manim `B12_Rag` | portrait class |
| B13 | SUMMARY | Manim `B13_Summary` | portrait class |
| B14 | NEXT STEPS | `ClaudeComposerAsk` | `ClaudeComposerAsk916` |
| B15 | OUTRO | `ClaudeTitleOutroFilled` | `ClaudeTitleOutroFilled916` |

## Data receipt

Manim beats parse every note, score and embedding number from `py/*.out` and `sql/*.out` (and the RAG ELI5 reel's
`py/rag_v1.out` for B12) at render time, with asserts. Code beats show `sql/*.sql` and `py/vector_search.py`
excerpts verbatim. Quotes (model card, SQLite, sqlite-vec, sentence-transformers, pgvector) are constants traced in
`FACTCHECK.md`. B11's dot field is the only non-data visual, and it is labelled on screen.
