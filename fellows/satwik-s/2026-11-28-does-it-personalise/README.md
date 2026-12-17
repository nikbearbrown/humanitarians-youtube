# Weekly Research Report: Does It Personalize? (Measured at Scale)

**Fellow:** Satwik Reddy Sripathi
**Week ending:** November 28, 2026
**Research project:** Personalized, Project-Driven Reading Roadmaps (CaNCURE)
**Research sources:** `sources/` - `weekly_report_2026-11-28.md`, `personalization_at_scale.md`, `personalization_matrix.md`, `personalization_matrix.json`, `personalization_matrix.png`. Every on-screen number traces to these.
**Source status:** The result is **measured and reproducible** (`scripts/personalization_matrix.py`) across a suite of twelve projects. These are **matcher-level selections** (sequencing is out of scope here), on **faculty-review draft** metadata parsed by the **offline rule-based** backend, with the general-domain `all-MiniLM-L6-v2`. The twelve projects are author-written to span the domain, **not real student submissions**. This makes **no learning-outcome claim**.

The headline promise of the whole system is personalization: two different projects should get visibly different
roadmaps. Until now that rested on a single pair. So this week -

**I scaled it to twelve projects and measured the overlap as a distribution: the project-specific reading sets
overlap on average only about 8% (Jaccard), with fully disjoint pairs, and the overlaps that do remain track real
similarity between projects. The system personalizes, and the number proves it is not one lucky example.**

The final beat sheet contains **10 beats**. The complete video is generated locally with the free Brutalist
toolkit, delivered as a **4K 16:9 master**, reviewed end to end (including a PROOF skeptical-explainer pass).

## What was done this week

- **Built a twelve-project suite** spanning distinct platforms (lipid nanoparticles, gold nanorods, dendrimers,
  micelles, quantum dots, iron oxide, viral-vector CRISPR, antibody-drug conjugates, CAR-T) and diseases.
- **Built the personalization matrix** (`scripts/personalization_matrix.py`): run the real matcher for each
  project, compute the pairwise Jaccard overlap of their focus sets (core platform + supporting method) and full
  matched sets. Section embeddings are cached so the numbers equal a direct run.
- **Measured.** Focus-set mean pairwise Jaccard **0.083** (range 0.0 to 0.417); most similar CAR-T vs gold-nanorod
  melanoma (0.417, both immunotherapy); least similar CAR-T vs photothermal (0.0); full matched-set mean Jaccard
  **0.088**.
- **Grounded** it in the diversity/overlap measures used for personalization and wrote it up for the paper
  (`docs/personalization_at_scale.md`).

## How this connects to the series

This is the final episode of the **pipeline component series** (`docs/pipeline_work_plan.md`): build the textbook
model, read the student, select, make it reproducible, **prove it personalizes (this week)**. It closes the loop:
the system does not just select and sequence, it demonstrably does so differently for different projects.

---

<!-- BEGIN BRUTALIST REBUILD GUIDE -->

## Central question

> The system is supposed to personalize. Across many projects, do the project-specific reading sets actually
> differ - or does everything converge on one default list?

The answer: across twelve projects the project-specific reading overlaps on average only 8% (Jaccard), with fully
disjoint pairs and a maximum of 42% between two genuinely related projects. The roadmaps are personalized, and the
overlaps that remain track real project similarity.

## Main ideas presented (10 beats)

1. **The challenge (hook).** "It personalizes" is easy to say on one example. Does it hold across a dozen
   projects, or do they all collapse to the same list?
2. **The setup (framework-first).** Twelve projects across distinct platforms and diseases; for each, the matcher
   selects a reading set; measure the pairwise overlap of the project-specific focus (core platform + supporting
   method) with Jaccard.
3. **Why a distribution, not a pair.** One pair is a demo; the mean and range over all 66 pairs is evidence.
4. **The headline number.** Mean focus-set Jaccard **0.083**: two projects share about 8% of their project-
   specific reading. (The figure: a dark off-diagonal heatmap.)
5. **Fully disjoint pairs exist.** CAR-T vs photothermal: 0.0 overlap. Unrelated projects share nothing specific.
6. **Even the most alike pair agrees on under half.** CAR-T vs gold-nanorod melanoma: 0.417, and that is correct -
   both are immunotherapy projects that genuinely share methods.
7. **The overlaps track real similarity.** The highest-overlap pair shares actual methods; the lowest are
   substantively unrelated. Personalization follows the projects, not noise.
8. **Focus size varies by project.** 8 to 28 sections, driven by how much of the book is about that platform -
   the system sizes the reading to the project.
9. **The honest boundary.** Matcher-level (sequencing out of scope); offline rule-based parsing; draft metadata;
   general embedder; author-written projects, not student submissions; no learning-outcome claim.
10. **Verdict / CTA.** It personalizes, measured: 8% average overlap across twelve projects - and the way to prove
    personalization is to measure the overlap distribution, not to show one nice pair.

## Current implementation boundary

- **Measured and reproducible** across twelve projects; section embeddings cached (numbers equal a direct run).
- **Matcher-level** selections (sequencing out of scope).
- Offline rule-based parsing; faculty-review draft metadata; general-domain embedder.
- Author-written projects, not student submissions. **No learning-outcome claim.**

## The reusable framework

1. **Measure personalization as overlap across many inputs**, not as a single contrasting pair.
2. **Report the distribution** (mean, range, the extreme pairs), so the claim is evidence, not anecdote.
3. **Check that the remaining overlaps are the right ones** - personalization should track real similarity, not
   be uniformly zero.
4. **Hold the comparison at one stage** so the number means what you say it means.

## Research grounding

Low pairwise set overlap (Jaccard) across distinct inputs is the standard measurable signature of a system that
adapts to each input rather than returning a fixed list; reporting the full distribution over pairs is what turns
a demonstration into evidence. Citations in `sources/personalization_at_scale.md`.

## Research prompt

> Research the "Does It Personalize" explainer. Begin with `sources/weekly_report_2026-11-28.md`,
> `personalization_at_scale.md`, `personalization_matrix.json`, and `personalization_matrix.png`. Identify: the
> twelve-project suite; focus vs full sets; mean focus Jaccard 0.083 (range 0.0 to 0.417); most similar CAR-T vs
> gold-nanorod melanoma 0.417; least similar CAR-T vs photothermal 0.0; full mean 0.088. Return a claim table with
> exact source lines. Do not invent numbers. Never present these as student data, and never claim a learning gain.

## Fact-check prompt

> Audit `beat_sheet.json` beat by beat against `sources/`. For each claim: beat ID, claim, verdict
> (SUPPORTED / QUALIFY / UNSUPPORTED / OUTDATED), evidence, source, correction. Attend to: 12 projects; mean focus
> Jaccard 0.083; range 0.0 to 0.417; CAR-T vs photothermal 0.0; CAR-T vs gold-nanorod melanoma 0.417; full mean
> 0.088; matcher-level; author-written projects; no learning claim.

## Typical commands

```bash
PYTHONUTF8=1 ".venv/Scripts/python.exe" runtime/scripts/generate_audio_kokoro.py "/abs/path/to/does-it-personalize"
TMPDIR=d:/_remotion_tmp TEMP=d:/_remotion_tmp TMP=d:/_remotion_tmp \
  PYTHONUTF8=1 ART_REMOTION_SCALE=2 ART_REMOTION_CONCURRENCY=2 \
  python runtime/scripts/remotion_scenes.py "/abs/path/to/does-it-personalize"
```

## Beat-sheet and visual rules

- `beat_sheet.json` is the source of truth; audio duration is the clock.
- Show the setup (twelve projects, focus-set Jaccard) before any number.
- B04 is the heatmap (dark off-diagonal = low overlap); B05/B06 are the extreme pairs; each claim beat holds its
  figure >=2s.
- **CRIMSON = high overlap / the most-similar pair, TEAL = low overlap / personalization, SLATE = project sizes,
  GOLD = the 8% mean finding, SAGE = the overlaps track real similarity.**
- Never present the projects as student data; never claim a learning gain.

## Voice and narration

Kokoro `af_bella` ("Bella"); register pragmatist / skeptical-explainer; greeting "Hello, fellows"; sign-off
"This is Satwik for Humanitarians AI."

## Useful project files

- `sources/` - frozen story source (weekly report, the writeup, the matrix md+json, the heatmap figure)
- `output/does-it-personalize/` (to be produced) - PREMISE, SOURCES, NARRATION-GATE-P, PEDAGOGY, VISUAL-PLAN,
  beat_sheet.json
- final `.mp4` - the 4K 16:9 master

## Build result for this report

- **Built.** `output/does-it-personalize/week18_does-it-personalize_nov28.mp4` — **4K 16:9** (3840×2160),
  **4:16** (video stream 256.07 s), 30 fps, AAC 192 kbps, volumedetect mean **-21.3 dB**.
- **10 beats, all present and 4K**, each clip extended to its measured narration (via `remotion_scenes.py`):
  B00 25.5 s · B01 28.9 s · B02 26.1 s · B03 23.7 s · B04 24.4 s · B05 28.5 s · B06 24.1 s · B07 23.9 s ·
  B08 34.7 s · B09 16.4 s.
- **PROOF gate:** PEDAGOGY `VERDICT: PASS`; GATE P passed; `FACT-CHECK.md` `VERDICT: PASS` — every on-screen
  figure traces to `personalization_report.json`.
- **Numbers verified on the rendered master:** 12 projects / 66 pairs (B01–B02); 12×12 Jaccard heatmap with mean
  off-diagonal **0.083**, max cell **0.42** (CAR-T↔Au-nanorod), **0.31** (dendrimer↔micelle) (B03); min pair
  **0.0** CAR-T leukemia · photothermal (B04); max pair **0.417** CAR-T · gold-nanorod melanoma (B05); tracking
  pairs 0.417 / 0.308 / 0.0 / 0.0 (B06); focus sizes **8–28** (B07).
- **QC:** `output/does-it-personalize/_qc/REPORT.md` (per-beat frames + specs) — **PASS** (two minor cosmetic
  overlaps noted on B03/B05, both fully legible).
- Video content is pure research progress; the explainer email to Prof. Nik is the separate deliverable
  (`output/does-it-personalize/email_week18_does_it_personalize.md`).

## Current limitations

- matcher-level selections (sequencing out of scope);
- offline rule-based parsing and faculty-review draft metadata;
- general-domain embedder;
- twelve author-written projects, not real student submissions;
- **no learning-outcome claim.**


## Publication note

The final MP4 is shared separately with the Humanitarians AI publishing team. A successful local build is not
itself permission to publish.

<!-- END BRUTALIST REBUILD GUIDE -->
