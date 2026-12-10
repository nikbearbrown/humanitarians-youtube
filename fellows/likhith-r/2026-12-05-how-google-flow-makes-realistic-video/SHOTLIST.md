# SHOTLIST — How Google Flow Makes Realistic Video

Native 16:9 (3840×2160) and 9:16 (2160×3840, `vertical/`). 12 beats · Kokoro `am_onyx` (speed 1.3; B07 at 1.35) · @HumanitariansAI · 60.000 s.
Every number from our toy comes from `evidence/video_toy.py` via the generated `runtime/remotion/src/fvData.ts`. Everything drawn natively: no Google demo frames, no people; logos google-01 and gemini-01 from the library.

| # | Act | Pattern (→ 916 twin) | Show |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | "Namaskaram, Likhith" (9:16 "Hey, Likhith") · "How does Google Flow make video that looks filmed?" · 4 lines, first = "narrated by an AI voice" |
| B01 | BLUF | BrutalistHesitantWriter | "A video model films a scene from noise." → "sculpts" (seed fv-c) |
| B02 | HOOK | FvHook | prompt types · drawn dusk street with paper boat ("drawn for this video") · camera move (pan) · lighting (lamp) · sound (waveform) · spark "Why does it look filmed?" |
| B03 | SETUP | FvFlow | Google logo + Flow · launched at Google I/O · May 2025 · Veo (video), Imagen (images), Gemini (prompts, Gemini logo) · default now: Gemini Omni 1.2 Flash (Nov 2026) · Veo 3.1 Lite still in Flow |
| B04 | FRAMEWORK | FvDiffuse | training: toy clip + noise → network predicts the noise · generating: step 0/15/30/45 → clip (σ 40 → 0) · guided by the text prompt · TOY — not Veo |
| B05 | MECHANISM | FvLatent | 8 s of 1080p · 1.19 GB raw → encoder → latent (space + time), diffusion loop → decoder → pixels · Veo 3 report pill · "Not published: how small the latent is · Omni: transformer-based" |
| B06 | WORKED EXAMPLE | FvToy | space-time images: frame by frame (scattered) vs whole clip (one diagonal), playheads + playback strips · jump 6.80 vs 0.93 px/frame · 500 samples · 86% · TOY — not Veo |
| B07 | EVIDENCE | FvLearned | captioned video thumbnails → light · motion · materials · cameras · frames + waveform together: dialogue · effects · ambience · Flow adds camera moves · reuse characters + scenes · extend a clip |
| B08 | FALSIFIABILITY | FvLimits | Gemini Omni 1.2: up to 15 s per clip · hands · liquids · objects passing through · text · SynthID card (watermark dots reveal): invisible in every Flow output · visible mark: a toggle |
| B09 | CLOSE | FvSculpt | big toy panel: static resolves into the clip as σ counts 40 → 0 · "what a camera would most likely see" |
| B10 | YOUR TURN | ClaudeComposerAsk | "Your turn." · "Show me how diffusion would build my shot, from static to clip." |
| B11 | OUTRO | HaiOutro | "How Google Flow Makes Realistic Video." · @HumanitariansAI · "Narrated by an AI voice." |
