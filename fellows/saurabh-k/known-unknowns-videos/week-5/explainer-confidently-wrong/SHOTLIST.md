# SHOTLIST — hai-confidently-wrong

Typed work order. **No open slots** — every beat renders from a registered Remotion
composition; nothing is slated and nothing waits on supplied media. `pantry/` is empty by
design.

| Beat | Act | Composition | Lane | Source of content | Status |
|---|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | remotion | Fellow intro + AI-narration disclosure + the question the film answers | pending |
| B01 | BLUF | `BrutalistHesitantWriter` | remotion | Five typed lines; the answer before the evidence | pending |
| B02 | WHAT | `ClaudeTldrWhat` | remotion | What calibration demands of a number, three lines | pending |
| B03 | WHY | `ClaudeTldrWhy` | remotion | Routing, gating, warnings — what the score is load-bearing for | pending |
| B04 | TERMS | `ClaudeDefinitions` | remotion | Confidence / ground truth / calibration / AUC | pending |
| B05 | EVIDENCE | `ClaudeCodeBeat` | remotion | **Real** response schema, used on all 131 calls | pending |
| B06 | ANATOMY | `ClaudeVerdictArtifact` | remotion | **Real** four confidence means with their n | pending |
| B07 | RESULT | `ClaudeCodeBeat` | remotion | **Real** AUC against the known truth | pending |
| B08 | JUDGE | `ClaudeTldrWhy` | remotion | Scope limits, spoken not buried | pending |
| B09 | YOUR-TURN | `ClaudeComposerAsk` | remotion | The five-minute audit the viewer can run | pending |
| B10 | OUTRO | `ClaudeTitleOutro` | remotion | Title restate + channel card | pending |

## Constraints carried over from the week 1–3 builds

- `eyebrow` on the Tldr scenes is a **≤5 character display mark**, not a phrase — the
  greeting block begins 470px in and anything longer collides with it. B02 `CALIB`,
  B03 `WHY`, B08 `CARE`.
- `ClaudeCodeBeat`'s `title` is echoed as the language badge, so it must read as a
  **filename** — `prompt.txt` and `sorted.txt` here.
- `cues` on `ClaudeTldrWhy` is `z.array(z.number())` — seconds, not labels. Unused here.
- `folderLabel` defaults to `@NikBearBrown` and is set to `@HumanitariansAI` on every scene
  that accepts it.
- Isolated numerals and thin glyphs measure under GATE T's 41px ink floor at body sizes.
  The figures in this reel live in mono code blocks and in `artifactLines`, which is where
  the week 3 reel put its numbers and cleared the gate. **Read GATE T's output on the first
  `art final`; do not assume these clear.**
