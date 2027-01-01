# How RAG Finds the Right Page — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** learning video (topic I studied this week) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:58 (10 beats) · **Destination:** `fellows/janvi-c/2026-11-29-learning-how-rag-works/`

## This week's contribution

- **Question:** How does a retrieval-augmented generation (RAG) system find the right passage before it answers?
- **What I built/tried:** I studied RAG and vector embeddings this week: how an embedding model turns text into a vector (OpenAI's text-embedding-3-small uses 1,536 numbers), how closeness is measured by the angle between vectors (cosine similarity), and the RAG pipeline with LangChain and Pinecone: indexing (load, split into chunks with overlap, embed, store), question-time retrieval with the same embedding model, and maximal marginal relevance (MMR) to keep the top chunks from repeating each other. It connects to Medhavy's question answering: Medhavy already uses local hybrid search with Orama, and a Pinecone pipeline would run server-side with more flexible retrieval. I studied this; I did not build a RAG pipeline.
- **Observed result:** RAG grounds a model's answer in passages retrieved from your own data, so retrieval decides what the model can answer from. When not to rely on it: RAG isn't a cure; if retrieval misses the right chunk, the answer can still be wrong, just grounded in the wrong text.

## Human and AI work

**My decisions, implementation and verification:** I chose what to study, how to explain it and how to compare it with Medhavy's current Orama search. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and that I studied this topic this week.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (no claim stronger than the source supports); no code on screen; no new third-party logos were created (the OpenAI mark is the toolkit's existing library logo; LangChain and Pinecone appear as text labels). For this reel: the cosine numbers in my notes (0.92, 0.45, 0.05) are illustrative, so they are not shown as measurements; the vector picture is labelled "illustrative sketch" and shows ordering only (close, farther, far). MMR is narrated as "maximal marginal relevance" (my notes say "maximum"), and the film does not repeat the earlier "runs in the browser" claim about Orama.

**What remains unverified or failed:** The Pinecone pipeline was not built or tested.

**Known toolkit issues hit:** ./setup stops at its ElevenLabs guard because of files under youtube/; worked around without editing tracked files. faster-whisper needed PyAV < 16. Remotion stayed at 4.0.535 because the upgrade edits tracked toolkit files.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `a187fab76609eef27f0652433b066d14caba6940` (2026-10-21), checked 2026-12-20.
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 3840×2160).
- **Custom scene code:** `scenes.py`. It loads logo SVGs from `assets/logos/` (humanitarians, openai); those assets are kept locally by Janvi and are not in this repo.
- **Not in this repo:** rendered media and build paperwork (fact-check, shot list, prompts, transcript), kept locally by Janvi and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/janvi-c/2026-11-29-learning-how-rag-works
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1bVJyNFRDaxKWRQTuENCOl1v8Sq3ZBde8/view?usp=drivesdk) | 3840×2160 | 1:58 | `810f02fa0114b94d76213d9ff70c4011d883f07cfeabfac9f8152320bf3439a3` |

Drive filename: `learning_HowRAGFindsTheRightPage_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_05_Nov29_Dec5)
