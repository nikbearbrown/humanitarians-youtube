# Week of Nov 9: Where the Evidence Stands

A one-week update on §5.3, *Current State and Evidence Gaps*, of the ML-for-SERS review paper.

## About

Section 5.3 is the monitoring section's bottom line: what is supported and what is not yet validated. This week the evidence gap narrowed, but only at one end. Xi et al.'s multi-modal array joins the supported list, tagged as multi-modal rather than SERS-only, and two not-yet items gain qualifiers. The only filled corner is hours-to-days in a multi-modal system (72 h in the lab, 24 h in a river); weeks of SERS-only monitoring remain essentially unaddressed, and the field run was in a river, not wastewater.

| | |
|---|---|
| **Video** | `11092026_ProjectUpdate.mp4` |
| **Toolkit slug** | `week-2026-11-09` |
| **Length** | 1:16 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Konnichiwa, Liam |
| **Series** | Weekly paper updates (from Oct 26, 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/review what changed in section 5.3 this week?` with a three-line outline |
| B01 | BLUF | Remotion | "The / evidence / gap: / unchanged." → *unchanged* retyped as *narrowed* |
| B02 | Two lists | Manim | Supported vs not-yet columns; Xi et al. added with a multi-modal tag; two gaps qualified |
| B03 | Where it moved | Manim | 2×2 grid (timescale × sensor type): hours × multi-modal fills; weeks × SERS-only stays open (schematic) |
| B04 | Verdict | Remotion | "Narrowed at one end, open at the other" + six lines |
| B05 | Handoff | Remotion | `/check which list does my system belong on?` |
| B06 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Xi, Z., Nicolas, R., & Wei, J. (2025). An edge-deployable multi-modal nano-sensor array coupled with deep learning for real-time, multi-pollutant water quality monitoring. *Water* 17(14), 2065. doi:10.3390/w17142065

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- **Correction carried in the video.** The revised §5.3 says Xi et al. "quantified short-term drift under real continuous operation." The drift was quantified in a 72-hour **laboratory** flow-through test; the field deployment was a separate 24-hour river run. The video labels the two tests separately.
- The field site was a mixed urban–agricultural river, not a wastewater system.
- B03's grid is schematic.

## Open items for the paper

These are fixes to the **paper**, surfaced while fact-checking the video. Details are in `FACTCHECK.md`.

- [ ] Reword the new "supported" entry: short-term drift quantified in a 72-hour laboratory flow-through test and a separate 24-hour field deployment.
- [ ] Consider noting that Xi et al.'s field run was in a river, so continuous monitoring in real wastewater remains fully open.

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
R=examples/_test/week-2026-11-09

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_TwoLists B03_WhereItMoved; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/week-2026-11-09.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
