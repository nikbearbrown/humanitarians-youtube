# Full-library duplicate audit — Medhavy bio-art

**Date:** 2026-12-04 · **Author:** Rithwik B.
**Repo checked:** local clone of `Medhavy/bio-art` (`main`), `index.json` entries with a `file_png`.
**Script:** [`dupdetect.py`](dupdetect.py) · **Outputs:** [`out/`](out/)

```bash
brutalist.art/.venv/bin/python bio-art-audit/dupdetect.py bio-art bio-art-audit/out
```

## What was asked

The September audit graded the 49 molecule/drug figures by hand. It found 31 of 49 on
five recycled templates. The plan for this period was to (1) extend that check to the
whole library, and (2) build a detector that finds repeats automatically, checked
against the hand audit.

## Method

1. Composite each transparent PNG on white. Reduce it to 64×64 greyscale.
2. Compute the mean absolute pixel difference (0–255) for every pair of the 234 figures.
3. Join every pair under **2/255** into clusters (single linkage).
4. Check every cluster by eye on contact sheets (`out/all-clusters-a.png`, `-b.png`).

Why 2/255: on the 49 hand-labelled figures, pair-level F1 is flat from 2 to 5 (0.47–0.48).
2 is the strictest threshold on that plateau. At 8, unrelated drawings start to merge
(precision drops to 0.25).

## Results

**234 figures. 184 (79%) repeat a drawing used by another figure, in 33 clusters.**
Cluster sizes: 29, 18, 17, 13, 10, 8, 7, 6, 6, 6, 5, 4, 4, 4, then 2–3.

No two files are byte-identical. These are near-identical images: the same layout
and shapes, with different labels in the prompt.

### By category

| Category | Figures | Repeat a drawing | Rate |
|---|---:|---:|---:|
| molecule | 49 | 44 | 90% |
| protein | 34 | 30 | 88% |
| tissue | 52 | 44 | 85% |
| organelle | 22 | 17 | 77% |
| cell | 20 | 15 | 75% |
| enzyme | 4 | 4 | 100% |
| receptor | 2 | 2 | 100% |
| structure | 2 | 2 | 100% |
| nanoparticle | 1 | 0 | 0% |
| *(no category)* | 48 | 26 | 54% |

The molecule result is worse than the hand audit found: **44 of 49, not 31.** The 49
figures hold only **16 distinct drawings**.

### By batch

| Batch | Figures | Repeat a drawing |
|---|---:|---:|
| 001–003 | 15 | 0 |
| 004 | 40 | 33 |
| 005 | 40 | 37 |
| 006 | 40 | 35 |
| 007 | 40 | 34 |
| 008 | 40 | 32 |
| 009 | 19 | 13 |

The first three batches contain no repeats. Every repeat is in batches 004–009 (184 of
219, 84%). And 26 of the 33 clusters span two or more batches, so this is not one bad
run. It reads as a change in the pipeline between batch 003 and batch 004. That is an
inference from the numbers, not something I have confirmed in the pipeline's history.

### The largest groups

| Cluster | Size | What it holds |
|---|---:|---|
| 0 | 29 | Strand → circle → diamond drawing. p53, MDM2 and p21 figures, a napkin-style timeline, a napkin cell, broken-DNA figures. Molecule 12, protein 11, tissue 3. |
| 1 | 18 | Single-panel "clean educational" diagram. Molecule 8, protein 7. |
| 2 | 17 | Multi-panel layout. Tissue 7, molecule 7. |
| 3 | 13 | Cell outline with membrane, across organelle, tissue, receptor and cell prompts. |
| 4 | 10 | "Anatomically correct medical illustration." Nine tissue figures. |
| 8 | 6 | Wavy strand → lens. Base excision, nucleotide excision, mismatch and double-strand-break repair, the four-panel repair figure, one sequence image. |

## Agreement with the hand audit

Pair-level agreement at 2/255 on the 49 molecule figures:

- precision 0.689
- recall 0.356
- F1 0.47

| | Pairs |
|---|---:|
| Joined by the detector, split by hand | 42 |
| Joined by hand, split by the detector | 168 |

**The renewal goal, "detector agrees with the hand audit", is not met as a number.** But
I looked at the disagreeing pairs on contact sheets (`out/disagree-fp.png`,
`out/hand-template-B.png`, `out/hand-template-C.png`). In every group I checked, the
detector was right and the hand labels were inconsistent:

- The same drawing was labelled B in one row and D in another, C and D, A and E, or
  "unique".
- Hand templates B and C each hold two or more different drawings.

So the low recall mostly measures errors in the hand labels, not misses by the detector.
The hand audit's per-figure usefulness grades (0 useful · 7 partial · 39 not useful · 3
incorrect) are a separate judgment, and this check does not change them.

## Corrections this forces

- The bio-art reel (B06) said 16 figures were "pixel-identical". No two are
  byte-identical. It also grouped the DNA-repair figures with the p53 group, but they are
  a separate drawing (cluster 8 vs cluster 0). Re-cut on 2026-12-04.
- The reel's B06 caption said 8 partial / 38 not useful. The audit table says 7 / 39.
  Corrected in the re-cut.

## Limits

- At 64×64 greyscale, two figures that differ only in colour or in fine text look the
  same. Every cluster was checked by eye for this reason.
- Single linkage can chain: A ≈ B and B ≈ C puts A and C together. No chained cluster
  held visibly different drawings at 2/255.
- 48 figures have no category in `index.json`. They are included in the totals and
  listed as "no category".
- This finds repeats. It does not grade whether a figure matches its prompt. That still
  needs a person.

## Next

- Ask the bio-art maintainers what changed between batch 003 and batch 004.
- Run `dupdetect.py` on every new batch before it merges. Flag any new figure within
  2/255 of an existing one.
- Replace template figures for named drugs with real structures (RDKit / PubChem).

## Re-run on current `main` — 2026-12-14

Run against `Medhavy/bio-art` `main` at `c3387a9` (13 Dec 2026, 43 commits after the July
snapshot `706ce39`). Output: [`out-main-c3387a9/`](out-main-c3387a9/).

- **Same figures.** The 234 PNGs are byte-identical to the snapshot (same 234 MD5s), so
  the counts stand: 184 of 234 in 33 groups, same group sizes, same membership.
- **Still no exact copies.** 234 files, 234 distinct MD5s.
- **Files moved.** PNGs moved from `figures/batch-00x/` to `figures/`, and `index.json`
  no longer has a `batch` field, so the `batch` column is empty in this run. The
  batch 001–003 vs 004–009 finding can only be reproduced from the snapshot.
- **Hand audit file.** `audit-molecule-drug-figures.md` is not tracked in the repo; it is
  a local file. It was copied in for calibration only.
- **Distances.** Closest pair 0.57/255; 906 pairs under 2/255; median pair 9.7/255.
- The 13 Dec commit "added audit tool and use the reuse function in the library" is a
  library-first workflow, not a duplicate detector. Not yet read in full.
