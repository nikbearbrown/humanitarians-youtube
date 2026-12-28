# PROMPTS — Ep. 22, *Fly Higher.*

## Generative image prompts used

**None.** This reel contains no generated imagery, no stock photography and
no screenshots. REBUILD LAW: every figure is drawn by code in this folder.

- Five plates: `assets/gen_search.py` (PIL + numpy, 3× supersample).
- Ten Manim scenes: `scenes.py`, rendered twice — once at 3840×2160 and once
  at 2160×3840.
- Four Remotion beats: shipped library compositions, rendered through
  `runtime/scripts/remotion_scenes.py`.

The stone in `gsd.png` is a procedurally generated shape (`_stone_rgb()`),
rendered once at 256×256 and resampled three ways. It is a demonstration of
sampling, not a picture of a meteorite, and `SOURCES.md` says so.

## Library check before authoring (GATE L)

| Beat | Asked for | Result |
|---|---|---|
| B00, B12 | the Claude composer with a typed ask | HIT — `ClaudeComposerAsk` (+ `…916`) |
| B02 | typed-then-corrected overview | HIT — `BrutalistHesitantWriter` (+ `…916`) |
| B11 | a one-page verdict artifact | HIT — `ClaudeVerdictArtifact` (+ `…916`) |
| B13 | a title outro carrying a HANDLE, in both aspects | **PUNT** — `ClaudeTitleOutro` is locked to @NikBearBrown (OUTRO-LOCK.md) with `handle`/`subline` removed from its schema; `CodexTitleOutro` takes a handle but has no 916 composition. Authored in Manim. Already logged in `TEMPLATE-MISSES.md` by Ep. 21. |
| B03–B10 | plate-and-label figure beats | Authored in Manim — this reel's own chassis. |

## The prompt the reel hands the viewer (B12)

> Here is the smallest target my detector handles reliably, in pixels, and
> here is my sensor pitch and focal length. What altitude does that allow,
> and how long would it take me to survey my search area?

What to look for in the answer, per the beat:

- a **ceiling in metres**, not a recommendation to retrain;
- and then a second question that the model cannot answer — whether the
  aircraft can actually fly that fast.
