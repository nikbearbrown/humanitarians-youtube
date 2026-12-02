# FACTCHECK.md — hai-word-clock

Every claim that reaches the screen or the narration. Verified 2026-10-03. Most claims
are about this toolkit and these builds, so most sources are files: toolkit paths are
relative to the `brutalist.art` root; build evidence is in this project's own folders.

Verdicts: **SUPPORTED (primary)** · **SUPPORTED (build record)** — measured in my own
builds and logged · **AUTHOR'S FRAMING / REASONING**.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | Narrated by an AI voice | SUPPORTED (build) | Kokoro `am_onyx`, `beat_sheet.json` metadata |
| B00 | Every picture appears on the word that describes it | SUPPORTED (build record) | `_sync/*.json` for this reel: every cue's start equals its anchor word's frame |
| B01 | The script goes into Kokoro, an open text-to-speech model | SUPPORTED (primary) | `runtime/scripts/generate_audio_kokoro.py:3` — "the FREE voice engine (Kokoro-82M via kokoro-onnx)"; [hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M): Apache-licensed weights |
| B01 | 82 million parameters | SUPPORTED (primary) | Kokoro-82M model card: "82 million parameters" |
| B01 | Runs locally, for free | SUPPORTED (primary) | `generate_audio_kokoro.py:6` — "No API"; every run logs `cost $0.00` |
| B01 | One audio file per beat; its length is the clock | SUPPORTED (primary) | `mp3/beat-B*.mp3`; `generate_audio_kokoro.py:15` — "Durations are GROUND TRUTH for all downstream timing" |
| B02 | A scene that comes out short is stretched to fit | SUPPORTED (primary) | `runtime/scripts/compile.py:256` — "slow to fit — never freeze" (`setpts` ratio) |
| B02 | On earlier reels, scenes were slowed about 1.5× | SUPPORTED (build record) | `youtube/hai-4k-three-workflows/scenes.py` header: "compile.py retimes Manim clips ~1.5x"; the five-packages build noted ~1.6× |
| B02 | In time with the beat, out of time with the words inside | AUTHOR'S REASONING | Follows from a uniform stretch: the beat's ends are kept, every internal event moves |
| B03 | A speech-recognition model, faster-whisper, reports when every word starts | SUPPORTED (primary) | `runtime/scripts/align.py:7-8` — "faster-whisper supplies word-level TIMING from each beat's mp3"; [faster-whisper](https://github.com/SYSTRAN/faster-whisper): `word_timestamps=True` |
| B03 | A reimplementation of OpenAI's Whisper | SUPPORTED (primary) | faster-whisper README: "A reimplementation of OpenAI's Whisper model using CTranslate2" |
| B03 | Whisper was trained on 680,000 hours of audio | SUPPORTED (primary) | [Radford et al., arXiv 2212.04356](https://arxiv.org/abs/2212.04356): "scaled to 680,000 hours of multilingual and multitask supervision" |
| B04 | Ours misspelled Aardvark | SUPPORTED (build record) | `hai-ai-weather` B07, transcribed with the `base` model on 2026-09-26: "Cambridge's ArtVark went further" |
| B04 | The words are already known, so the script is aligned onto the transcript and the timings kept | SUPPORTED (primary) | `align.py:7-9` — "we never transcribe blind … SequenceMatcher aligns the KNOWN narration words onto those timestamps" |
| B04 | Missed words are interpolated between neighbours | SUPPORTED (primary) | `align.py:9-10` — "words Whisper missed … interpolate between anchors" |
| B05 | Every word with the exact frame it is spoken on, at 24 fps | SUPPORTED (primary) | `align.py:21` (`startFrame`/`endFrame`), `:40` `ART_FPS_DEFAULT = 24`; `mp3/words.json` |
| B06 | Each animation waits for its word; the scene asks the clock, holds, then plays | SUPPORTED (primary) | `scenes.py`, `Clock.cue()` — waits until the anchor's frame, then plays |
| B07 | Each scene pads itself to its beat's length, rounded up to the next whole frame | SUPPORTED (primary) | `scenes.py`, `Clock.finish()`; the same rounding as `compile.py:387` (`math.ceil(measured * fps) / fps`) |
| B07 | So there is nothing left to stretch | SUPPORTED (primary + build) | `compile.py:254` retimes only within ±5% (`LADDER_RETIME`); scene length equals beat length, so the ratio is 1.0 |
| B08 | Every cue logs when it should have started and when it did | SUPPORTED (primary) | `Clock.cue()` writes `word_s`, `start_s`, `lag_s` to `_sync/<beat>-<w>x<h>.json` |
| B08 | 198 cues across the last two reels, both formats; none late by a single frame | SUPPORTED (build record) | 4K `_sync` logs, `hai-verification-asymmetry` 53 + 53, `hai-ai-weather` 46 + 46; checked 2026-09-27: 0 late, 0 mis-length |
| B09 | The first version left the screen empty for up to 2 s while the narrator spoke | SUPPORTED (build record) | `hai-ai-weather` B05: first anchor at 2.04 s; `hai-verification-asymmetry/FRICTIONAL.md`, 2026-09-27 |
| B09 | Because a scene waited for a word halfway into its sentence | SUPPORTED (build record) | B05's first anchor was "National Hurricane Center", after "In 2025, the US" |
| B09 | None of the toolkit's checks noticed; looking at the finished video did | SUPPORTED (build record) | All gates passed those builds; the gap was found by sampling frames of the finished master (0.0× detail frame at 63.4 s) |
| B10 | Voice first, words timed, pictures second | AUTHOR'S FRAMING | Summary of B01–B07 |
| B10 | Sync is a measurement, not a setting | AUTHOR'S REASONING | The reel's closing argument |

## Cut, and why

| Considered | Why it is not in the reel |
|---|---|
| "Whisper is X% accurate" | Accuracy depends on audio and model size; no figure applies to these files |
| "Kokoro costs under $1 per million characters" | That is the price via a hosted API; here it runs locally for nothing |
| "faster-whisper is up to 4× faster" | True per its README, but irrelevant to how the sync works |
