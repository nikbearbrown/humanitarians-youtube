# Submitted to JBI — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** progress video (weekly project update) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:16 (9 beats) · **Destination:** `fellows/janvi-c/2026-11-08-progress-submitted/`

## This week's contribution

- **Question:** What does it take to get our paper submitted to the Journal of Biomedical Informatics (JBI)?
- **What I built/tried:** I submitted our paper to JBI through Elsevier's editorial system, uploading the manuscript, 8 figures, the supplementary materials, the data workbook, the graphical abstract, the Statement of Significance, the cover letter and metadata for every author. I confirmed there was no publication fee under Northeastern's agreement with the publisher, and I started studying Snowflake's architecture for the data side of my role.
- **Observed result:** The paper received manuscript number JBI-26-4650 and is now in review. Thirteen weeks of drafting and revision came down to one upload. My lesson: a submission is a stack of files, and every one has to agree with the others (the same numbers, names and figures everywhere).

## Human and AI work

**My decisions, implementation and verification:** The submission and the fee check are my work. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and the work is mine.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout; kept the wording law (agreement, consensus, curated; never verified or accurate for what the judges did); no third-party logos (Elsevier and Northeastern appear as text). For this reel: the "13 weeks" beat shows unnumbered page outlines rather than an invented draft count, and the "every file has to agree" beat shows four of the uploaded files because "supplementary materials" did not fit its card.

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

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-08-progress-submitted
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1g2-Ce8-Nz9fQ9K6SS7gKzc9dECS5rnJe/view?usp=drivesdk) | 3840×2160 | 1:16 | `6431a9c20897db937acf70eedc6516155c5512b4862d5c8dbdc6d0eadeb962e5` |

Drive filename: `progress_SubmittedToJBI_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_02_Nov8_Nov14)
