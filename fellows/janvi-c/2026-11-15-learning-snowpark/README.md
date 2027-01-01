# Snowpark: Python Where the Data Lives — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** learning video (topic I studied this week) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:52 (10 beats) · **Destination:** `fellows/janvi-c/2026-11-15-learning-snowpark/`

## This week's contribution

- **Question:** What changes when Python runs inside the data warehouse instead of pulling the data out?
- **What I built/tried:** I studied Snowpark for Python in Snowflake this week: the usual pull-out-and-push-back workflow and why moving data becomes the bottleneck at scale; lazy Snowpark DataFrames, where each filter or select only adds a step to a query plan and nothing runs until show, collect or write; user-defined functions that Snowflake runs as part of a SQL query; and stored procedures for multi-step workflows. It connects to Medhavy through our keyword pipeline, which reads from Supabase, calls outside language-model APIs and writes back: in principle a Snowpark stored procedure could orchestrate the same steps inside Snowflake. That is an idea I studied, not something we built.
- **Observed result:** Snowpark moves the code to the data: the Python runs inside Snowflake, where the data already is, and the results stay there. When not to use it: for a small dataset like our ten thousand keywords, a plain Python script is simpler; Snowpark pays off when moving data is the bottleneck, or when you need the warehouse's governance and audit trail.

## Human and AI work

**My decisions, implementation and verification:** I chose what to study and how to explain it, including the mapping of our keyword pipeline onto a possible stored procedure; nothing was built in Snowflake. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and that I studied this topic this week.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (no claim stronger than the source supports); code appears only as a short four-line snippet labelled "illustrative snippet", shortened from my notes' example; no new third-party logos were created (Python, pandas and Supabase are the toolkit's existing library marks; Snowflake is named in text). For this reel: an on-screen chip says "idea studied, not built" over the Snowflake pipeline idea, and the on-screen "~10,000 keywords" matches the narration's "ten thousand".

**What remains unverified or failed:** None. The Snowflake pipeline idea was studied, not tested.

**Known toolkit issues hit:** ./setup stops at its ElevenLabs guard because of files under youtube/; worked around without editing tracked files. faster-whisper needed PyAV < 16. Remotion stayed at 4.0.535 because the upgrade edits tracked toolkit files.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `a187fab76609eef27f0652433b066d14caba6940` (2026-10-21), checked 2026-12-20.
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 3840×2160).
- **Custom scene code:** `scenes.py`. It loads logo SVGs from `assets/logos/` (humanitarians, pandas, python, supabase); those assets are kept locally by Janvi and are not in this repo.
- **Not in this repo:** rendered media and build paperwork (fact-check, shot list, prompts, transcript), kept locally by Janvi and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-15-learning-snowpark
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1XWdAHKwwsh-vhGVSWgzjJJDgkakaeuB-/view?usp=drivesdk) | 3840×2160 | 1:52 | `86d7e9648c0c79df09b3df42ba7e18399c1632cd1c4dd50a38b923ee240fea6f` |

Drive filename: `learning_SnowparkPythonWhereTheDataLives_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_03_Nov15_Nov21)
