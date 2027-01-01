# Five Items Before We Submit — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** progress video (weekly project update) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:28 (9 beats) · **Destination:** `fellows/janvi-c/2026-11-01-progress-five-items/`

## This week's contribution

- **Question:** What does the Journal of Biomedical Informatics (JBI) need from us besides the manuscript?
- **What I built/tried:** In the first week of Term 3, with our new project manager Jash Shah, I finalized the JBI submission materials: I completed all five required items (Statement of Significance, graphical abstract, cover letter, full co-author information with ORCIDs, affiliations and competing interests, and the generative AI declaration), did a word-count trim pass on the body, and started studying the Orama hybrid search already built into Medhavy.
- **Observed result:** All five items are complete. The Statement of Significance answers what the problem was, what was already known and what this paper adds; the graphical abstract puts the two-phase pipeline in one picture (10,049 keywords in → 8,968 curated definitions shipped → 74.0% detection rate on planted errors); the body went from about 7,600 to about 7,000 words.

## Human and AI work

**My decisions, implementation and verification:** The five submission items and the word-count trim are my work. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and the work is mine.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (agreement, consensus, curated; never verified or accurate for what the judges did); no third-party logos. For this reel: the word-count beat shows two bars (about 7,600 and about 7,000) instead of a running counter, so no number appears on screen that is not in my notes.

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

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-01-progress-five-items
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
| Video | [Watch on Drive](https://drive.google.com/file/d/12bGlofn1mHKp9wBA_zehjagW5rEIAVDe/view?usp=drivesdk) | 3840×2160 | 1:28 | `1b80ee025538d4511c82fbebbd59b2fd18c92e5f0bbe951ee16e8427f33b5b83` |

Drive filename: `progress_FiveItemsBeforeWeSubmit_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_01_Nov1_Nov7)
