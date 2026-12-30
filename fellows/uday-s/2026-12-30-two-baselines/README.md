# Two Baselines

**Fellow:** Uday Sonawane
**Date:** 2026-12-30
**Format:** `ai-explainer` spine (Brutalist)
**Runtime:** ~4:54 (294.13s measured) · 12 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Topic:** AI · video encoding
**Deliverable (local):** `MediaEncodingAI_UdaySonawane_12_30_2026.mp4`

## The title is the finding

Commissioned as *"Optimizing media for a particular source using AI"*, retitled
under the standing permission to make a title professional and correct. Read as
the per-title / per-shot bitrate-ladder problem, which is where this question
has real measurements.

One model, one results passage, two numbers: **+5.99% / +5.58%** against the
static one-size-fits-all ladder, and **−1.77% / −2.54%** against exhaustive
encoding. Same method, same table, both true. Which one gets quoted depends
entirely on which baseline is named — and that choice is the episode.

## What this video is about

B01 says plainly that tailoring the ladder to the content works, and that this
part is neither controversial nor AI. The question is what the machine learning
adds on top.

**The framework (B02) — three questions for any optimisation claim:**

1. What is the percentage *against*?
2. At what measured quality?
3. Is the method optimising the thing, or the search for the thing?

**B04 is the hero, and it is three quoted sentences rather than a figure.** From
the abstract, §I and §II, all saying the same thing: the purpose of learned
prediction is to avoid exhaustive search encoding. The ML here optimises **the
search**, not the compression — which is a different place from where most
summaries put it.

B03 gives the scale of the problem that makes the search worth avoiding: 564
bitstreams per source clip, 300 videos, **169,200 encoded shots** to build the
ground truth.

B05 and B06 then show the same model against each baseline in turn, and side by
side. B07 shows the lighter, live-oriented feature set so the paper's strongest
configuration is not the only one on screen.

## What the video cannot do, on screen

B08 carries four limits, and the first is a **403, twice**.

Netflix's own technology-blog posts — the origin of the widely-quoted "~20% for
per-title" and "~28/34/38% at equal VMAF" figures — refused both requests.
**None of those numbers appear anywhere in this video**: not in narration, not
on screen, not in a citation strip. Secondary blogs restating them were
deliberately not used, because a restatement of an unreachable primary is not a
source. That cost the video its most quotable figures, and the viewer is told
so.

The other three: the paper's PDF would not render as text either and had to be
extracted locally; the quoted figures are one encoder and one model family, the
paper's strongest configuration; and the dataset is small by the paper's own
note, paraphrased rather than quoted because that passage was read as a summary.

No VVC figure is used anywhere, because the paper's text and table disagree
(2.86%/3.70% versus 2.685%/3.701%). No compute-saving percentage is given
either — the paper quantifies the problem but never states a speed-up against
exhaustive encoding, so the video quantifies the problem and not the saving.

## Sourcing

One primary source, and every figure comes from it. Full ledger in
[`SOURCES.md`](./SOURCES.md).

- *Convex Hull Prediction Methods for Bitrate Ladder Construction: Design,
  Evaluation, and Comparison* (arXiv:2310.15163v4)

The fetch returned unreadable binary, so the locally-saved PDF was extracted
with `pdftotext -layout` and read as text — the same method as the previous
explainer's CFPB report.

All paired figures are reported as YPSNR / VMAF in that order, the paper's own
convention, and the narration names VMAF aloud when quoting the second number so
the metric is never implicit.

No vendor, product or service is named as a recommendation, and no claim is made
about any streaming platform's current practice.

## No bar charts, deliberately

There is **no bar set in this episode**, and here that is the point rather than
a style preference. The two headline figures are a gain and a loss measured
against two *different* baselines; drawing them on any shared axis would imply
they are commensurable magnitudes — precisely the error the episode is about.

B05 and B06 are cards instead, shown in sequence and then together, with the
baseline named on each. Third episode running where a shared numeric axis was
considered and refused for a stated reason.

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan (source of truth) |
| `README.md` | This file |
| `SOURCES.md` | The paper, verbatim quotes, and what could not be read |
| `FACTCHECK.md` | Claim-level verdicts, every on-screen figure |
| `CHECKS-REPORT.md` | PROOF gate, with the teaching arc |
| `SHOTLIST.md` | Per-beat shot plan |
| `PROMPTS.md` | Reproducible prompts used to build the video |
| `scenes.py` | Authored Manim scenes |
| `layout_audit.md` / `.json` | Frame-level layout audit |

Not tracked here (gitignored, local only): `clips/`, `media/`, `manim/`,
`pantry/`, `_qc/`, `mp3/`, `qc-sheet.png`, and the masters.

**No `BUILD-LOG.md` in this package**, as with the other recent videos.

## Toolkit (rebuild)

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install
./setup
```

Audio-first, Kokoro-only, no API keys. Full prompt path is in `PROMPTS.md`.

## Publishing

Not authorized by this package. The master stays local until a human decides to
share or upload.
