# Week of Nov 23: Ready for Review

A whole-paper review of the ML-for-SERS paper, and its move from Google Docs to a LaTeX/Overleaf submission draft.

## About

With every section rewritten, this week the whole paper was reviewed as one document, for four reasons: accuracy, consistency, readability and completeness. The core argument held: validation, not algorithms, is the bottleneck. Citations were checked against what their sources actually say, and four were corrected. The evidence tiers were applied evenly, with explicit sample-size thresholds, so a 66,000-spectrum study that was mostly augmented now sits at Tier 3. The paper then moved from Google Docs, with placeholder citation codes, to Overleaf: 61 numbered references, a title page, numbered sections, three tables and linked cross-references. That version went to Prof. Brown.

| | |
|---|---|
| **Video** | `11232026_ProjectUpdate.mp4` |
| **Toolkit slug** | `week-2026-11-23` |
| **Length** | 1:56 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Sawubona, Liam |
| **Series** | Weekly paper updates (from Oct 26, 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/review what changed in the full draft this week?` with a three-line outline |
| B01 | BLUF | Remotion | "The / core / argument / changed." → *changed* retyped as *held* |
| B02 | Four reasons | Manim | Accuracy / Consistency / Readability / Completeness cards |
| B03 | Where the source disagreed | Manim | Four "draft said → source says" rows |
| B04 | Tiers, applied evenly | Manim | A 66,000-spectrum bar shrinks to Tier 3; one study near Tier 2; thresholds ≥ 100 / ≥ 200 per class (schematic) |
| B05 | Docs to Overleaf | Manim | Google Docs page with placeholder codes → LaTeX page with a ticked checklist (schematic) |
| B06 | Verdict | Remotion | "Same argument, submission-ready" + six lines |
| B07 | Handoff | Remotion | `/check does each citation say what I say it says?` |
| B08 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Initial (Google Docs) and final (LaTeX/Overleaf) drafts of Paper 2, and the author's whole-paper change log (internal).
2. Russo, S., Disch, A., Blumensaat, F., & Villez, K. (2020). Anomaly detection using deep autoencoders for in-situ wastewater systems monitoring data. arXiv:2002.03843 (presented at Watermatex 2019) — *conference paper / preprint*
3. Collins, G. S., Ogundimu, E. O., & Altman, D. G. (2016). Sample size considerations for the external validation of a multivariable prognostic model. *Statistics in Medicine* 35, 214–226 (basis for the adapted tier thresholds)

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- The citation corrections in B03 come from the author's reference audit; the Russo et al. correction (a hypothesis, not a finding) was re-checked against the source.
- The Tier 2 (≥ 100) and Tier 1 (≥ 200) independent-samples-per-class thresholds are adapted from Collins et al.; the paper states the adaptation explicitly.
- Draft formats were verified from the PDFs: Google Docs renderer for the initial draft, pdfTeX with hyperref for the final.
- B04 and B05 are schematic.

## Open items for the paper

These are fixes to the **paper**, surfaced while fact-checking the video. Details are in `FACTCHECK.md`.

- [ ] §5.1 (Xi et al.) still reads as if the 72-hour drift result came from the field; reword to a 72-hour laboratory flow-through test plus a separate 24-hour River Cherwell deployment.

Resolved since earlier weeks: §2.7 now exists; the deep-learning distribution-shift statement is now sourced; Russo et al. is now framed as a hypothesis.

## Files

| File | What it is |
|------|------------|
| `beat_sheet.json` | Beat-by-beat script: narration, components, props, and stamped audio durations |
| `scenes.py` | Manim scenes for the body beats |
| `FACTCHECK.md` | Every narrated or on-screen claim, its source, and a verdict |
| `FRICTIONAL.md` | Dated process log for this piece of work |
| `PROMPTS.md` | Narration, on-screen prompts, and how AI was used to make the reel |

## Build

Requires the `brutalist.art` toolkit (Kokoro TTS + Remotion + Manim). From the toolkit root:

```bash
R=examples/_test/week-2026-11-23

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_FourReasons B03_SourceDisagreed B04_TiersEven B05_DocsToOverleaf; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/week-2026-11-23.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
