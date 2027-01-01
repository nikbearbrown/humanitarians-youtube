# LangGraph: Loops and Agents — Janvi

**Project:** Medhavy (AI-powered learning platform) · **Video type:** learning video (topic I studied this week) · **Skill:** ai-explainer · **Voice:** Kokoro `af_bella` (AI narrator, chosen by Janvi) · **Duration:** 1:39 (10 beats) · **Destination:** `fellows/janvi-c/2026-12-13-learning-langgraph/`

## This week's contribution

- **Question:** When does an AI workflow need a graph instead of a simple chain?
- **What I built/tried:** I studied LangGraph this week, a framework for AI workflows that need loops and branches: the workflow as a graph where each node is a function, the nodes share one state and edges decide what runs next; conditional edges (a quality check can send a weak answer back to retrieval); pausing the graph for a human before an approval or a quality gate; and the supervisor pattern, where a supervisor routes each request to a specialist with its own tools and prompt. It connects to Medhavy as one sketch: a definition question goes to an agent using our keyword data, a content question goes to textbook retrieval, and every question is logged for professors' analytics. Today's tutor is a single model with Orama search; the sketch is a design idea, not something we've built. I studied LangGraph; I did not build anything with it.
- **Observed result:** A chain runs steps in a straight line, but real AI workflows often need to loop back (answer, notice something's missing, search again, then answer), and that is where a graph framework helps. When not to use it: if the workflow really is a straight line, a simple chain is easier to build, test and debug, and every loop and agent adds places for things to go wrong.

## Human and AI work

**My decisions, implementation and verification:** I chose what to study, how to explain it and the Medhavy design sketch. I chose the topic, the title, the narrator voice and the Humanitarians AI outro; I approved the narration verbatim before rendering on 2026-12-20 (PEDAGOGY.md); and I confirmed every row of FACTCHECK.md on 2026-12-20.

**AI tools/voices used and what they generated:**
- Claude (Anthropic, chat) drafted the narration scripts from my weekly notes; I reviewed every line and approved them verbatim before rendering on 2026-12-20.
- Claude Code (Anthropic) built the beat sheets from that approved narration, wrote the fact-check/shot-list/prompt drafts and the Manim scenes, and made the fixes the render checks asked for.
- Kokoro TTS (`af_bella`, local, free) generated all narration. The video says aloud that the voice is an AI narrator and that I studied this topic this week.
- brutalist.art (Manim + Remotion) rendered the visuals. No paid services were used.

**What I rejected or corrected:** Kept the greeting as "Hi" ("Hi, Janvi" card; spoken "Hi, I am Janvi and this video is about …"); kept the @HumanitariansAI outro (OutroSeries) instead of the @NikBearBrown outro the lint suggests; spelled the project "Medhavy" throughout (my source notes say "Medhavi"); kept the wording law (no claim stronger than the source supports); no code appears on screen (the node names retrieve, generate and check quality are used only as labels); no third-party logos (LangGraph, LangChain and Orama appear as text). For this reel: the Medhavy sketch is stamped "design idea, not built" on screen, and the Math Agent branch from my notes is left out.

**What remains unverified or failed:** The Medhavy multi-agent sketch is untested; LangGraph was studied, not used in the project.

**Known toolkit issues hit:** ./setup stops at its ElevenLabs guard because of files under youtube/; worked around without editing tracked files. faster-whisper needed PyAV < 16. The static scene check crashes on arrow coordinates computed with `get_bottom()`/`get_x()`, so those coordinates are fixed numbers. Remotion stayed at 4.0.535 because the upgrade edits tracked toolkit files.

## Reproduce

- **Brutalist version:** `nikbearbrown/brutalist.art` commit `a187fab76609eef27f0652433b066d14caba6940` (2026-10-21), checked 2026-12-20.
- **Beat sheet:** `beat_sheet.json` (16:9 landscape, 3840×2160).
- **Custom scene code:** `scenes.py`. It loads the logo SVG from `assets/logos/` (humanitarians); that asset is kept locally by Janvi and is not in this repo.
- **Not in this repo:** rendered media and build paperwork (fact-check, shot list, prompts, transcript), kept locally by Janvi and available on request.

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install        # needs Python 3.10+, ffmpeg, Node >= 20

REEL=../humanitarians-youtube/fellows/janvi-c/2026-12-13-learning-langgraph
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
| Video | [Watch on Drive](https://drive.google.com/file/d/1no39UWH8kAj-VO-eSpsfD67DRRML15B-/view?usp=drivesdk) | 3840×2160 | 1:39 | `d6ba7f56044c44514f08756bcb6e231496317b740d575c386edf27b6e06e5141` |

Drive filename: `learning_LangGraphLoopsAndAgents_JanviC.mp4` (Drive folder HAI Brutalist Videos / Medhavy_Janvi / Janvi_Term3_Week_07_Dec13_Dec20)
