# Faster At What, Exactly?

**Fellow:** Uday Sonawane
**Date:** 2026-12-15
**Format:** `ai-explainer` spine (Brutalist)
**Runtime:** ~5:11 (310.89s measured) · 12 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Topic:** AI · developer productivity
**Deliverable (local):** `GameDevAI_UdaySonawane_12_15_2026.mp4`

## The brief asserted a chain, and the video takes it apart

Commissioned as *"enabling faster game development as well as browser gaming
because of efficiency of coding with AI"*, retitled under the standing
permission to make a title professional and correct.

The commissioned phrasing is a causal chain — AI coding efficiency, therefore
faster games, therefore browser gaming — and accepting it would have produced
an advertisement. **B01 splits the two claims instead.** The body measures the
first across three randomised trials. The second is a platform-capability
question about what browsers can run, no source on it was gathered, and the
video says on screen that it is not answering it.

## What this video is about

**The framework (B02) — three questions for any "AI makes coding faster"
claim:**

1. Who, on what code?
2. Measured, or remembered?
3. How much of shipping is typing?

B03 reports the large positive result first and in full: **55.8% faster**, with
its 21–89% interval, on an HTTP server written from scratch. B04 is Google's
enterprise trial — about 21%, on a task seeded with 474 lines, with a
coefficient interval that crosses zero and the authors' own words that it is
not significant.

**B05 and B06 are the hero.** Sixteen maintainers working on repositories they
had averaged five years on took **19% more time** with AI allowed. B06 is the
part that is hard to accept: they forecast 24% faster going in, believed 20%
faster coming out, and the clock disagreed with both. Economists predicted 39%
shorter; ML experts, 38%.

**B07 is the synthesis, and it is mine.** Ordered by how much code the work
already carried — nothing, a seeded task, a mature repository — the three
results line up as one gradient rather than contradicting each other.

## The beat that takes the video apart

B08 carries four limits and two of them are about this video's own evidence:

- **METR's confidence interval is not shown**, because the paper's HTML was
  readable only to about the first 20% and the appendix defining the interval
  method could not be reached. An interval exists. Showing the point estimate
  bare is the honest option; importing bounds would not be.
- **Google's interval is not converted** to a percentage, because their CI is
  on a regression coefficient, not the percent scale. Converting it would be my
  arithmetic, so the video shows their coefficient and their own sentence.
- **The 55.8% is conditional on finishing** — 95 recruited, 35 completed across
  both groups.
- **None of the three trials is a game.** No engine, no asset pipeline, no
  console certification. Placing game development at the mature-codebase end of
  B07's gradient is an inference, and B08 says on screen that the step is mine.

## Sourcing

Three randomised controlled trials, all read directly — no vendor page, no blog
post, no literature-review summary. Full ledger in [`SOURCES.md`](./SOURCES.md).

- Peng, Kalliamvakou, Cihon, Demirer, *The Impact of AI on Developer
  Productivity: Evidence from GitHub Copilot* (arXiv:2302.06590)
- Paradis et al. (Google), *How much does AI impact development speed? An
  enterprise-based randomized controlled trial* (arXiv:2410.12944)
- Becker, Rush, Barnes, Rein (METR), *Measuring the Impact of Early-2025 AI on
  Experienced Open-Source Developer Productivity* (arXiv:2507.09089)

Deliberately excluded: the pooled multi-firm figures and the literature
reviews, which were seen in search results but not read at source.

## A chart that was dropped during the build

The shot list originally called for B07 to draw the three trials as bars on one
axis, with the slowdown below the baseline. That was dropped while building it:
two of the figures are time *reductions* and one is a time *increase*, so they
are not the same quantity, and a shared scale would invite a comparison none of
the three papers supports. B07 is an ordered card gradient instead, each study
in its own wording.

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan (source of truth) |
| `README.md` | This file |
| `SOURCES.md` | All three trials, verbatim quotes, and what was excluded |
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
