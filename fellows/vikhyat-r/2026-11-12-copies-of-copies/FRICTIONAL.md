# FRICTIONAL — Copies of Copies

Append-only. Newest entry at the bottom.

Built 10 November 2026 alongside `hai-data-center-power`.

---

## 2026-11-10 — Two versions, one year on screen

The paper exists twice: arXiv 2305.17493 ("The Curse of Recursion", first posted May 2023, v3 April
2024) and Nature 631 (July 2024, new title). The arXiv download came back flagged as a 2-page PDF by
`pdfinfo` but extracted in full; the Nature PDF extracted cleanly too. The reel follows the Nature
text — every quote and page in `FACTCHECK.md` is from it — and says "twenty twenty-four".

---

## 2026-11-10 — A number that reads two ways

"losing some performance, from 20 to 28 perplexity points" could be read as perplexity going from 20
to 28. It can't be: the first model scores 34, and Fig. 1b's axis runs 35–60. So it's a loss of 20–28
points, and the reel says "twenty to twenty-eight points worse".

---

## 2026-11-10 — Script choices for the voice

- "OPT" would likely be read as the word "opt", so the narration says "a small model from Meta" and
  the name OPT-125m stays on screen.
- "WikiText" isn't named in narration either — the paper never says what the dataset is drawn from,
  so the narration says "a standard text dataset" and the name stays on screen.
- "according to the authors", not "the authors write" (heard last round as "the author's right").
- Example 1's Gen 9 text has tokenizer marks ("black @-@ tailed"); on screen they're hyphens.

---

## 2026-11-12 — Pre-check, then by eye (build resumed after a pause)

Build paused on 11 November and resumed at 6 am on 12 November; the interrupted pre-check and the B00
opener render were thrown away and redone. Audio and word alignment were already complete and were
re-checked, not regenerated.

- **Voice check.** All 11 narrated clips were transcribed with faster-whisper and compared with the
  script. Differences were only numerals written as digits and "tails"/"tales" (same sound, clear in
  context). Nothing was reworded.
- **What resisted.** The pre-check script prints nothing for the portrait pass if the reel path is
  relative (it `cd`s into the reel, then looks for `vertical/` relative to it), so my first run said
  "landscape: problems above" and silently skipped 9:16. Run with an absolute path.
- **Gates found, then fixed in the scene source:** B04 landscape labels sitting on curves; B06 landscape
  quote card on top of the axis numbers; portrait B01 caption on the source line; portrait B02 "rare
  cases" on the curve; portrait B04 labels on the narrowing curve and the shifted curve crossing the
  right edge (the curve is now cut at ±2.6 σ-units and shifted less); portrait B09 text at the edge.
- **By eye, after the gates passed:**
  - B05: the arrow from the dataset page went through the "WikiText-2" caption; it now starts under
    the caption. Portrait generations moved down so that arrow is long enough to read.
  - B09: "no original data" sat on the red line; moved left of it.
  - Portrait B10: the first card's icon touched its text, and the third card ran into the source
    line; icons scaled down, cards shortened.
