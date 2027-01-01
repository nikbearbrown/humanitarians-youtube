# dbt: Test Your Data Like Code — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** learning video (topic I studied this week) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:51 (10 beats) · **Destination:** `fellows/janvi-c/2026-11-22-learning-dbt/`

## This week's contribution

- **Question:** What does dbt add to data transformations inside a warehouse like Snowflake?
- **What I built/tried:** I studied dbt with Snowflake this week: ELT (load raw data first, then transform inside the warehouse, with dbt managing the transform step), models as SQL files linked by `ref`, the dependency graph from raw to staging, intermediate and final tables, tests (slug unique and not empty; action limited to our five tags), and incremental models that process only new or changed rows. It connects to Medhavy through our keyword pipeline: its funnel needed careful manual checks, and a dbt version could check funnel arithmetic such as 8,053 + 108 = 8,161 automatically on every run. That is a design I studied, not one we have built.
- **Observed result:** dbt runs every model in dependency order, knows what downstream needs rebuilding when one model changes, and its tests fail before a dashboard breaks. When not to use it: a one-off script, or a single transformation that never changes; dbt pays off once you have many models that depend on each other.

## Human and AI work

**My decisions, implementation and verification:** I chose what to study and how to explain it, including mapping our keyword funnel onto a possible dbt check; nothing was built in dbt. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and that I studied this topic this week.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (no claim stronger than the source supports); code appears only as a short three-line snippet, shortened from my notes' example model and labelled "illustrative snippet"; no third-party logos (dbt and Snowflake appear as text). For this reel: my notes say dbt tests would have caught the unsourced 71,000 figure; that claim is left out, because the 71,000 was manuscript text, not pipeline data.

**What remains unverified or failed:** None.

**Known toolkit issues hit:** ./setup stops at its ElevenLabs guard because of files under youtube/; worked around without editing tracked files. faster-whisper needed PyAV < 16. GATE T flagged the smallest serif glyphs in the ELT beat as under its minimum size, so that beat was simplified to larger chips. Remotion stayed at 4.0.535 because the upgrade edits tracked toolkit files.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `a187fab76609eef27f0652433b066d14caba6940` (2026-10-21), checked 2026-12-20.
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 3840×2160).
- **Custom scene code:** `scenes.py`. It loads the logo SVG from `assets/logos/` (humanitarians); that asset is kept locally by Janvi and is not in this repo.
- **Not in this repo:** rendered media and build paperwork (fact-check, shot list, prompts, transcript), kept locally by Janvi and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-22-learning-dbt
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1-eM9AV_h-wd5o0tnRMILgdNvoVatHj7K/view?usp=drivesdk) | 3840×2160 | 1:51 | `f58fdae4136ebf129c53c32404f276d89fdc83eac5f6508b84e546890670b07b` |

Drive filename: `learning_dbtTestYourDataLikeCode_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_04_Nov22_Nov28)
