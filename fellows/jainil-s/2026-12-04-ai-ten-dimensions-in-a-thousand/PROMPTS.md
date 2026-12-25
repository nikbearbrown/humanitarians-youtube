# PROMPTS — Ten Dimensions In A Thousand

Week ending 2026-12-04 · `ai-` track.

Deterministic Remotion scenes throughout. No image prompts, no stills, no
human-supplied media. Cost $0.00.

| # | Composition | Props from |
|---|---|---|
| B00 | `ClaudeComposerAsk` | authored |
| B01 | `BrutalistHesitantWriter` | authored · `seed: ai-ten-dimensions-in-a-thousand-b01` |
| B02 | `ClaudeBarChart` | `dimension_results.json` → `uniform` |
| B03 | `CardSet` | authored |
| B04 | `ClaudeBarChart` | `dimension_results.json` → `intrinsic` |
| B05 | `StageRail` | authored, with the estimator figure from `estimator` |
| B06 | `ClaudeComposerAsk` | authored |
| B07 | `HaiTitleOutro` | authored |

**Zero new components.**

## Why the metric was changed before any beat was authored

The first pass charted the literature's contrast ratio,
`(farthest−nearest)/nearest`. It spans **136 at two columns down to 0.13 at a
thousand** — three orders of magnitude, undrawable on one linear axis without
either a log scale or throwing away the interesting end.

Switching to `nearest / farthest` gives the identical measurement bounded
between 0 and 1, charts cleanly, and reads directly in narration: *"the
nearest point is eighty-nine percent as far away as the farthest."* Chosen for
legibility, not to flatter the result — the two are the same number
rearranged, and `FACTCHECK.md` says so.

## Data reconciliation

Numeric props are rewritten from `dimension_results.json` before rendering.
It caught one typed value on this build: B02's 2-column bar had been written
as `1.0` where the data says `1.1`.

**Prose figures were then checked by hand as a separate pass** — the spoken
"one percent", "fifty-eight", "eighty-nine", "forty-five", "eighty-three",
"nine point eight", "twenty-one", and the B05 stage note. The numeric pass
cannot see numbers inside sentences; that is the standing lesson from the
2026-11-13 reel, where an invented percentage sat in card text.

## B02 and B04 are the same component, deliberately

Both `ClaudeBarChart`, separated by the `CardSet` at B03. They are the setup
and the reversal: the first is the famous result on the worst-case data, the
second is the same measurement at fixed storage with only the data's true
dimension changing. Giving them the same shape is what makes the second one
land — the axis is familiar and only the cause has moved.

## The handoff prompt (B06)

> Here is a sample of our embedding vectors. Implement the two-NN intrinsic
> dimension estimator, report the intrinsic dimension alongside the column
> count, and tell me what else could explain our retrieval quality given that
> number.

Why this prompt: the estimator is short enough to be written on request, the
answer is a single number the viewer does not currently have, and the second
clause turns it into a diagnosis rather than a statistic.

## Render

```bash
ART_CONCURRENCY=4 python3 runtime/scripts/remotion_scenes.py <reel>
python3 runtime/scripts/compile.py <reel> --height 2160 --out <reel>
python3 runtime/qc/final_frame_check.py <reel> --mp4 <reel>/<slug>.mp4
```

`--height 2160` is not optional (A20). Chain commands; never drive a build
from a scratchpad script (A23). **Write all four of FACTCHECK, SHOTLIST,
PROMPTS and SOURCES before the first compile** — GATE F checks more than
FACTCHECK, which cost a round trip on both 2026-11-13 and 2026-11-27. Never
edit the beat sheet while a render for that reel is in flight (A27).
