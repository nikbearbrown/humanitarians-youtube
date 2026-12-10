# The Word Clock — Vikhyat R

How the voice in these videos lines up with the pictures. A workflow explainer for
the audio-first, word-synced pipeline behind my reels: synthesise the narration,
timestamp every word, schedule each animation on its word, pad each scene to the
frame — and the one failure no automated check caught.

12 beats · 2:10 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed in the opening line and on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Can the word-sync workflow I built be explained plainly enough that
another fellow could use it, and is its accuracy something I can show rather than claim?

**What I built.** A 12-beat explainer built mostly from this toolkit's own files and
my build logs, with real data on screen: B05's table is the word clock for that very
sentence, read from `words.json`; B08's rows are real lines from the weather reel's
sync log.

**Observed result.** 198 cues across the previous two reels, none late by a frame —
and one real failure (empty frames while the voice spoke) that only looking at the
finished video caught. The reel shows both.

## Human and AI work

**My decisions:** the topic; that the reel must show measured evidence, not adjectives;
keeping the failure beat in; the voice and register.

**AI tools:** Claude Code (Opus 5) for the script, `FACTCHECK.md`, the Manim scenes,
the word clock, the pre-check and the sequential build pipeline. Narration is Kokoro
TTS, local and free. No generative image or video.

**What I rejected or corrected:** an example that was inaudible when spoken ("heard
Aardvark as art vark") — now "misspelled Aardvark" with the spelling on screen; and
claims that do not apply to these files (Whisper accuracy figures, hosted Kokoro pricing).

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim — mostly `file:line` and build records — plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py` | Generates `vertical/scenes.py`; re-run after any scene edit |
| `render_remotion_win.py` | Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

## Reproduce

```
python3 runtime/scripts/generate_audio_kokoro.py <reel>
python3 runtime/scripts/align.py <reel>
python3 render_remotion_win.py <reel>
bash runtime/scripts/run.sh <reel>
./art final <reel> --out <dir>

./art vertical <reel>
python3 make_vertical.py <reel>
python3 render_remotion_win.py <reel>/vertical
bash runtime/scripts/run.sh <reel>/vertical --height 3840
./art final <reel>/vertical --height 3840 --out <dir>
```

**Run builds one at a time on a 16 GB machine.** `compile.py`'s assembly ffmpeg holds
~6 GB at 4K; overlapping it with other renders kills ffmpeg mid-pipe. Windows also needs
a `python3` shim, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` and `ART_NO_DRAWTEXT=1`.

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT`
were never lowered.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip of the same frame | 4.8×–6.7× | 4.6×–5.3× |
| Gate V on the clean master | pass (0 blockers, 0 majors) | pass (0 blockers, 0 majors) |
| Every cue on its word, every scene its exact length | 41 cues, 0 late | 41 cues, 0 late |
| No beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The portrait review cut fails Gate V on every frame** — the toolkit's per-beat label
   is wider than `BURN_IN_EXCLUDE` at 2160 px. The clean master carries no labels and passes.
2. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all
   scene code stays in this folder and nothing in the toolkit tree is modified.
3. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
4. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
