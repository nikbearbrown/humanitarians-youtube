# Thirty-Six References, Reformatted — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** progress video (weekly project update) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:08 (9 beats) · **Destination:** `fellows/janvi-c/2026-12-06-progress-36-references/`

## This week's contribution

- **Question:** What did the middle stretch of our conversion to ACM Transactions on Computing for Healthcare still need?
- **What I built/tried:** I continued converting our paper for ACM Transactions on Computing for Healthcare: I finished reformatting all 36 references into the ACM Reference Format, adjusted the figures and tables for the new template, and filled in the rights and permissions metadata that ACM requires. I also compiled my Term 2 work history for compliance records and studied Snowflake Cortex, which was my first choice for our verification pipeline back in Term 1.
- **Observed result:** All 36 of 36 references are in the ACM Reference Format, the figures and tables fit the new template, and the rights and permissions metadata is filled in. What I learned: a conversion has a long tail; references, figures and metadata each need their own careful pass.

## Human and AI work

**My decisions, implementation and verification:** The reference reformatting, the figure and table adjustments, the rights and permissions metadata and the Term 2 work-history compilation are my work. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and the work is mine.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout; kept the wording law (no claim stronger than the source supports); no third-party logos (ACM and Snowflake appear as text labels). For this reel: the reference count is shown as a static "36 / 36" instead of a counting animation, so no number appears on screen that is not in my notes.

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

REEL=../humanitarians-youtube/fellows/janvi-c/2026-12-06-progress-36-references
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
| Video | [Watch on Drive](https://drive.google.com/file/d/15kQdjldSzUyVk2yBJhFE9IsbtMc_uwuL/view?usp=drivesdk) | 3840×2160 | 1:08 | `23779536c6f9f11fde1514d47c8412358da95166b407857c68f6a338da88744a` |

Drive filename: `progress_ThirtySixReferencesReformatted_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_06_Dec6_Dec12)
