# Research Poster Evaluation Results and Project Handover — Akshit

**Project:** MEDAS 2.0 (Medical Emergency Diagnostic Advising System) · **Video type:** final progress update (Oct 31, 2026 - Nov 11, 2026)
**Skill:** ai-explainer · **Voice:** Kokoro `am_onyx` (AI narrator, chosen by Akshit) · **Duration:** 3:23 (14 beats) · **Aspect:** 16:9
**Destination:** `fellows/akshit-j/2026-11-11-research-poster-and-handover/`
**Hours:** [HOURS.md](HOURS.md) (37.5 hrs; last day Wednesday, Nov 11)

## Engineering accomplishments

### Week of Oct 31 – Nov 6

#### 1. Evaluation results section of the team research poster
The research poster on the Diagnostic Lookup Table is a **team effort**. My contribution is the **evaluation results section**, which turns the Oct 17 – Oct 30 evaluation into one message:
- **420 clinical test cases** and **over 2,700 reviewed diagnosis-term mappings**.
- Roughly **30–45% of clinically correct diagnoses become incorrect after ICD-11 mapping**.
- The errors fall into **three patterns**: semantic collapse, cross-system mapping errors and loss of diagnostic granularity.
- So terminology validation should be its **own layer**, reported separately from diagnosis accuracy.

#### 2. Two to three rounds of refinement
The first draft tried to show every result. The revisions made the difference between diagnosis accuracy and code accuracy clearer, rechecked every number against the evaluation data, and cut the wording to poster length for an audience of clinicians and researchers. The current section is the latest version; the team may still change it.

### Week of Nov 7 – Nov 11

#### 3. Knowledge transfer and handover to Darshil
Handed over everything I worked on to Darshil, a teammate on the same team: an inventory of my work, walkthrough sessions by area, updated docs with current status, and follow-up questions answered. Areas covered:
- **Pipelines:** deploy and rollback workflows (`medas-aggregation-backend`).
- **Environments:** dev and stage on Cloud Run, and the stage security controls.
- **Docs:** MEDAS-docs (setup guides, incidents, roadmap).
- **Aggregation:** synonym resolution (`validate_with_audit`, `get_lookup_by_icd`, `add_synonym`).
- **Experiments:** offline LLM synonym experiments.
- **Evaluation:** the DLUT ICD-11 evaluation and the poster results.

#### 4. Open items written down
- Master (production) environment is not built yet.
- LLM-based synonym resolution is still an offline experiment, not integrated.
- Terminology validation as its own layer is a recommendation, not yet built.
- The poster results section may still change.

## Overall progress

This was my final period on the project. The evaluation became a clear results section on the team poster, and every area I worked on now has an owner who knows where it lives, with the open items written down. Across the fellowship the work moved from fixing the dev backend (August), to building, securing and validating stage (September), to synonym resolution and the ICD-11 evaluation (October), to the poster and handover (November).

## Human and AI work

**My decisions, implementation and verification:** I wrote and refined the evaluation results section of the team poster and ran the knowledge transfer to Darshil. I supplied the work reference, chose the title, the narrator voice and the Humanitarians AI outro, and reviewed the drafts and the rendered video.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet, narration, README and hours breakdown from my work reference and the Oct 30 evaluation figures, and drafted the fact-check, shot list and prompts.
- Kokoro TTS (`am_onyx`, local, free) generated all narration. The video says on screen and aloud that the voice is an AI narrator reading my script.
- brutalist.art (Remotion) rendered the visuals. No paid services were used.

**What remains open:**
- The video does not show the poster itself; the poster is a team artifact and may still change.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `6a8380ae169cca81e0633664a65c958f5c12ab4b` (2026-09-20).
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 14 beats). No custom scene code and no screenshots; every beat is a registered Remotion scene.
- **Not in this repo:** the build paperwork (fact-check, shot list, prompts) is kept locally by Akshit and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/akshit-j/2026-11-11-research-poster-and-handover
python3 runtime/scripts/generate_audio_kokoro.py $REEL
python3 runtime/scripts/remotion_scenes.py $REEL
./art final $REEL --height 2160 --out <16x9-folder>
```

Rendered media (`mp3/`, `media/`, `clips/`, MP4s, QC frames) are produced locally and are not checked into this repo.

## Watch and review

| Version | Drive link | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| 16:9 | [Drive folder](https://drive.google.com/drive/folders/1cDkP2Nis_2Ux_LoGU26j0bzQDaIo8xGU) | 3840×2160 | 3:23 | `ed4c49c660ed9247d8d8e098260df2901a9f7de95710b19542bf50179bfe9d12` |

Drive filename: `ResearchPosterAndHandover_AkshitJ_16x9.mp4`

- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending
