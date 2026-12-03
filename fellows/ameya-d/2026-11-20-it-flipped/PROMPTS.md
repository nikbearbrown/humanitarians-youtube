# PROMPTS — My Fix Looked Worse, Then It Flipped (Donor-Assistant Ep. 4)

Generation / tooling prompts used to build this reel.

- Audio: Kokoro TTS, voice am_onyx (Ameya), via generate_audio_kokoro.py.
- Bookends: Remotion Claude-skin patterns (ClaudeComposerAsk, ClaudeCodeBeat, ClaudeVerdictArtifact, ClaudeTitleOutro) with handle "@HumanitariansAI".
- Body: Manim (Claude palette), one Scene per beat, durations locked to measured audio (TARGET overwritten at render).
- Grounding instruction to self: every number must appear in DECISIONS.md (D27/D34/D47) or reports/ (see FACTCHECK.md). Served/final figures only. No trained-model claim: the query parser is a served LLM (Nova Micro) and the rewrite is deterministic code, not a trained model.
- No external LLM copy generation of claims; narration written from the repo's own decision log and iteration report.
