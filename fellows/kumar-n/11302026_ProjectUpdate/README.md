# Week of Nov 30: Feedback and a Fork

Feedback on the Paper 2 submission draft, and the decision it raises.

## About

The submission draft went to Prof. Brown, and his feedback came back this week. The next step is a decision, not submission. Machine learning for SERS is already a well-reviewed field, so the paper has to say what it adds; its most distinctive idea is the leakage-focused evidence-tier framework, but applied to a small, hand-picked set of studies it is still an opinion, not a finding. The feedback lays out two paths: a sharper narrative review positioned against earlier reviews, or a systematic audit of a random sample of published studies, coded by two people, as a research article. One fix is done; the rest wait on the meeting.

| | |
|---|---|
| **Video** | `11302026_ProjectUpdate.mp4` |
| **Toolkit slug** | `week-2026-11-30` |
| **Length** | 1:29 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Ahoj, Liam |
| **Series** | Weekly paper updates (from Oct 26, 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/review what happened this week?` with a three-line outline |
| B01 | BLUF | Remotion | "Draft / finished. / Now: / submit." → *submit* retyped as *decide* |
| B02 | A crowded field | Manim | Generic prior-review cards around "This review"; distinctive idea vs hand-picked evidence (schematic) |
| B03 | The fork | Manim | The next version branches: narrative review vs systematic audit (schematic) |
| B04 | The fix list | Manim | Eight fix categories: one done, seven pending; "the rest wait on the meeting" |
| B05 | Verdict | Remotion | "A fork, not a finish line" + six lines |
| B06 | Handoff | Remotion | `/check what does my paper add that existing reviews don't?` |
| B07 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Written feedback from Prof. Brown on the submission draft (internal, unpublished).
2. Author's statement of this week's work (internal).

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- **Kept general by design.** The reel names no target journals and no specific prior reviews, and describes the feedback in broad categories only.
- The fix list is generalised: corresponding-author email (done); contributions and competing interests, positioning paragraph, tier-assignment rule, preprocessing-table framing, two leakage gaps, monitoring-section scope, and stronger evidence in one subsection (pending).
- B02 and B03 are schematic.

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
R=examples/_test/week-2026-11-30

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_CrowdedField B03_TheFork B04_FixList; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/week-2026-11-30.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
