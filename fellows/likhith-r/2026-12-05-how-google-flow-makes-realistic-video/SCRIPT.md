# SCRIPT — How Google Flow Makes Realistic Video

Narration as generated. **AI voice** (Kokoro `am_onyx`), not a recording of Likhith.

**B00 · ASK** — Hi, I am Likhith, and this video is about how Google Flow creates such realistic videos.

**B01 · BLUF** — In short: a video model sculpts noise into a clip.

**B02 · HOOK** — One sentence in Flow: camera moves, lighting, even sound. Why does it look filmed?

**B03 · SETUP** — Flow launched in 2025 on Veo. Today its default is Gemini Omni.

**B04 · FRAMEWORK** — Veo's published recipe: learn to remove noise from real videos. Then start from static and remove a bit each step, guided by the prompt.

**B05 · MECHANISM** — Raw video is huge, so an encoder squeezes it in space and time. Diffusion runs there, then a decoder rebuilds the pixels.

**B06 · WORKED_EXAMPLE** — This toy shows it. Frame by frame, the blob jumps seven pixels a frame. The whole clip at once: under one, and steady.

**B07 · EVIDENCE** — The model learned from captioned video how light and motion behave. Veo 3 adds matching sound, and Flow adds camera moves and reusable characters.

**B08 · FALSIFIABILITY** — Clips cap at fifteen seconds, and physics still breaks. Fakes get easier, so every Flow video carries an invisible SynthID mark.

**B09 · CLOSE** — So it films nothing. It sculpts static into what a camera would most likely have seen.

**B10 · YOUR_TURN** — Your turn. Ask Claude: show me how diffusion would build my shot, from static to clip.

**B11 · OUTRO** — How Google Flow makes realistic video. At Humanitarians AI.
