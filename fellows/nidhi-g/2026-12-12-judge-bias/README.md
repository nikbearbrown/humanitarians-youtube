# Why AI Judges Can Be Biased

**Fellow:** Nidhi Grover<br>
**Project:** Iacon Autonomics (RL Environment project)<br>
**Week:** Week 12 (2026-12-09 – 2026-12-15)<br>
**Type:** STEM/AI topic<br>
**Format:** 16:9 + 9:16<br>
**Voice:** Kokoro `af_bella`<br>
**Brand:** `claude-hai` (@HumanitariansAI)

**Video:** Not yet uploaded to YouTube.

## What this video covers
How an AI model used to grade other answers can be wrong in patterned ways, based on Zheng et al.'s 2023 study: position (the answer shown first is favored), length (padded answers are preferred), and a possible self-preference that the authors say their data was too small to establish. It covers fixes (judge in both orders, give the judge a reference answer, show worked examples) and how my own judge held up: it saw the gold answer and never the system's name, and agreed with my hand labels on 94% of a sample of 116 decisions.

**Takeaway:** Order, length, and self-preference. That's how AI judges can be biased.

## Files in this folder
- `SCRIPT.md`: narration script
- `beat_sheet.json` / `vertical/beat_sheet.json`: Brutalist source for 16:9 and 9:16
- `scenes.py` / `vertical/scenes.py`: Manim scenes
- `SHOTLIST.md`, `FACTCHECK.md`, `PROMPTS.md`: planning, fact-check and prompts
- `TYPECHECK.md`, `layout_audit.md`, `STATUS.md`: QC and build status
- `final/judge-bias.verified.json` / `vertical/final/judge-bias-vertical.verified.json`: verification records for the final renders

No MP4 or MP3 in this folder. Rebuild from `beat_sheet.json` and `scenes.py` with [Brutalist](https://github.com/nikbearbrown/brutalist.art).

## Sources
Zheng et al., *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena* (2023), and my own grading results.

## Related
- Week 12 progress video: [From Myelin to tracemine](../2026-12-12-myelin-tracemine/)

## Process log
[FRICTIONAL.md](FRICTIONAL.md)
