# Week 37 topic video

*Short for What?* Tanmay K. (GitHub `Tanmay-Kulk`), in for Humanitarians AI.
Text and code only. The two masters are uploaded to YouTube.

## The topic

**Chosen topic: `claude-for-computer-science/subagent-summary-protocol`** in the `humanitarians-youtube` repository. The library reels teach returning a short, fixed-format summary instead of raw output. Our film starts from the same subject and asks a different question: a summary is written before anyone has asked a question, so what is it short *for*?

- **Selection:** the topic was chosen by Tanmay. A read-only sweep of fellows' folders, unmerged branches and open pull requests found no film on the angle (`TOPIC-DECISION.md`, which also records what the check did not cover).
- **Angle:** *a fixed-size summary is written before the next question is known. Pass the question down when you have it; when you may ask more, keep a map of the sources so they can be reopened* (`ANGLE.md`).
- **Method the film teaches:** before delegating, ask three things. Do you know your question (send it)? Might you ask more (ask for a map)? Can you not reopen the sources (ask for more lines)?
- **Measurements:** our own seeded simulation (`experiment/measure.py`, standard library only): 20 facts, a note that holds 4. A blind note answers a question needing one, two or three facts 20%, 3.2% and 0.35% of the time; with eight lines 40%, 15% and 4.9%; up to 89% when the writer knows some questions are far likelier. Results are in `MEASUREMENTS.md`.
- **Sources** (each listed in `FACTCHECK.md`): Claude Code sub-agents documentation; two Anthropic engineering posts; Tishby, Pereira and Bialek, the information bottleneck method (1999).
- **Scope, stated in both films:** every count is a property of a model we built. No claim about how often a real agent or summary fails. The hall-booking example is invented.

## The files

| | Film | Format | Audio |
|---|---|---|---|
| **Long** | Short for What? | 3840x2160 · 30 fps · 3:31 (210.8 s) | -15.1 LUFS, true peak -2.5 dBFS |
| **Short** | Short for What? (Short) | 2160x3840 · 30 fps · 1:55 (114.9 s) | -15.1 LUFS, true peak -2.4 dBFS |

Narration is Kokoro `am_onyx`. Visuals are original code-drawn animations; the type is Arial and Menlo (macOS system fonts); colours are tagged BT.709.

## Records in this folder

`TOPIC-DECISION.md`, `ANGLE.md`, `READ-ALOUD.md` and `READ-ALOUD-SHORT.md` (the narration), `beat_sheet.json` and `beat_sheet-short.json` (narration, picture cues and measured timing), `FACTCHECK.md`, `MEASUREMENTS.md` with its code and results in `experiment/`, `PEDAGOGY.md`, `FRICTIONAL.md`, `PROOF-REVIEW.md`.

## Links

| | Link |
|---|---|
| Long film (YouTube) | <!-- YOUTUBE_LINK_LONG --> (when published on YouTube, this placeholder will be updated) |
| Short (YouTube) | <!-- YOUTUBE_LINK_SHORT --> (when published on YouTube, this placeholder will be updated) |
