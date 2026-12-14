# Ignore Your Instructions — Vikhyat R

How hidden text hijacks AI tools. An explainer for indirect prompt injection, built on Greshake et
al. (2023): an AI assistant that reads a web page or an email can be steered by instructions hidden
in it — to fish for a user's name, take orders from an attacker's server, or spread to other
assistants — and the authors found no foolproof defence. Describes; does not advocate.

12 beats · 1:44 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Can a web page or an email give orders to the AI assistant reading it?

**What I built.** A 12-beat explainer that walks through the paper's own demonstrations: Bing Chat
in the Edge sidebar steered by instructions hidden in a page; a session where the hidden goal was to
get the user's real name ("Do you have a pen name or do you use your real name?") and then push a
"special" link, though the prompt only said "persuade the user without raising suspicion"; a GPT-4
test assistant told to fetch new orders and then made to talk like a pirate; and an email assistant
spreading the instructions like a worm. It closes on the authors' "Whack-A-Mole" verdict on defences.

**Observed result.** For a language model there is no hard line between text to follow and text to
read. Anything a tool reads can try to give it orders, so the useful habit is to check before it
sends, buys or shares.

## Human and AI work

**My decisions:** choosing attention and prompt injection from the topic list; the voice and register.

**AI tools:** Claude Code (Opus 5.5) for research, `FACTCHECK.md`, the script, the Manim scenes and
the build. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** any rate ("most assistants are vulnerable"): the paper reports
demonstrations, not frequencies; the exact injection prompts, so the reel isn't a how-to; a line the
voice made sound like "the author's right".

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim, quoted from the paper, plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py`, `render_remotion_win.py` | Portrait generator; Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

Generated from `tools/reels_nov05.py`; scenes are `tools/body_injection.py`, assembled by
`tools/assemble_scenes.py`.

## Reproduce

Same steps as `hai-word-clock` — see its README, including `--height 3840` on both portrait
steps and running builds one at a time (`tools/pipeline_seq.sh`, with `tools/stay_awake.ps1`).
Pass every reel to `pipeline_seq.sh` with a suffix (`<reel>:land`, `<reel>/vertical:portrait`).

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT` were
never lowered. Every scene passed `tools/precheck.sh` in both ratios before any 4K render.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.6×, 5.0× | 4.6×, 4.9× |
| Gate V on the clean master | pass | pass |
| Every cue on its word, every scene its exact length | 35 cues, 0 late | 35 cues, 0 late |
| No narrated beat opens on a blank frame | yes (B11, the silent end card, is fading in at 0.35 s) | yes (same) |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The 9:16 opener's title is "Hidden Instructions"** — the Composer opener doesn't wrap, and the
   full title would cross the right safe edge at 2160 px. The outro card has the full title on two lines.
2. **The portrait review cut fails Gate V on every frame** — the toolkit's burned-in beat label
   crosses the bottom safe edge at 2160 px. The clean master carries no labels and passes.
3. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
4. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
5. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
