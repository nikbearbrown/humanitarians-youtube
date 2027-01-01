# Why Snowflake Separates Storage and Compute — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** learning video (topic I studied this week) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:59 (10 beats) · **Destination:** `fellows/janvi-c/2026-11-08-learning-snowflake-architecture/`

## This week's contribution

- **Question:** Why does Snowflake separate storage from compute, and why does that matter?
- **What I built/tried:** I studied Snowflake's architecture this week: its three independent layers (cloud services as the brain: login, access control, query optimization and metadata; virtual warehouses as the compute, which can run several at once at different sizes and be started, stopped or resized; storage in cloud object storage, split automatically into compressed, columnar, immutable micro-partitions), partition pruning, Time Travel and zero-copy cloning. It connects to Medhavy through the data side of my role: it is the way to think about which pipeline steps need storage, which need compute and when each runs. I studied Snowflake; I did not build or run anything on it.
- **Observed result:** Because storage and compute scale separately, you can keep a terabyte stored and pay for compute only when you query it, and one team's heavy queries don't slow another team's loading jobs. Each micro-partition holds roughly 50 to 500 MB of data before compression and records metadata such as the min and max per column, so a query can skip partitions that can't match; immutable partitions give Time Travel (query a table as it was, up to 90 days on the Enterprise edition, and UNDROP a deleted table) and instant zero-copy clones. When not to use it: a small dataset with simple queries doesn't need a cloud warehouse; our roughly ten thousand keywords ran fine in Supabase, an ordinary Postgres database.

## Human and AI work

**My decisions, implementation and verification:** I chose what to study and how to explain it. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and that I studied this topic this week.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (no claim stronger than the source supports); no code on screen; no new third-party logos were created (Snowflake appears as text; the Supabase and PostgreSQL marks are the toolkit's existing library logos). For this reel: the micro-partition size. My notes call the 50–500 MB chunks "compressed"; the narration and screen say "roughly 50 to 500 megabytes of data before compression". Warehouse sizes, the partition grid and the dials are schematic, not data.

**What remains unverified or failed:** None.

**Known toolkit issues hit:** ./setup stops at its ElevenLabs guard because of files under youtube/; worked around without editing tracked files. faster-whisper needed PyAV < 16. Remotion stayed at 4.0.535 because the upgrade edits tracked toolkit files.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `a187fab76609eef27f0652433b066d14caba6940` (2026-10-21), checked 2026-12-20.
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 3840×2160).
- **Custom scene code:** `scenes.py`. It loads logo SVGs from `assets/logos/` (humanitarians, postgresql, supabase); those assets are kept locally by Janvi and are not in this repo.
- **Not in this repo:** rendered media and build paperwork (fact-check, shot list, prompts, transcript), kept locally by Janvi and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-08-learning-snowflake-architecture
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1681lWs2dpNd6vVOo4o91cdjpviA5Nx7X/view?usp=drivesdk) | 3840×2160 | 1:59 | `3b456ad11870d1cb0482e025dff44ccd6c214ad3c77a103b0fef822842133772` |

Drive filename: `learning_WhySnowflakeSeparatesStorageAndCompute_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_02_Nov8_Nov14)
