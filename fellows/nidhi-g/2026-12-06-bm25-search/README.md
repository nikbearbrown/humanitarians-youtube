# How Keyword Search Works

**Fellow:** Nidhi Grover<br>
**Project:** Iacon Autonomics (RL Environment project)<br>
**Week:** Week 10 (2026-11-25 – 2026-12-01), completed late (2026-12-06)<br>
**Late note:** Intended for Week 10; completed late on 2026-12-06; see [FRICTIONAL.md](FRICTIONAL.md).<br>
**Type:** STEM/AI topic<br>
**Format:** 16:9 + 9:16<br>
**Voice:** Kokoro `af_bella`<br>
**Brand:** `claude-hai` (@HumanitariansAI)

**Video:** Not yet uploaded to YouTube.

## What this video covers
How keyword search works: an inverted index built ahead of time, then BM25 scoring, which weighs rare words more, gives diminishing credit for repeats and discounts long passages. It covers word preparation (trimmed endings, numbers and single letters kept), blind spots such as synonyms, and why one search per step beat a single search on multi-step questions in my test. ([agentic-repl](https://github.com/nidhi-humanitarians/agentic-repl))

**Takeaway:** Index, score, and careful words. That's keyword search.

## Files in this folder
- `beat_sheet.json` / `vertical/beat_sheet.json`: Brutalist source for 16:9 and 9:16
- `scenes.py` / `vertical/scenes.py`: Manim scenes
- `SHOTLIST.md`, `FACTCHECK.md`, `PROMPTS.md`: planning, fact-check and prompts
- `TYPECHECK.md`, `layout_audit.md`, `STATUS.md`: QC and build status
- `final/bm25-search.verified.json` / `vertical/final/bm25-search-vertical.verified.json`: verification records for the final renders

No MP4 or MP3 in this folder. Rebuild from `beat_sheet.json` and `scenes.py` with [Brutalist](https://github.com/nikbearbrown/brutalist.art).

## Sources
The agentic-repl research plan and code.

## Related
- Week 10 progress video: [Inside My Agent](../2026-12-06-inside-agent/)

## Process log
[FRICTIONAL.md](FRICTIONAL.md)
