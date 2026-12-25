# SHOTLIST — hai-ku-week-three

Typed work order. **No open slots** — every beat renders from a registered Remotion
composition. No Manim, no supplied media; `pantry/` is empty by design.

| Beat | Act | Composition | Lane | Source of content | Status |
|---|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | remotion | — | pending |
| B01 | BLUF | `BrutalistHesitantWriter` | remotion | — | pending |
| B02 | WHAT | `ClaudeTldrWhat` | remotion | — | pending |
| B03 | TERMS | `ClaudeDefinitions` | remotion | — | pending |
| B04 | EVIDENCE | `ClaudeCodeBeat` | remotion | — | pending |
| B05 | FINDING | `ClaudeVerdictArtifact` | remotion | — | pending |
| B06 | JUDGE | `ClaudeTldrWhy` | remotion | — | pending |
| B07 | YOUR-TURN | `ClaudeComposerAsk` | remotion | — | pending |
| B08 | OUTRO | `ClaudeTitleOutro` | remotion | — | pending |

## Constraints measured in the week 5–8 explainer builds

- `eyebrow` on the Tldr scenes is a **≤5 character display mark**.
- `ClaudeCodeBeat`'s `title` is echoed as the language badge, so it reads as a filename, and
  §8.12 requires its body to be **real code** — prose in a code card is a sweep FAIL.
- `ClaudeTldrWhat`, `ClaudeTldrWhy` and `ClaudeDefinitions` need `durationSeconds`, or only
  the first line reveals before the beat ends. The prop is not listed by `art scenes --check`.
- `BrutalistHesitantWriter` at 4 lines / 180px clears the title-safe edge and the 55% fill
  floor. Five lines bleeds; 160px underfills at 53%.
- Display type spills 1–4px past the left title-safe edge at `SAFE.x` 96, and body type at
  fontSize 48 measures 40px against GATE T's 41px floor. Both fixed in shared components.
- §8.10 is advisory: narration should discuss the card, not recite it.
