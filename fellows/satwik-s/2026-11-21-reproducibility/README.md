# Weekly Research Report: Making It Reproducible (Run Manifest + Determinism)

**Fellow:** Satwik Reddy Sripathi
**Week ending:** November 21, 2026
**Research project:** Personalized, Project-Driven Reading Roadmaps (CaNCURE)
**Research sources:** `sources/` - `weekly_report_2026-11-21.md`, `reproducibility.md`, `reproducibility_report.md`, `reproducibility_report.json`, and `run_manifest.json` (a real per-run manifest). Every on-screen claim traces to these.
**Source status:** The determinism result is **measured and reproducible** (`scripts/check_reproducibility.py`): two full runs hashed and compared. The embedder swap is **demonstrated as a config-only change**; the intended biomedical model is **not run here** (weights unavailable offline), so its ranking effect is stated as a prediction, not a result. This makes **no learning-outcome claim**.

A methods paper has to replicate. For this system that means three things: a reader can see exactly what produced
a roadmap, the same inputs give the same output, and the embedding model can be changed without editing code. So
this week -

**I made the pipeline self-describing and proved it is deterministic: every run writes a manifest (embedder, input
hashes, config, versions, commit), two runs on the same inputs are byte-identical, and swapping the embedder is a
single config value the manifest records.**

The final beat sheet contains **10 beats**. The complete video is generated locally with the free Brutalist
toolkit, delivered as a **4K 16:9 master**, reviewed end to end (including a PROOF skeptical-explainer pass).

## What was done this week

- **Added a per-run manifest** (`RunManifest` in `schemas.py`, written by `scripts/generate_roadmap.py`):
  embedder identity, SHA-256 of every input (sections, metadata, graph, project), scoring config, package
  versions, git commit. Content-based, order-stable hashing.
- **Added a determinism check** (`scripts/check_reproducibility.py`): run Stage 4 twice, compare the hash of every
  output. **Result: byte-identical** across all four artifacts; input hashes match.
- **Demonstrated the embedder swap** is config-only: same code and inputs under a different embedder changed the
  selected set (**Jaccard 0.722**), with the manifest recording which model produced each run.
- **Grounded** it in computational-reproducibility practice and wrote it up for the paper
  (`docs/reproducibility.md`).

## How this connects to the series

This is the reproducibility episode of the **pipeline component series** (`docs/pipeline_work_plan.md`): build the
textbook model, read the student, select, **make it reproducible (this week)**, prove it personalizes. It turns
the earlier measured results into claims a reader can rerun and verify.

---

<!-- BEGIN BRUTALIST REBUILD GUIDE -->

## Central question

> How do you make a research pipeline replicable - so a reader can see exactly what produced a result, rerun it
> and get the same thing, and swap the drift-prone model without touching the code?

The answer: a per-run manifest (embedder, input hashes, config, versions, commit), a determinism check that two
runs are byte-identical, and an embedding model behind one interface so swapping it is a config value the manifest
records.

## Main ideas presented (10 beats)

1. **The challenge (hook).** A methods paper has to replicate. Can someone else see what produced this roadmap,
   and get the same one back?
2. **The three requirements (framework-first).** See what produced it (a manifest), get the same output (
   determinism), change the model without editing code (a config-only swap).
3. **The manifest.** Every run writes `run_manifest.json`: embedder identity, the SHA-256 of each input, the
   scoring config, the package versions, the commit. Content-based hashing, so "same inputs" is verifiable.
4. **Why content hashes.** A path can point at changed data; a hash cannot. Any edit to an input changes its
   hash, so the manifest proves two roadmaps share the same textbook model or pinpoints what changed.
5. **Determinism (the result).** Run Stage 4 twice on the same inputs: **byte-identical** across all four outputs.
   Same inputs in, same roadmap out.
6. **The embedder is the drift risk.** Models update, and a new model silently changes every embedding. So it
   sits behind one interface.
7. **The swap is a config value.** Same code and inputs under a different embedder: the run completes, the
   manifest records which model, and the selected set changes (**Jaccard 0.722**).
8. **The manifest closes the loop.** It is what tells you which model produced which run, so a changed result is
   explained, not mysterious.
9. **The honest boundary.** The biomedical model swap is code-complete and config-only, but not run here (weights
   offline), so its effect is predicted; determinism is shown on one project; the model is pinned by name and
   library version, not yet by a revision hash. No learning-outcome claim.
10. **Verdict / CTA.** Reproducible means self-describing, deterministic, and swap-by-config - and the way to
    earn that word is to rerun your own result and hash it.

## Current implementation boundary

- **Determinism measured** (two runs hashed and compared, byte-identical).
- The **embedder swap is demonstrated as config-only**; the biomedical model is not run here (offline).
- Model pinned by name + library version (revision hash is future work).
- **No learning-outcome claim.**

## The reusable framework

1. **Make every run self-describing** - a manifest of inputs (by hash), config, versions, and commit, not notes.
2. **Verify determinism by rerunning and hashing**, do not assume it.
3. **Hash inputs by content, not path**, so "same inputs" is checkable.
4. **Put the drift-prone component behind one interface** so swapping it is config, and record which one ran.

## Research grounding

Computational-reproducibility practice: record the environment (library versions), the exact inputs by content
hash, the configuration, and the code version - the artifact-evaluation checklist adapted to one pipeline.
Content-addressable hashing pins provenance; the single-interface (dependency-inversion) pattern makes the
embedder a configuration choice the manifest records. Citations in `sources/reproducibility.md`.

## Research prompt

> Research the "Making It Reproducible" explainer. Begin with `sources/weekly_report_2026-11-21.md`,
> `reproducibility.md`, `reproducibility_report.json`, and `run_manifest.json`. Identify: the three requirements;
> the manifest contents; the byte-identical determinism result across four artifacts; the config-only embedder
> swap with Jaccard 0.722; the honest boundary (biomedical model not run offline). Return a claim table with exact
> source lines. Do not invent numbers. Never present the biomedical swap as measured, and never claim a learning
> gain.

## Fact-check prompt

> Audit `beat_sheet.json` beat by beat against `sources/`. For each claim: beat ID, claim, verdict
> (SUPPORTED / QUALIFY / UNSUPPORTED / OUTDATED), evidence, source, correction. Attend to: byte-identical across
> four outputs; input hashes match; manifest contents; Jaccard 0.722 on the swap; biomedical model not run
> offline; determinism shown on one project; no learning claim.

## Typical commands

```bash
PYTHONUTF8=1 ".venv/Scripts/python.exe" runtime/scripts/generate_audio_kokoro.py "/abs/path/to/making-it-reproducible"
TMPDIR=d:/_remotion_tmp TEMP=d:/_remotion_tmp TMP=d:/_remotion_tmp \
  PYTHONUTF8=1 ART_REMOTION_SCALE=2 ART_REMOTION_CONCURRENCY=2 \
  python runtime/scripts/remotion_scenes.py "/abs/path/to/making-it-reproducible"
```

## Beat-sheet and visual rules

- `beat_sheet.json` is the source of truth; audio duration is the clock.
- Show the three requirements before any result.
- B05 is the determinism result (two runs, identical hash); B07 is the embedder-swap point; each claim beat holds
  its figure >=2s.
- **CRIMSON = drift / the swap changes output, TEAL = determinism / identical hash, SLATE = the manifest fields,
  GOLD = the byte-identical finding, SAGE = content hashing.**
- Never present the biomedical swap as measured; never claim a learning gain.

## Voice and narration

Kokoro `af_bella` ("Bella"); register pragmatist / skeptical-explainer; greeting "Hello, fellows"; sign-off
"This is Satwik for Humanitarians AI."

## Useful project files

- `sources/` - frozen story source (weekly report, the writeup, the reproducibility report md+json, a real
  `run_manifest.json`)
- `output/making-it-reproducible/` (to be produced) - PREMISE, SOURCES, NARRATION-GATE-P, PEDAGOGY, VISUAL-PLAN,
  beat_sheet.json
- final `.mp4` - the 4K 16:9 master

## Build result for this report

- **Built.** `output/making-it-reproducible/week17_making-it-reproducible_nov21.mp4` — **4K 16:9** (3840×2160),
  **4:11** (video stream 251.00 s), 30 fps, AAC 192 kbps, volumedetect mean **-21.2 dB**.
- **10 beats, all present and 4K**, each clip extended to its measured narration (via `remotion_scenes.py`):
  B00 29.6 s · B01 24.3 s · B02 24.6 s · B03 23.7 s · B04 23.3 s · B05 23.6 s · B06 30.4 s · B07 20.2 s ·
  B08 37.2 s · B09 14.1 s.
- **PROOF gate:** PEDAGOGY `VERDICT: PASS`; GATE P passed; `FACT-CHECK.md` `VERDICT: PASS` with 1 clarification —
  the demonstrated config-only swap is `sentence_transformer → hashing` (Jaccard 0.722); the biomedical model is
  kept separate and marked not-run/predicted (B08), so nothing implies it was measured.
- **Numbers verified on the rendered master:** manifest fields incl. git_commit 988d4c3 (B02); determinism
  byte-identical across md/json/csv/exclusions (B04); config-only swap Jaccard 0.722, 93→93 selected (B06).
- **QC:** `output/making-it-reproducible/_qc/REPORT.md` (per-beat frames + specs) — **PASS**.
- Video content is pure research progress; the explainer email to Prof. Nik is the separate deliverable
  (`output/making-it-reproducible/email_week17_making_it_reproducible.md`).

## Current limitations

- the biomedical embedder swap is code-complete and config-only but not run here (weights unavailable offline);
- determinism is shown on one project (the property is project-independent);
- the model is pinned by name + library version, not yet by a Hugging Face revision hash;
- **no learning-outcome claim.**


## Publication note

The final MP4 is shared separately with the Humanitarians AI publishing team. A successful local build is not
itself permission to publish.

<!-- END BRUTALIST REBUILD GUIDE -->
