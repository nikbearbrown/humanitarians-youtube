# Week of Nov 16: The Conclusion

A one-week update on §6, the *Conclusion*, of the ML-for-SERS review paper.

## About

The old conclusion listed two gaps. The new one asks a sharper question and answers it: the obstacle to deploying machine learning for SERS is the evidence, not the choice of algorithm. Classical methods stay competitive at typical sample sizes, controlled benchmarks show no general advantage for transformers, monitoring has been shown only over short timescales in multi-modal systems, and most studies sit at Tier 3, with none in this review at Tier 1. The conclusion closes with six practices, most of which need no new methods, and points out that the work needed to reach higher tiers is routine laboratory practice.

| | |
|---|---|
| **Video** | `11162026_ProjectUpdate.mp4` |
| **Toolkit slug** | `week-2026-11-16` |
| **Length** | 1:40 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Annyeong, Liam |
| **Series** | Weekly paper updates (from Oct 26, 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/review what changed in the conclusion this week?` with a three-line outline |
| B01 | BLUF | Remotion | "The / problem: / the / algorithm." → *algorithm* retyped as *evidence* |
| B02 | The answer | Manim | A balance tips from algorithm to evidence (§3, §4, §5); tier pyramid: Tier 3 most, Tier 1 none in this review (schematic) |
| B03 | Six practices | Manim | Six practice cards tick in; "most need no new methods" |
| B04 | Who closes the gap | Manim | Four routine lab practices feed the upper tiers (schematic) |
| B05 | Verdict | Remotion | "Evidence, not algorithms" + six lines |
| B06 | Handoff | Remotion | `/check which validation tier is my result?` |
| B07 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Original and revised §6 of Paper 2 (author drafts, internal).
2. Revised Paper 2 body, §2.5–2.6, §3.3–3.4, §4.2, §4.5–4.6 and §5.1–5.3, whose underlying sources were checked in earlier reels in this series (including Xi et al. 2025 and Sineesh & Kamsali 2026).

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- No change log was supplied; changes were inferred from the two drafts and approved by the author.
- The transformer benchmark (Sineesh & Kamsali) is on general Raman data, not SERS, as §6 itself notes.
- "None in this review met Tier 1" is scoped to the studies the review searched.
- B02 and B04 are schematic.

## Open items for the paper

These are fixes to the **paper**, surfaced while fact-checking the video. Details are in `FACTCHECK.md`.

- [ ] Remove "and under genuine distribution shift" from §6 ¶1; it conflicts with §4.6's findings.
- [ ] Confirm the "Section 2.7" cross-reference in §6 ¶2.
- [ ] Remove the stray page number "27" in ¶1 and add the missing final period.

> **Update (Nov 23 review):** §2.7 now exists, and the distribution-shift statement is now sourced. See the Nov 23 folder.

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
R=examples/_test/week-2026-11-16

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_TheAnswer B03_SixPractices B04_WhoCloses; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/week-2026-11-16.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
