# Recursive Language Models

**Fellow:** Nidhi Grover<br>
**Project:** Iacon Autonomics (RL Environment project)<br>
**Week:** Week 9 (2026-11-18 – 2026-11-24), completed late (2026-12-06)<br>
**Late note:** Intended for Week 9; completed late on 2026-12-06; see [FRICTIONAL.md](FRICTIONAL.md).<br>
**Type:** STEM/AI topic<br>
**Format:** 16:9 + 9:16<br>
**Voice:** Kokoro `af_bella`<br>
**Brand:** `claude-hai` (@HumanitariansAI)

**Video:** Not yet uploaded to YouTube.

## What this video covers
How a model can work through a document too large for its context: Recursive Language Models (RLMs) keep the document in a variable inside a REPL session, and the model writes code to read it one piece at a time, calling a model on slices and keeping only short printouts in its own context. It reports the paper's headline result with its citation, the catches (the model must be a strong coder, results depend on its first plan, sub-calls add up, and one critique found no reliable edge over plain keyword search), and how my project keeps the REPL loop with cheap tools inside it.

**Takeaway:** Recursive Language Models: code over context.

## Files in this folder
- `beat_sheet.json` / `vertical/beat_sheet.json`: Brutalist source for 16:9 and 9:16
- `scenes.py` / `vertical/scenes.py`: Manim scenes
- `SCRIPT.md`: narration script
- `SHOTLIST.md`, `FACTCHECK.md`, `PROMPTS.md`: planning, fact-check and prompts
- `TYPECHECK.md`, `layout_audit.md`, `STATUS.md`: QC and build status
- `final/rlm-repl.verified.json` / `vertical/final/rlm-repl-vertical.verified.json`: verification records for the final renders

No MP4 or MP3 in this folder. Rebuild from `beat_sheet.json` and `scenes.py` with [Brutalist](https://github.com/nikbearbrown/brutalist.art).

## Sources
Zhang, Kraska & Khattab, *Recursive Language Models*, arXiv 2512.24601.

## Related
- Week 9 progress video: [When the Score Lies](../2026-12-05-agent-rework/)

## Process log
[FRICTIONAL.md](FRICTIONAL.md)
