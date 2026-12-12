# How Much Power, Really? — Vikhyat R

Data centers, estimated vs projected. An explainer for data-center electricity use, built on two
primary reports — Lawrence Berkeley National Laboratory's *2024 United States Data Center Energy
Usage Report* (December 2024) and the International Energy Agency's *Energy and AI* (April 2025):
past figures are modelled estimates, future figures are scenario ranges, and the ranges are wide for
stated reasons. Describes; does not advocate.

12 beats · TBD · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** How much electricity do data centers use, and how sure is anyone about it?

**What I built.** A 12-beat explainer that keeps every number to its source and year: US data
centers flat at about 60 TWh in 2014–2016, then rising to 176 TWh — 4.4% of US electricity — in
2023 (LBNL); the reports' own statement that these are modelled, "not measured data" (IEA); LBNL's
2028 range of 325–580 TWh (6.7–12.0%) and the four levers that make it wide (accelerator shipments,
how hard and how long AI servers run, cooling); IEA's world estimate of ~415 TWh in 2024 and its
separate US figure of ~180 TWh for 2024; IEA's 2030 base case of ~945 TWh and its other cases from
~670 to over 1,260 TWh; and LBNL's 2016 report, whose scenarios "did not capture the rise of AI".

**Observed result.** Past figures are estimates, future ones are ranges. When a headline gives one
number, ask which end of the range it's from, and which year.

## Human and AI work

**My decisions:** choosing model collapse and data-center power from the topic list; the voice and register.

**AI tools:** Claude Code (Opus 5.5) for research, `FACTCHECK.md`, the script, the Manim scenes and
the build. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** "measured" for any historical figure — both reports call them
estimates, so the subtitle says "Estimated vs Projected"; mixing LBNL's 176 TWh (2023) with IEA's
~180 TWh (2024) as if one number; water, which LBNL covers but which needs its own reel; news
coverage as a source.

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim, quoted from the reports, plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py`, `render_remotion_win.py` | Portrait generator; Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

Generated from `tools/reels_nov10.py`.

## Reproduce

Same steps as `hai-word-clock` — see its README, including `--height 3840` on both portrait
steps and running builds one at a time (`tools/pipeline_seq.sh`, with `tools/stay_awake.ps1`).
Pass every reel to `pipeline_seq.sh` with a suffix (`<reel>:land`, `<reel>/vertical:portrait`).

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT` were
never lowered.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.5×, 5.0× | 4.7×, 5.1× |
| Gate V on the clean master | pass (the master is only written if it passes) | pass (same) |
| Every cue on its word, every scene its exact length | 38 cues, 0 late | 38 cues, 0 late |
| No narrated beat opens on a blank frame | yes (least ink 0.35 s in: 0.09%) | yes (least ink 0.35 s in: 0.20%) |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The 9:16 opener's title is "How Much Power?"** — the Composer opener doesn't wrap, and the full
   title is longer than "Hidden Instructions", which was already the limit at 2160 px. The outro card
   has the full title on two lines.
2. **The portrait review cut fails Gate V on every frame** — the toolkit's burned-in beat label crosses
   the bottom safe edge at 2160 px. The clean master carries no labels and passes.
3. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
4. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
5. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
6. **Straight lines join reported years** on the charts (the source line says so); they are not
   year-by-year data.
