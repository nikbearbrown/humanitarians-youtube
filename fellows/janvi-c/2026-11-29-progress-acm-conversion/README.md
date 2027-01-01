# Converting to ACM — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** progress video (weekly project update) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:15 (8 beats) · **Destination:** `fellows/janvi-c/2026-11-29-progress-acm-conversion/`

## This week's contribution

- **Question:** What does converting our paper to the ACM format actually involve?
- **What I built/tried:** I started the actual conversion of our paper for ACM Transactions on Computing for Healthcare: the structured abstract became a single block, MeSH keywords became CCS concepts, I began moving all 36 references from Vancouver to the ACM Reference Format, and I added the Northeastern affiliations. I also studied how a retrieval-augmented generation (RAG) pipeline works with LangChain and Pinecone, and how vector embeddings capture meaning (this week's learning video).
- **Observed result:** Three of the four changes are done (abstract, keywords, affiliations) and the move of the 36 references has started. Each change looks small, but each one touches the whole paper: the abstract, the keywords and every citation. Format changes are mechanical, but every one is a chance to introduce an error, so each change needs checking.

## Human and AI work

**My decisions, implementation and verification:** The conversion edits so far are my work. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and the work is mine.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (no claim stronger than the source supports); no third-party logos (ACM, Northeastern, LangChain and Pinecone appear as text labels). For this reel: the references row says "started", not done, because the move of all 36 references had only begun this week.

**What remains unverified or failed:** The conversion was only started this week: the move of the 36 references to the ACM Reference Format was begun, not finished, so the converted paper was not yet reviewed as a whole.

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

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-29-progress-acm-conversion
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
| Video | [Watch on Drive](https://drive.google.com/file/d/17QWJhBPWKN-TtaIt37msBhzFFFf30Ldv/view?usp=drivesdk) | 3840×2160 | 1:15 | `255e6e8bf675170888b9a62b6f5dc6f7ac3c54a3d05a31f225fbd1af0569cac6` |

Drive filename: `progress_ConvertingToACM_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_05_Nov29_Dec5)
