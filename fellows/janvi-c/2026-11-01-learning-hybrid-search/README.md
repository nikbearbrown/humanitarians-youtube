# Hybrid Search: Keywords Plus Meaning — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** learning video (topic I studied this week) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:59 (10 beats) · **Destination:** `fellows/janvi-c/2026-11-01-learning-hybrid-search/`

## This week's contribution

- **Question:** How does Medhavy's AI tutor find the right textbook passages for a student's question?
- **What I built/tried:** I studied hybrid search this week, through the Orama hybrid search system already built into Medhavy: text search (BM25-style: a passage scores higher when the word appears often in it and is rare across the textbook), vector search (OpenAI's text-embedding-3-small, 1,536 numbers per passage), how the two scores are merged, when the index is built, the three settings that turn it on, and the trade-off. It connects to Medhavy because this is how the AI tutor gets its context: at question time the question is searched both ways and the top passages go to the tutor. I studied this system; I did not build it.
- **Observed result:** Neither method is enough alone: text search is fast and precise but "cell death" can miss a passage that only says "apoptosis", while vector search finds the meaning but can blur exact terms. Hybrid search runs both and ranks a passage that matches both the words and the meaning highest. When not to use this local approach: the index has to be rebuilt whenever content changes and the whole index is loaded at once, so it fits one textbook but would not fit millions of documents.

## Human and AI work

**My decisions, implementation and verification:** I chose what to study and how to explain it. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and that I studied this topic this week.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (no claim stronger than the source supports); code appears only as a short snippet labelled "illustrative snippet"; no new third-party logos were created (the OpenAI mark is the toolkit's existing library logo). For this reel: the Orama query-time embedding wording. My notes say embedding happens at build time, not query time, and that Orama runs in the browser with no API calls; because each question still needs an embedding, the film does not repeat those lines and says only that the index is built when the site is built. It also does not claim "private" or "free".

**What remains unverified or failed:** Whether the question embedding is created per search was not tested here.

**Known toolkit issues hit:** ./setup stops at its ElevenLabs guard because of files under youtube/; worked around without editing tracked files. faster-whisper needed PyAV < 16. GATE W refuses the word "chapter" on screen, so the on-screen text says "passage" (the narration is unchanged). Remotion stayed at 4.0.535 because the upgrade edits tracked toolkit files.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `a187fab76609eef27f0652433b066d14caba6940` (2026-10-21), checked 2026-12-20.
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 3840×2160).
- **Custom scene code:** `scenes.py`. It loads logo SVGs from `assets/logos/` (humanitarians, openai); those assets are kept locally by Janvi and are not in this repo.
- **Not in this repo:** rendered media and build paperwork (fact-check, shot list, prompts, transcript), kept locally by Janvi and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-01-learning-hybrid-search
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1scudtWvud7DlTU60MdfUi8RsQBn7cUHy/view?usp=drivesdk) | 3840×2160 | 1:59 | `2eafb7373b7001747067c6c2578725afc64ce400bd6163b0d17e6d08a857fc76` |

Drive filename: `learning_HybridSearchKeywordsPlusMeaning_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_01_Nov1_Nov7)
