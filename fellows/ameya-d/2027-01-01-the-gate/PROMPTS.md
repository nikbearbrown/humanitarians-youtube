# PROMPTS — The Gate That Caught My Bug (Donor-Assistant Ep. 10)

Generation / tooling prompts used to build this reel.

- Audio: Kokoro TTS, voice am_onyx ("Ameya Deshmukh"), via generate_audio_kokoro.py.
- Bookends: Remotion Claude-skin patterns (ClaudeComposerAsk, ClaudeCodeBeat, ClaudeVerdictArtifact, ClaudeTitleOutro) with handle "@HumanitariansAI".
- Body: Manim (Claude palette), one Scene per beat, durations locked to measured audio (TARGET placeholders 12.0 until audio is generated).
- Grounding instruction to self: every number must appear in DECISIONS.md D42, PANEL_NOTES.md or evals/ (see FACTCHECK.md). Served/final figures only. No trained-model claim. The gate's first-run BLOCK and the exact pass figures are quoted from D42.
- No external LLM copy generation of claims; narration written from the repo's own decision log.
