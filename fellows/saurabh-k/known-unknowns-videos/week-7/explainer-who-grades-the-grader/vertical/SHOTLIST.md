# SHOTLIST — hai-who-grades-the-grader

Typed work order. **No open slots** — every beat renders from a registered Remotion
composition; nothing is slated and nothing waits on supplied media. `pantry/` is empty by
design.

| Beat | Act | Composition | Lane | Source of content | Status |
|---|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | remotion | — | pending |
| B01 | BLUF | `BrutalistHesitantWriter` | remotion | — | pending |
| B02 | WHAT | `ClaudeTldrWhat` | remotion | — | pending |
| B03 | WHY | `ClaudeTldrWhy` | remotion | — | pending |
| B04 | TERMS | `ClaudeDefinitions` | remotion | — | pending |
| B05 | EVIDENCE | `ClaudeCodeBeat` | remotion | — | pending |
| B06 | ANATOMY | `ClaudeVerdictArtifact` | remotion | — | pending |
| B07 | RESULT | `ClaudeCodeBeat` | remotion | — | pending |
| B08 | JUDGE | `ClaudeTldrWhy` | remotion | — | pending |
| B09 | YOUR-TURN | `ClaudeComposerAsk` | remotion | — | pending |
| B10 | OUTRO | `ClaudeTitleOutro` | remotion | — | pending |

## Constraints carried over from the week 1–5 builds

- `eyebrow` on the Tldr scenes is a **≤5 character display mark**, not a phrase. B02 `MATCH`,
  B03 `WHY`, B08 `FIX`.
- `ClaudeCodeBeat`'s `title` is echoed as the language badge, so it must read as a
  **filename** — `verdicts.txt` and `collisions.txt` here.
- `ClaudeTldrWhat` needs `durationSeconds` set or it reveals only the first of its lines
  before the beat ends. The prop is not listed by `art scenes --check`; it was found by
  pulling the last frame and looking.
- `BrutalistHesitantWriter` at 4 lines / 180px clears both the title-safe edge and the 55%
  fill floor. Five lines bleeds; 160px underfills at 53%.
- Measured in the week 5 build: display type spills 1–4px past the left title-safe edge at
  `SAFE.x` 96, and body type at fontSize 48 measures 40px against GATE T's 41px floor.
  Both are fixed in the toolkit's shared components rather than per reel.
