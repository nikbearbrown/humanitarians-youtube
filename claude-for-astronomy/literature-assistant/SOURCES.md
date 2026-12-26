# SOURCES — Ep. 23, *Ask for the List.*

## The short version

**There are no cited figures in this reel.** Every number spoken or shown is
produced by `assets/litsearch.py` and asserted by `assets/gen_lit.py`. This
file records what the inputs are and what the reel does not claim.

## Inputs, and why each was chosen

| Input | Value | Status |
|---|---|---|
| Refereed astronomy papers a year | 25,000 | **Stated**, order-of-magnitude, chosen to be ordinary |
| Growth in that rate | 3.5% a year | **Stated** |
| Papers one person reads a year | 100 | **Stated** |
| Career length | 30 years | **Stated** |
| Retriever quality `g` | 0.15 good · 0.02 poor · 0 not indexed | **A stated model**, not a measurement |
| Hours to read one result | 0.5 | **Stated** |
| `D`, what a miss costs | 2,000 h · 4 h | **Stated stakes** — and the episode's whole point is that you supply this |

Everything else — the career total, the read fraction, recall at k, every
`k*`, every expected cost, the 74× and the 5.8× — is computed from those.

## The retriever model

The rank of the paper you need is treated as **geometric**: each successive
result is the right one with probability `g`. That is an assumption, stated
on screen in the B04 citation and in `FACTCHECK.md` F3. It is not a claim
about any real search system.

It was chosen because it gives a closed-form optimum to check the numerical
scan against. The episode's claim is about the **shape** — that the best `k`
moves with what a miss costs, and collapses when retrieval fails — and that
holds for any decreasing miss-probability curve.

## What this reel is not

- **It does not name, grade or benchmark any literature tool, database or
  model.** No product figure appears anywhere in it.
- **It does not make a hallucinated-citation claim.** That is a real and
  well-known concern, and it would need data this reel does not have, so the
  reel does not assert a rate for it.
- **It does not claim summaries are useless.** Self-check C8 shows a summary
  is the right call on a low-stakes question, and the film says so out loud.

## Method and provenance

- **Executable evidence** (`docs/EXECUTABLE-EVIDENCE.md`): the episode runs
  its own computation. Five plates, one library, ten assertions.
- **Plates** drawn with PIL and numpy at 3× supersample; imagery only, no
  text, ticks or legend. Two axis decisions that could have misled are
  documented in `FACTCHECK.md` F10.
- **No stock imagery, no AI-generated imagery, no screenshots.**
- **Math typesetting** (`docs/MATH-TYPESETTING.md`): no LaTeX and no
  matplotlib on this host, so `MathTex` is unavailable. B05 uses a structured
  layout with a real raised superscript rather than the prose fallback that
  doc forbids.

## Voice — a recorded deviation

Kokoro `af_bella`, as Eps. 06–22 were, against the channels table's current
`am_onyx` for `claude-hai`. Kept deliberately for series continuity; also
recorded in `beat_sheet.json` and `PEDAGOGY.md` §5.

## Cost

Fellow Tier end to end. **$0.00.** No API was called. Nothing was published.
