# PROMPTS — Ep. 23, *Ask for the List.*

## Generative image prompts used

**None.** No generated imagery, no stock photography, no screenshots.
REBUILD LAW: every figure is drawn by code in this folder.

- Five plates: `assets/gen_lit.py` (PIL + numpy, 3× supersample).
- Ten Manim scenes: `scenes.py`, rendered twice — 3840×2160 and 2160×3840.
- Four Remotion beats: shipped library compositions, rendered through
  `runtime/scripts/remotion_scenes.py`.

## Library check before authoring (GATE L)

| Beat | Asked for | Result |
|---|---|---|
| B00, B12 | the Claude composer with a typed ask | HIT — `ClaudeComposerAsk` (+ `…916`) |
| B02 | typed-then-corrected overview | HIT — `BrutalistHesitantWriter` (+ `…916`) |
| B11 | a one-page verdict artifact | HIT — `ClaudeVerdictArtifact` (+ `…916`) |
| B13 | a title outro carrying a HANDLE, both aspects | **PUNT** — `ClaudeTitleOutro` is locked to @NikBearBrown; `CodexTitleOutro` has no 916. Authored in Manim. Already logged in `TEMPLATE-MISSES.md`. |
| B03–B10 | plate-and-label figure beats | Authored in Manim — this reel's chassis. |

## The prompt the reel hands the viewer (B12)

> Give me a **ranked list** of prior work on this, not a summary, and tell me
> plainly what you could not find or could not access. Here is what I am
> about to spend if nobody has done it already.

What to look for in the answer, per the beat:

- **a list and an admission of gaps**, not a paragraph;
- then set your own `k` from what being wrong would cost — a number the model
  does not have.
