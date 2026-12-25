# PROMPTS — The Rule That Dropped 84% of Real Sites (Donor-Assistant Ep. 2)

Generation / tooling prompts used to build this reel.

- Audio: Kokoro TTS, voice am_onyx (Ameya), via generate_audio_kokoro.py.
- Bookends: Remotion Claude-skin patterns (ClaudeComposerAsk, ClaudeCodeBeat, ClaudeVerdictArtifact, ClaudeTitleOutro) with handle "@HumanitariansAI".
- Body: Manim (Claude palette), one Scene per beat, durations locked to measured audio (TARGET overwritten at render).
- Grounding instruction to self: every number must appear in PANEL_NOTES.md, DECISIONS.md or reports/ (see FACTCHECK.md). Served/final figures only. No trained-model claim.
- No external LLM copy generation of claims; narration written from the repo's own decision log and profile report.
