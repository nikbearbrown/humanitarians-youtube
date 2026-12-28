# PROMPTS — Evaluating With No Human Labels (Donor-Assistant Ep. 9)

Generation / tooling prompts used to build this reel.

- Audio: Kokoro TTS, voice am_onyx ("Ameya Deshmukh"), via generate_audio_kokoro.py.
- Bookends: Remotion Claude-skin patterns (ClaudeComposerAsk, ClaudeCodeBeat, ClaudeVerdictArtifact, ClaudeTitleOutro) with handle "@HumanitariansAI".
- Body: Manim (Claude palette), one Scene per beat, durations locked to measured audio (TARGET placeholders 12.0 until audio is generated).
- Grounding instruction to self: every number must appear in DECISIONS.md, PANEL_NOTES.md, golden/GOLDEN_SPEC.md or reports/ (see FACTCHECK.md). Served/final figures only. No trained-model claim. The "not human validation" caveat is mandatory on screen and in narration.
- No external LLM copy generation of claims; narration written from the repo's own decision log.
