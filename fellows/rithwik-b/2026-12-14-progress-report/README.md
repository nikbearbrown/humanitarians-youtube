# Progress report — week of 7–13 December 2026

**Written:** 2026-12-14 · **Fellow:** Rithwik B.
**Agreement:** 1 Nov 2026 – 31 Jan 2027 · **Project:** AI Fluency × Brutalist, and the
Medhavy bio-art figure audit

## What this report is

This report covers the next items from the plan, the work scheduled after
[the 4 December report](../2026-12-04-progress-report/README.md). All of it was built,
rendered and checked on **14 December 2026**, working with Claude. Nothing here is dated
earlier than the day it was done. Hours for 7–13 Dec go in
[weekly-hours/](../weekly-hours/README.md), from my own records.

## Done

| Item | Where | State |
|---|---|---|
| Film 9, *Near-Identical Isn't Identical* (2:48) | [2026-12-14-near-identical](../2026-12-14-near-identical/) | Built from the outline. GATE V 0 / 0, frame-reviewed, one defect fixed. Fact-check drafted, **not signed**. Not published. |
| Audit re-run on current `Medhavy/bio-art` `main` | [REPORT.md § Re-run](../2026-12-04-bio-art-duplicate-audit/REPORT.md) · [out-main-c3387a9/](../2026-12-04-bio-art-duplicate-audit/out-main-c3387a9/) | Same 234 files, byte for byte. Same 184 figures in 33 groups. Still 0 exact copies. |
| B07 eyebrow, films 5 and 6 | [Show What Broke](../2026-10-30-show-what-broke/QC-REPORT.md) · [The Workflow Is the Lesson](../2026-10-30-the-workflow-is-the-lesson/QC-REPORT.md) | Now "FILM 2 BUILD" and "FILMS 2–4 BUILD". B07 re-rendered, cuts recompiled, GATE V 0 / 0. |

## Findings

1. **`main` dropped batch information.** Figures moved out of `figures/batch-00x/` and
   `index.json` no longer has a `batch` field. The batch 001–003 vs 004–009 finding can
   only be reproduced from the July snapshot (`706ce39`). Worth raising with the maintainers
   together with the original question of what changed after batch 003.
2. **The hand audit file is not in the repo.** `audit-molecule-drug-figures.md` lives only
   in my local clone (and in this fellow folder). The detector needs it for calibration.
3. **Correction to the 4 Dec report.** It said films 2–6 all had a wrong "FILM 1 BUILD"
   eyebrow. Films 2–4 don't: their B07 really is film 1's build. Only films 5 and 6 were
   wrong.
4. **Gate vs frame review, this week:** the gates caught 0 defects, and frame review caught 1
   (Film 9's B03 chart hid the numbers the beat was about).

## Not done yet

- **Sign the fact-checks:** films 1–9 and the reel's re-cut rows. Then `./art final`.
- **Watch every cut once with sound.** QC so far is on stills.
- **Upload renders to the shared Drive**, then get PM pre-approval before YouTube.
- **Viewer fix PR to `Medhavy/bio-art`.** Not opened.
- **Real structures for named drugs** (RDKit / PubChem). Not started.
- **Read the 13 Dec "audit tool" commit** in `Medhavy/bio-art` in full.

## Next

RDKit / PubChem structures for the named-drug figures, so the reel's "a named drug needs
its real structure" advice has a worked example.
