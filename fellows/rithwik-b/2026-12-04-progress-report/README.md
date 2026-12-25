# Progress report — renewal period, to 4 December 2026

**Written:** 2026-12-04 (finished after midnight, 5 Dec) · **Fellow:** Rithwik B.
**Agreement:** 1 Nov 2026 – 31 Jan 2027 · **Project:** AI Fluency × Brutalist, and the
Medhavy bio-art figure audit

## What this report is

This report covers the work items from the renewal plan that are now in this folder.
Everything listed was built, rendered and checked on 4 December 2026, working with
Claude. It does **not** reconstruct weekly reports or hours for 2–27 November. Hours for
this period go in [weekly-hours/](../weekly-hours/README.md), from my own records.

## Done

| Item from the plan | Where | State |
|---|---|---|
| Extend the audit to the full figure library | [2026-12-04-bio-art-duplicate-audit](../2026-12-04-bio-art-duplicate-audit/) | Done. 184 of 234 figures repeat a drawing. Molecules: 44 of 49, using 16 drawings. |
| Duplicate detector, checked against the hand audit | [dupdetect.py](../2026-12-04-bio-art-duplicate-audit/dupdetect.py) | Built. F1 0.47 against the hand labels. On inspection, the hand labels were inconsistent and the detector was right (see [REPORT.md](../2026-12-04-bio-art-duplicate-audit/REPORT.md)). |
| A new explainer film every two weeks | [Why Generators Recycle](../2026-12-04-why-generators-recycle/) (2:44) · [Prompt vs Image](../2026-12-04-prompt-vs-image/) (2:36) | Built, GATE V clean, frame-reviewed. Fact-checks drafted, **not signed**. Not published. |
| Re-cut one beat of the bio-art reel | [A Blank Page and 49 AI Figures](../2026-09-21-a-blank-page-and-49-ai-figures/) | Re-cut and re-voiced in the series voice. Re-cut fact-check rows drafted, **not signed**. |
| Next film | [FILM-9-OUTLINE.md](FILM-9-OUTLINE.md) | Outline only: *Near-Identical Isn't Identical*. |

## Findings worth a decision

1. **The generator changed between batch 003 and batch 004.** Batches 001–003 have no
   repeated drawings. Batches 004–009 are 84% repeats. Worth asking the bio-art
   maintainers what changed.
2. **My September audit undercounted.** 31 of 49 became 44 of 49. Its template labels
   also merged different drawings. The bio-art reel's B06 said "pixel-identical" (no two
   files are byte-identical) and had the grade counts wrong (8 / 38 should be 7 / 39).
   Both are corrected in the re-cut.
3. **Gate vs frame review, this round:**
   - The gates caught 2 problems: an edge bleed, and the reel's undersized cards.
   - Frame review caught 6 the gates passed: a wrong count on screen, "FILM 1 BUILD"
     eyebrows (×2), an audit row cut off the card, and the reel's old channel label and
     outro handle.
   - Same pattern as films 1–4: a passing gate is not a finished film.

## Not done yet

- **Sign the fact-checks:** the six from films 1–6, the two new ones, and the reel's
  re-cut rows. Then compile final masters with `./art final`. This is the fellow's
  sign-off; nothing here is signed on my behalf.
- **Viewer fix PR to `Medhavy/bio-art`.** Not opened.
- **Real structures for named drugs** (RDKit / PubChem). Not started.
- **Upload renders to the shared Drive**, then get PM pre-approval before any YouTube upload.
- **Films 2–6 have the same "FILM 1 BUILD" eyebrow on B07.** One re-render each.
  *Correction, 14 Dec:* only films 5 and 6 were wrong; films 2–4 really show film 1's
  build. Both fixed, see the [14 Dec report](../2026-12-14-progress-report/README.md).

## Next

Film 9 from the outline, using the same audit data. Then the RDKit / PubChem replacement
for named-drug figures.
