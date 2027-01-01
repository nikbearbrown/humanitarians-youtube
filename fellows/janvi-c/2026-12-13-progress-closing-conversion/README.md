# Closing the Conversion — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** progress video (weekly project update) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:10 (8 beats) · **Destination:** `fellows/janvi-c/2026-12-13-progress-closing-conversion/`

## This week's contribution

- **Question:** What does it take to close out our ACM conversion and the term's documentation?
- **What I built/tried:** I brought the ACM conversion of our paper near completion with final layout adjustments and then a full verification pass over the converted paper; I prepared compliance documentation and the weekly videos for every Term 3 week, including this one; and I started studying LangGraph, a framework for multi-agent AI workflows (this week's learning video).
- **Observed result:** The ACM conversion is nearly complete. Looking back at the term, the paper went from submission, to a desk rejection, to a new journal (ACM) and a full format conversion, while I studied the pieces of a modern data and AI stack alongside it (Orama, Snowflake, Snowpark, dbt, RAG, Cortex, LangGraph). The lesson: the findings never changed; only the venue did.

## Human and AI work

**My decisions, implementation and verification:** The layout adjustments, the verification pass, the compliance documentation and the weekly videos are my work. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and the work is mine.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (agreement, consensus, curated; never verified or accurate for what the judges did); no third-party logos (ACM, Snowflake, dbt and Orama appear as text). For this reel: the progress bar is drawn nearly full and labelled "nearly complete" with no percentage, because my notes give no number.

**What remains unverified or failed:** The ACM conversion is nearly, not fully, complete.

**Known toolkit issues hit:** ./setup stops at its ElevenLabs guard because of files under youtube/; worked around without editing tracked files. faster-whisper needed PyAV < 16. Remotion stayed at 4.0.535 because the upgrade edits tracked toolkit files.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `a187fab76609eef27f0652433b066d14caba6940` (2026-10-21), checked 2026-12-20.
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 3840×2160).
- **Custom scene code:** `scenes.py`. It loads the logo SVG from `assets/logos/` (humanitarians); that asset is kept locally by Janvi and is not in this repo.
- **Not in this repo:** rendered media and build paperwork (fact-check, shot list, prompts, transcript), kept locally by Janvi and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/janvi-c/2026-12-13-progress-closing-conversion
python3 runtime/scripts/generate_audio_kokoro.py $REEL
python3 runtime/scripts/align.py $REEL
ART_PALETTE=humanitarians ./art run   $REEL
ART_PALETTE=humanitarians ./art final $REEL --height 2160 --out renders
```

Rendered media (`mp3/`, `media/`, `clips/`, MP4s, QC frames) are produced locally and are not checked into this repo.

**Approvals and checks:** narration approved and fact-check confirmed by Janvi on 2026-12-20. Landscape export passed the toolkit's final gates (GATE T type check, frame checks) with receipt status: `ready`.

## Watch and review

| Version | Drive link | Resolution | Duration | SHA-256 |
|---|---|---|---|---|
| Video | [Watch on Drive](https://drive.google.com/file/d/18xChw01d3XFRysL8Dm13N4A7s6JVAzpu/view?usp=drivesdk) | 3840×2160 | 1:10 | `75fa818478fa19deb9d17e93d1e5c00f02bd1122499a126d2c6921758cf2a40f` |

Drive filename: `progress_ClosingTheConversion_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_07_Dec13_Dec20)
