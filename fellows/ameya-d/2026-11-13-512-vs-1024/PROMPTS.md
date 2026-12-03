# PROMPTS — 512 vs 1024: A Tie at a Third the Size (Donor-Assistant Ep. 3)

Generation / tooling prompts used to build this reel.

- Audio: Kokoro TTS, voice am_onyx (Ameya), via generate_audio_kokoro.py.
- Bookends: Remotion Claude-skin patterns (ClaudeComposerAsk, ClaudeCodeBeat, ClaudeVerdictArtifact, ClaudeTitleOutro) with handle "@HumanitariansAI".
- Body: Manim (Claude palette), one Scene per beat, durations locked to measured audio (TARGET overwritten at render).
- Grounding instruction to self: every number must appear in DECISIONS.md (D17/D24/D26/D30) or reports/ (see FACTCHECK.md). Served/final figures only. No trained-model claim: the shipped path uses a served embedding model (Titan V2), not a model trained in-house.
- No external LLM copy generation of claims; narration written from the repo's own decision log and retrieval report.
