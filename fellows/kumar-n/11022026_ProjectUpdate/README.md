# Week of Nov 2: Ensembles for Monitoring

A one-week update on §5.2, *Ensemble Approaches for Monitoring Robustness*, of the ML-for-SERS review paper.

## About

Section 5.2 makes three claims, and this week showed they rest on three different kinds of evidence. Temporal averaging now states what its window trade-off depends on: how fast a response is needed and how noisy the sensor is. The ensemble claim is backed by analogy: in Xi et al.'s multi-modal array, single-channel models had 20–40% more error than the fused model, but that is fusion, not disagreement between separate models, and combining sources helps only when they fail independently. Autoencoder anomaly detection is still unvalidated for SERS; the closest precedent is a 2020 study on sewer sensor data.

| | |
|---|---|
| **Video** | `11022026_ProjectUpdate.mp4` |
| **Toolkit slug** | `week-2026-11-02` |
| **Length** | 1:43 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Merhaba, Liam |
| **Series** | Weekly paper updates (from Oct 26, 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/review what changed in section 5.2 this week?` with a three-line outline |
| B01 | BLUF | Remotion | "Adding / models / always / helps." → *always* retyped as *sometimes* |
| B02 | The window trade-off | Manim | Raw signal → short- and long-window averages with call-out boxes (illustrative) |
| B03 | Fail differently | Manim | Fused vs single-channel MAE bars (+30 / +20 / +40%); fusion ≠ disagreement |
| B04 | Flag the unknown | Manim | A novel contaminant forced into a known class by a classifier; an autoencoder's error meter flags it (schematic) |
| B05 | Verdict | Remotion | "Three claims, three kinds of evidence" + six lines |
| B06 | Handoff | Remotion | `/check do my models fail independently?` |
| B07 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Xi, Z., Nicolas, R., & Wei, J. (2025). An edge-deployable multi-modal nano-sensor array coupled with deep learning for real-time, multi-pollutant water quality monitoring. *Water* 17(14), 2065. doi:10.3390/w17142065
2. Russo, S., Disch, A., Blumensaat, F., & Villez, K. (2020). Anomaly detection using deep autoencoders for in-situ wastewater systems monitoring data. arXiv:2002.03843 (presented at Watermatex 2019) — *conference paper / preprint*

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- **Fusion, not disagreement.** Xi et al. test one jointly trained fused model, not disagreement between separate models, so the video presents it as evidence by analogy.
- The 20–40% figures are Xi et al.'s single-modal MAE increases (+30% Pb²⁺, +20% atrazine via SERS, +40% nanoplastics); the bars are proportional to them.
- Russo et al.'s autoencoder flagged *some* anomalies the expert had not labeled; the result was not quantified, and the data are multivariate process data, not spectra.
- B02 is illustrative; B04 is schematic.

## Open items for the paper

These are fixes to the **paper**, surfaced while fact-checking the video. Details are in `FACTCHECK.md`.

- [ ] Add a citation for the wastewater autoencoder precedent (Russo et al., 2020); the revised §5.2 describes it without citing it.
- [ ] Soften "direct, quantified evidence" (Xi et al.) to "analogous evidence".
- [ ] Soften "successfully flagged anomalies a domain expert had missed" to "flagged some anomalies the expert had not labeled", noting it was not quantified.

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
R=examples/_test/week-2026-11-02

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_WindowTradeoff B03_FailDifferently B04_FlagUnknown; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/week-2026-11-02.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
