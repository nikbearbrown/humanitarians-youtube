# Confidently Wrong

**Slug:** `hai-confidently-wrong` · **Voice:** Kokoro `am_onyx` · **Beats:** 11 · **Est. runtime:** ~2:50

A STEM AI explainer on calibration: what a confidence number is supposed to mean, and what
mine turned out to measure instead.

## The claim

In Part 4 of Known Unknowns I asked a model fifty-eight questions where I already knew the
answer, because I had removed a dependency myself. Alongside each answer I asked for a
confidence score. The score did not track correctness. It tracked which answer the model
gave: about 0.89 whenever it claimed sufficiency, about 0.78 whenever it reported a gap,
whether or not that claim was true.

As a test for whether evidence was genuinely missing, the score gives AUC 0.536. A coin gives
0.500.

## Why this is first-party

Every number on screen is from my own run, committed under `results/` in the Known Unknowns
project folder. Nothing here is quoted from a paper or reconstructed. Provenance is in
[SOURCES.md](SOURCES.md); claim-level verdicts are in [FACTCHECK.md](FACTCHECK.md).

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | The reel. 11 beats, Remotion patterns, narration |
| `PEDAGOGY.md` | What a viewer should leave with, and how the order builds it |
| `SOURCES.md` | Where every on-screen artifact came from |
| `FACTCHECK.md` | Claim-level verdicts before publishing |
| `description.txt` | YouTube description |
| `README-RUN-THIS.md` | The build commands |

Build artifacts (`BUILD-LOG.md`, `CHECKS-REPORT.md`, `TYPECHECK.md`, `qc-contact-sheet.png`,
`mp3/`, `media/`) are produced by the toolkit during the run and are not written by hand.
