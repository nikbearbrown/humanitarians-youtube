# When the Score Lies

**Fellow:** Nidhi Grover<br>
**Project:** Iacon Autonomics (RL Environment project)<br>
**Week:** Week 9 (2026-11-18 – 2026-11-24), completed late (2026-12-06)<br>
**Late note:** Intended for Week 9; completed late on 2026-12-06; see [FRICTIONAL.md](FRICTIONAL.md).<br>
**Type:** Weekly progress update<br>
**Format:** 16:9 + 9:16<br>
**Voice:** Kokoro `af_bella`<br>
**Brand:** `claude-hai` (@HumanitariansAI)

**Video:** Not yet uploaded to YouTube.

## What this video covers
Why I rebuilt my document-search agent. Version 1's scores could not be trusted: LongBench v2 is multiple choice and I had already run every one of its questions during development, answers were pulled from free text in a fragile way, and a worked example in the prompt raised the BABILong score. Version 2 writes Python in a sandboxed session with cited, quoted evidence, and is tested once on sealed, harder, short-answer benchmarks against keyword search, IRCoT and a no-document run. ([agentic-repl](https://github.com/nidhi-humanitarians/agentic-repl))

**Takeaway:** When the score lies, check the test.

## Files in this folder
- `beat_sheet.json` / `vertical/beat_sheet.json`: Brutalist source for 16:9 and 9:16
- `scenes.py` / `vertical/scenes.py`: Manim scenes
- `SCRIPT.md`: narration script
- `SHOTLIST.md`, `FACTCHECK.md`, `PROMPTS.md`: planning, fact-check and prompts
- `TYPECHECK.md`, `layout_audit.md`, `STATUS.md`: QC and build status
- `final/agent-rework.verified.json` / `vertical/final/agent-rework-vertical.verified.json`: verification records for the final renders

No MP4 or MP3 in this folder. Rebuild from `beat_sheet.json` and `scenes.py` with [Brutalist](https://github.com/nikbearbrown/brutalist.art).

## Sources
Version 1 scorecards and prompt, LongBench v2 (arXiv 2412.15204), and the agentic-repl research plan.

## Related
- Week 9 STEM/AI video: [Recursive Language Models](../2026-12-05-rlm-repl/)

## Process log
[FRICTIONAL.md](FRICTIONAL.md)
