# Same Paper, New Rules — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** progress video (weekly project update) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:18 (9 beats) · **Destination:** `fellows/janvi-c/2026-11-22-progress-new-rules/`

## This week's contribution

- **Question:** What has to change to move our paper from the Journal of Biomedical Informatics (JBI) to the new target journal?
- **What I built/tried:** After all the professors agreed on ACM Transactions on Computing for Healthcare as the new target, I researched ACM's requirements and mapped what changes: the paper moves to ACM's acmart template, MeSH keywords become ACM's CCS concepts, numbered Vancouver citations become the ACM Reference Format, and JBI's five-part structured abstract becomes a single block. Before editing anything, I started mapping a conversion plan so nothing gets lost along the way. I also started studying dbt with Snowflake (this week's learning video).
- **Observed result:** Four rule changes (template, keywords, citations, abstract). None of them changes the findings, but every part of the paper touches at least one of these rules: a journal's format is part of its scope, so the same work has to be re-presented, not just re-uploaded.

## Human and AI work

**My decisions, implementation and verification:** The ACM requirements research and the conversion-plan mapping are my work; the new target was agreed by all the professors. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and the work is mine.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (no claim stronger than the source supports); no third-party logos (JBI and ACM appear as text). For this reel: acmart, MeSH, CCS and dbt are given explicit pronunciations so the narrator says them correctly.

**What remains unverified or failed:** None.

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

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-22-progress-new-rules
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1UkltDjNVlMDi-zdjN5Fe79nPwXwsXYPQ/view?usp=drivesdk) | 3840×2160 | 1:18 | `9f8e07ff0e665c0f563e8dc8627e99f2eab0974bc6b31b340bbe2c0757df3152` |

Drive filename: `progress_SamePaperNewRules_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_04_Nov22_Nov28)
