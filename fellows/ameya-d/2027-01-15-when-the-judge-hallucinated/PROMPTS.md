# PROMPTS — When the Judge Hallucinated (Donor-Assistant Ep. 12, SEASON FINALE)

Generation / tooling prompts used to build this reel.

- Audio: Kokoro TTS, voice am_onyx ("Ameya Deshmukh"), via generate_audio_kokoro.py.
- Bookends: Remotion Claude-skin patterns (ClaudeComposerAsk, ClaudeCodeBeat, ClaudeVerdictArtifact, ClaudeTitleOutro) with handle "@HumanitariansAI".
- Body: Manim (Claude palette), one Scene per beat, durations locked to measured audio (TARGET placeholders 12.0 until audio is generated).
- Grounding instruction to self: every number must appear in DECISIONS.md D45/D46 or D43 (see FACTCHECK.md). Served/final figures only. No trained-model claim. The finale's your-turn (B10) wraps the 12-episode series; the thesis line is "measure, don't guess."
- No external LLM copy generation of claims; narration written from the repo's own decision log.
