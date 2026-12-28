# PROMPTS — Legal Drift

No image, video or audio generation prompts were used. Narration is local Kokoro text-to-speech (voice af_bella); visuals are deterministic Manim and Remotion scenes.

Prompts shown on screen (text only, not run by this build):

1. B06 viewer handoff prompt: claude "Here are two versions of a policy I've agreed to. List only the changes that shift rights or obligations, and quote the old and new wording for each."

The Legal Drift analysis itself (B04) used the tool's own system prompt (`src/legal_drift/prompts.py`), run once before this video was made; its output is `examples/sample_output.json`.
