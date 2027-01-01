# LLMs Inside the Warehouse — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** learning video (topic I studied this week) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:54 (10 beats) · **Destination:** `fellows/janvi-c/2026-12-06-learning-snowflake-cortex/`

## This week's contribution

- **Question:** When should language models run inside the data warehouse instead of through outside APIs?
- **What I built/tried:** I studied Snowflake Cortex this week, which brings language models inside the data warehouse: instead of extracting data, sending it to an outside API and loading the results back, you call model functions directly from SQL inside Snowflake. I studied COMPLETE (text generation with a chosen model, row by row, with models from providers like Mistral and Meta plus Snowflake's own Arctic models), the functions for embeddings, extracting an answer from a passage and sentiment scores, and Cortex Search Service (managed RAG: point it at a column, and Snowflake embeds the text, maintains the index and keeps it updated). It connects to Medhavy's keyword verification: Cortex was my first choice for it back in Term 1, my free trial didn't have it, and I built a three-provider ensemble instead. I studied Cortex; I did not build anything with it.
- **Observed result:** Compared with a LangChain and Pinecone pipeline, Cortex trades control for convenience, and the data stays inside Snowflake's governance. A single Cortex model would have been simpler, but it couldn't outvote itself when it was confidently wrong; the constraint pushed us to a sturdier design. When not to use Cortex: use outside APIs when you need specific models or several providers checking each other; use Cortex when the data already lives in Snowflake and must stay there, and its models fit the task.

## Human and AI work

**My decisions, implementation and verification:** I chose what to study and how to explain it; the three-provider ensemble the film contrasts with Cortex is my Term 1 work. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and that I studied this topic this week.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout; kept the wording law (no claim stronger than the source supports); code appears only as a short snippet labelled "illustrative snippet" (four lines shortened from the COMPLETE example in my notes; not my code); no third-party logos (Snowflake, LangChain and Pinecone appear as text). For this reel: the three-provider line ("I built a three-provider ensemble instead") was checked against my Term 1 design notes, which name the three providers (Mistral, OpenAI, Claude); the model chip reads "Meta Llama", matching the narration's "Meta" and my notes' "Llama".

**What remains unverified or failed:** None.

**Known toolkit issues hit:** ./setup stops at its ElevenLabs guard because of files under youtube/; worked around without editing tracked files. faster-whisper needed PyAV < 16. The review cut ran past the 10-minute tool limit and was finished as a background job (no second render ran at the same time). Remotion stayed at 4.0.535 because the upgrade edits tracked toolkit files.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `a187fab76609eef27f0652433b066d14caba6940` (2026-10-21), checked 2026-12-20.
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 3840×2160).
- **Custom scene code:** `scenes.py`. It loads the logo SVG from `assets/logos/` (humanitarians); that asset is kept locally by Janvi and is not in this repo.
- **Not in this repo:** rendered media and build paperwork (fact-check, shot list, prompts, transcript), kept locally by Janvi and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/janvi-c/2026-12-06-learning-snowflake-cortex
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1FEhyjunBOVYDdHqPvLB_AHI5Fs3HshJZ/view?usp=drivesdk) | 3840×2160 | 1:54 | `1fb1fe2f6a1599b3d7a4f4aa8ff568deb2ce22ec9d90d1376cd316f84e90a019` |

Drive filename: `learning_LLMsInsideTheWarehouse_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_06_Dec6_Dec12)
