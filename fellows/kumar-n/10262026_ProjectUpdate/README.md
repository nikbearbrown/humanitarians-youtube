# Week of Oct 26: Continuous Monitoring

A one-week update on §5.1, *What Changes in Continuous Operation*, of the ML-for-SERS review paper.

## About

Section 5.1 makes three recommendations for SERS models that run nonstop. This week each one was checked. Temporal models (CNN-LSTMs) now come with their reasoning: memory is what separates a real contamination event from a one-off noise spike. The drift and edge-computing advice are now backed by a real system, Xi, Nicolas & Wei's multi-modal sensor array, which includes a SERS channel, with honest limits: drift was measured over 72 hours in the lab, the field run lasted 24 hours, and SERS was one sensor among three.

| | |
|---|---|
| **Video** | `10262026_ProjectUpdate.mp4` |
| **Toolkit slug** | `week-2026-10-26` |
| **Length** | 1:39 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Hej, Liam |
| **Series** | Weekly paper updates (from Oct 26, 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/review what changed in section 5.1 this week?` with a three-line outline |
| B01 | BLUF | Remotion | "SERS / drift / is / unmeasured." → *unmeasured* retyped as *measured* |
| B02 | Why monitoring needs memory | Manim | Noise spike vs sustained rise; only the temporal model keeps the trend (illustrative) |
| B03 | Drift: now measured | Manim | 72 h lab (SERS < 1.6%) → 24 h river → weeks untested (not to scale) |
| B04 | Process at the edge | Manim | 1,440 spectra/day → edge computer (31 ms, < 12 W) → alerts only |
| B05 | Verdict | Remotion | "Measured for days, not yet for weeks" + six lines |
| B06 | Handoff | Remotion | `/check how long has my sensor been validated for?` |
| B07 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Xi, Z., Nicolas, R., & Wei, J. (2025). An edge-deployable multi-modal nano-sensor array coupled with deep learning for real-time, multi-pollutant water quality monitoring. *Water* 17(14), 2065. doi:10.3390/w17142065

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- **Lab vs field drift.** The 72 h drift result (SERS < 1.6%, within ISO 15839) is from a laboratory flow-through test with standard buffers. The river deployment was a separate 24 h run. The video keeps the two apart.
- The "10% field-sensor tolerance" in the paper draft comes from a matrix-interference test, not the drift test, so it isn't used.
- B02's time series are illustrative; B03's timeline is not to scale.

## Open items for the paper

These are fixes to the **paper**, surfaced while fact-checking the video. Details are in `FACTCHECK.md`.

- [ ] Reword §5.1's drift paragraph: 72 h lab test (SERS < 1.6%, ISO 15839) plus a separate 24 h field deployment, not "drift under real field conditions."
- [ ] Distinguish the lab (72 h) and field (24 h) validation windows.
- [ ] Optional: note Xi et al.'s random sliding-window split (likely Tier 3 under §3.4).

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
R=examples/_test/week-2026-10-26

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_NeedsMemory B03_DriftMeasured B04_EdgeProcess; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/week-2026-10-26.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
