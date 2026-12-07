# Compared To What?

**Fellow:** Uday Sonawane
**Date:** 2026-12-01
**Format:** `ai-explainer` spine (Brutalist)
**Runtime:** ~4:37 (276.55s measured) · 11 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Topic:** AI · wildfire prediction
**Deliverable (local):** `ForestFirePrediction_UdaySonawane_12_01_2026.mp4`

## The title was changed, and the change is the argument

Commissioned as *"How AI is used to predict forest fires"*, retitled under the
standing permission to make a title professional and correct.

The retitle carries the thesis: a wildfire prediction score means nothing on its
own. **Compared to what** — which prediction, against which baseline, at what
cost — is the question that decides whether a number is good.

## What this video is about

B01 splits the question, because "predicting forest fires" bundles several
different predictions that are not interchangeable.

**The framework (B02) — three questions for any wildfire prediction claim:**

1. Which prediction is being made?
2. Compared to what baseline?
3. What did the better number cost?

B03 starts with the public benchmark (*Next Day Wildfire Spread*), and **B04
reads it properly** — because both halves of the metric have to be read
together, which is where a headline figure usually goes wrong. B05 moves to an
operational system assessed at scale, and B06 is what those better numbers cost.

B07 gives three limits, and **the first one costs the author part of his own
argument** — stated rather than quietly dropped.

## Sourcing

Two primary sources, both read directly; every figure on screen comes from one
of them. No vendor page, no press release, no secondary summary.

- Huot et al., *Next Day Wildfire Spread* (arXiv:2112.02447v2, Table II)
- Bennett et al., *Assessment of fire spread predictions from W.I.S.E.*
  (International Journal of Wildland Fire 35(8), WF26072)

Full ledger in [`SOURCES.md`](./SOURCES.md).

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan (source of truth) |
| `README.md` | This file |
| `SOURCES.md` | Both sources, how each was accessed, and what each figure supports |
| `FACTCHECK.md` | Claim-level verdicts |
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
