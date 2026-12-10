# The Answer Key — Vikhyat R

Why AI improves fastest where it can be checked. Recent AI progress has been
concentrated where an answer can be checked automatically — maths and code — and
the reel shows why: the training loop runs on a cheap checker, and where there is
no answer key the loop needs a stand-in that can be gamed. Describes; does not
advocate.

12 beats · 2:15 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Is there an AI trend that is genuinely under-discussed, and can it be
explained from primary sources rather than vendor posts?

**What I built.** A 12-beat explainer on verification asymmetry — RLVR, its limit
in the authors' own words, and where a checker itself fails — with every visual
keyed to the word it illustrates.

**Observed result.** The idea explains two better-known claims at once: why the
METR task-length curve is a software curve, and why multi-step agents fail where
steps cannot be checked.

## Human and AI work

**My decisions:** the topic, after rejecting two earlier candidates; the
fact-check-before-script order; the voice (chosen by ear from five samples); the
"describe, don't advocate" register; every accept/reject on layout.

**AI tools:** Claude Code (Opus 5) for research, `FACTCHECK.md`, the script and
beat sheet, the Manim scenes and the word clock. Narration is Kokoro TTS, local
and free. No generative image or video: every frame is a Manim or Remotion
vector render.

**What I rejected or corrected:** see `FACTCHECK.md` §Cut — "superhuman at code",
the METR curve as a centrepiece, vendor-blog reliability figures, and naming a
lab the source does not name.

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, what appears on screen, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim, plus what was cut and why |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut — a rewrite via `P(landscape, portrait)`, generated from `scenes.py` |
| `make_vertical.py` | Generates `vertical/scenes.py` from `scenes.py`; re-run after any scene edit |
| `render_remotion_win.py` | Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

## How the sync works

`align.py` (toolkit) writes the frame on which every narrated word is spoken to
`mp3/words.json`. Each scene's `Clock` holds every animation until its anchor
word, then pads the scene to the beat's frame-rounded length, so `compile.py`
stretches nothing. Every cue's scheduled time and actual start is logged to
`_sync/<beat>-<w>x<h>.json`. In the 4K renders every cue starts on its word to
the frame, and every scene is exactly its beat's length.

## Reproduce

```
python3 runtime/scripts/generate_audio_kokoro.py <reel>
python3 runtime/scripts/align.py <reel>
python3 render_remotion_win.py <reel>                  # B00, Windows only (in this folder)
bash runtime/scripts/run.sh <reel>
./art final <reel> --out <dir>

./art vertical <reel>
python3 make_vertical.py <reel>                        # vertical/scenes.py from scenes.py (in this folder)
python3 render_remotion_win.py <reel>/vertical
bash runtime/scripts/run.sh <reel>/vertical --height 3840
./art final <reel>/vertical --height 3840 --out <dir>
```

`--height 3840` is required on both portrait steps; without it a 9:16 sheet
compiles at 1216×2160. Windows also needs a `python3` shim, `PYTHONUTF8=1`,
`PYTHONIOENCODING=utf-8` and `ART_NO_DRAWTEXT=1`. Do not run more than three 4K
renders at once on a 16 GB machine.

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and
`ART_STRICT` were never lowered.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip of the same frame | 4.6×–5.4× | 4.7×–5.3× |
| Gate V on the clean master | pass (0 blockers, 0 majors) | pass |
| Every cue on its word | yes, 0-frame lag | yes |
| No beat opens on a blank frame | yes | yes — every opening cue fades in from its first word |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The portrait review cut fails Gate V on every frame.** The toolkit burns a
   per-beat label into review cuts; at 2160 px wide it is wider than
   `BURN_IN_EXCLUDE`, so Gate V reads it as edge-bleed. The clean master carries
   no labels and passes Gate V at full strictness — that is the check that
   counts. Toolkit fix proposed, not applied.
2. **81–83% of beats are Manim graphics**, over the toolkit's ~40% advisory cap
   for one motion language. Deliberate: reel-local Manim keeps all scene code in
   this folder and nothing in the toolkit tree is modified.
3. **Remotion rendered through `render_remotion_win.py`**, because
   `remotion_scenes.py` cannot invoke `npx` on Windows.
4. **No burned-in channel caption on the portrait cut** — at 2160 px it renders
   outside Gate V's mask. The handle is on the outro card in both cuts.
