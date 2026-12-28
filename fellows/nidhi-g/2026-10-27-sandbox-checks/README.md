# Checking AI-Written Code

**Fellow:** Nidhi Grover<br>
**Project:** Iacon Autonomics (RL Environment project)<br>
**Week:** Week 5 (2026-10-21 – 2026-10-27)<br>
**Type:** STEM/AI topic<br>
**Format:** 16:9 + 9:16<br>
**Voice:** Kokoro `af_bella`<br>
**Brand:** `claude-hai` (@HumanitariansAI)

**Video:** [Sandbox Checks (LLM Habit Compiler) (16:9)](https://www.youtube.com/watch?v=WDqDvIFZDIQ)<br>
**9:16 Short:** [Sandbox Checks (LLM Habit Compiler) (9:16)](https://www.youtube.com/watch?v=vMNcWdOevEo)<br>
**Renders (Drive):** [Sandbox Checks](https://drive.google.com/drive/folders/1QBSwnDOd1cRwLb_4hJLU7i3x7UetAtY9)

## What this video covers
One step in the Myelin plan ([myelin](https://github.com/nidhi-humanitarians/myelin)): checking code an AI wrote before trusting it. A function passes three layers before an agent may use it: read it without running it (a syntax-tree check that flags banned imports and calls), run it in a separate process that blocks files and the network, then test it on the newest 30% of past decisions, where it must agree with the model at least 98% of the time or answer "unsure". The video shows a real run of a small demo checker on three functions: the clean one passed, the one importing `requests` was rejected, and one that built `open` from two strings slipped past the syntax check but was blocked when it ran. The demo guard illustrates the technique and is not a hardened sandbox or the project's code.

**Takeaway:** Read it, box it, test it. Then trust it.

## Files in this folder
- `SCRIPT.md`: narration script
- `beat_sheet.json` / `vertical/beat_sheet.json`: Brutalist source for 16:9 and 9:16
- `scenes.py` / `vertical/scenes.py`: Manim scenes
- `demo/`: the checker, sandbox script, three candidate functions and `RUN-LOG.txt`, the source of every result shown on screen
- `SHOTLIST.md`, `FACTCHECK.md`, `PROMPTS.md`: planning, fact-check and prompts
- `TYPECHECK.md`, `layout_audit.md`, `STATUS.md`: QC and build status
- `final/sandbox-checks.verified.json` / `vertical/final/sandbox-checks-vertical.verified.json`: verification records for the final renders

No MP4 or MP3 in this folder. Renders are on YouTube/Drive; rebuild from `beat_sheet.json` and `scenes.py` with [Brutalist](https://github.com/nikbearbrown/brutalist.art).

## Sources
Myelin [design specification](https://github.com/nidhi-humanitarians/myelin/blob/main/docs/DESIGN_SPECIFICATION.md).

## Process log
[FRICTIONAL.md](FRICTIONAL.md)
