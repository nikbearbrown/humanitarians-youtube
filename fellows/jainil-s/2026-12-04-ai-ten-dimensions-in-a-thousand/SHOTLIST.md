# SHOTLIST — Ten Dimensions In A Thousand

Week ending 2026-12-04 · `ai-` track · 8 beats · master 16:9 3840×2160.

SHOW authored before narration. Durations are the measured Kokoro `am_onyx`
MP3s — the master clock.

| # | Act | Scene | Audio | What the viewer WATCHES |
|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | 18.94s | Greeting (`Talofa, Jainil`) · the question types in · two output lines answer it |
| B01 | BLUF | `BrutalistHesitantWriter` | 11.16s (+0.8 lead) | Types **dimensions**, deletes it, types **columns** |
| B02 | SETUP | `ClaudeBarChart` | 18.84s | Six bars climbing 1.1% → 88.7% as columns go 2 → 1000 |
| B03 | BODY | `CardSet` | 20.27s | Two cards, both headed **512 columns** — 10 real dimensions vs 512 |
| B04 | BODY | `ClaudeBarChart` | 18.43s | Seven bars, 31.7% → 83.2%, every row at identical storage |
| B05 | LAND | `StageRail` | 30.20s | Two neighbours → their ratio → fit the slope, with *9.8 when the truth is 10* |
| B06 | HANDOFF | `ClaudeComposerAsk` | 18.22s | "Your turn." · the prompt types in and is read aloud |
| B07 | OUTRO | `HaiTitleOutro` | 3.99s | Title restate · `@HumanitariansAI` |

**Total 140.1s + 0.8s lead = 140.9s — 2:20.8.** Master window 2:00–5:00 ✓ ·
Short cap 3:00 ✓. Inside the window on the first audio pass.

---

## The spine

Cold open → BLUF → the famous result → the thing it leaves out → the same
measurement with only the data changed → how to measure your own → handoff →
outro. Typing appears in exactly three beats.

## B02 and B04 are the same chart twice, on purpose

The axis is identical, the metric is identical, the bars climb the same way.
The **only** thing that differs is what is driving them: in B02 it is the
column count, in B04 it is the data's true dimension at a fixed column count
of 512.

Reusing the shape is what makes B04 land. A viewer who has just read B02 does
not have to learn a new chart — they recognise it, and the recognition is the
argument: *same picture, different cause.* ILLUSTRATE LAW's concern is
consecutive beats sharing a scheme; the `CardSet` at B03 sits between them and
states the swap in words first.

## B01 is the whole thesis in one word

`dimensions` → **columns**. The viewer arrives believing their 1536-dim
embedding has 1536 dimensions. It has 1536 *columns*. Everything after B01 is
the consequence of that distinction, so the correction lands before any
evidence does.

## What this reel refuses to do

It does not claim vector search is broken. The curse is measured and
confirmed in B02 — on uniform random data, which is the worst thing data can
be and is not what an encoder produces. The reel's job is to put the famous
result back in its box, not to repeat it.

It also does not claim a practical cost it could not measure. **Two candidate
consequence beats were built and thrown away**: query-perturbation stability
(non-monotonic, 92%/97%/86%) and int8 quantisation recall (99.1% → 98.3%, no
effect). Both are recorded in `FACTCHECK.md`. The consequence the reel states
is the one on the chart.

## Accent discipline

One terracotta moment per beat: B01 the deleted word · B02 the 1000-column
bar · B03 the worst-case card · B04 the 512-dimension bar · B05 the slope
stage · B07 the period.

## Fill (GATE V)

`ClaudeBarChart` at six and seven bars is its well-tested range. `CardSet` at
two cards is the delivered shape, unaffected by the A21 density rework.
`StageRail` at three stages is the count its budget was tuned for.

**Measured, not assumed** — that distinction is the A25/A26 lesson, and the
only reason this reel's components are safe is that all three are running at
item counts they have shipped at before.

B01 and B07 carry `qc.sparse` waivers, as on every prior reel.
