# BUILD-LOG — "How Touchscreens Work"

What broke, what it cost, and what changed because of it. Built 23 Dec 2026, late, for the week of 14–18 Dec, alongside
"How ZIP Files Work". B01–B06 are HyperFrames compositions with three.js scenes; B00, B07 and B08 are the channel's
Remotion cards.

## 1 — Evidence: one crossing solved in 3D, then a whole screen

`touchscreen.py` solves Laplace's equation (finite volumes) round one crossing: a 3.6 mm row, a 1.0 mm column, a 0.2 mm
gap, 0.1 mm of glue and 0.55 mm of cover glass, 4.1 mm spacing. The charge on the column is the crossing's signal. It is
solved with nothing on the glass, and with a fingertip, gloves, a protector and a plastic pen, then for fingertip
positions round the crossing. That response, copied to 15 × 32 crossings with 2% noise, is the simulated screen.
Results are in `evidence/run.log` and [MEASUREMENTS](./MEASUREMENTS.txt).

**What broke.** The first run took 4 minutes and then failed: repeated sample positions gave a spline "x must be strictly
increasing" error. The mesh was made lighter where the field is smooth, solves run on 8 workers and are cached, and a
run now takes about a minute. **Checks:** a solver tolerance of 1e-5 against 1e-8 agreed to about five digits, and
earlier runs with a coarser mesh and a larger domain agreed with each other (0.8022 and 0.8024 pF for that geometry).

## 2 — Script

A research pass (`week-17/_research/facts-touchscreen.md`) graded seven claims. It set "around a hundred times a second"
(90 to 150 Hz sourced; 240 Hz not found), corrected water (a drop can push the signal either way) and advised "an
ordinary plastic pen". `author_sheet.py` wrote the beat sheet (9 beats); FACTCHECK maps every claim.

## 3 — Audio and the word clock

`run_audio.sh`: Kokoro `af_bella`, `align.py`, `sync_cues.py`, then `durationSeconds` into every beat. Durations:
B00 9.26, B01 14.87, B02 13.40, B03 15.19, B04 19.01, B05 15.47, B06 16.19, B07 7.06, B08 7.00 (117.45 s).

## 4 — HyperFrames + three.js build

`build_hf.py` writes 12 compositions (`B01-l.html` … `B06-v.html`); scenes are in `hyperframes/scenes/`. Palette: teal
rows, violet columns, amber finger and signal, red for errors and ghosts.

## 5 — Snapshot review fixes

- Wires washed out to grey: they now use an unlit material without tone mapping.
- Grid edges faded into the stage mask: scenes made smaller.
- Labels sat on top of objects: moved beside them. "GLASS" crossed the glass edge and was moved clear of it.
- "109%" for the conductive tip read as a mistake: now "FULL".
- Phone B05: the column totals left the stage; the scene was scaled down and shifted.

## 6 — Finals

**Fixes found by the gates on the finals (each re-rendered or re-run):**
- GATE T §8.6b read the three.js data marks (bars, panes) as boxes overlapping the HUD text. The week's
  compositions were registered as diegetic (`HyperFrames:<comp>`) in the toolkit's `type_check.py`, as in earlier
  weeks.
- Gate V contrast on the phone's B01, B04 and B05: the whole-column box averaged in the glass panel's own fill. The box
  now sits inside the panel, so text is measured against what it is on. This changed the check's box, not the picture.
- "AVERAGE" touched the ring (B04) and "GHOST" sat on the wires (B05): the first was moved, the second got a solid
  background. Both beats were re-rendered in both cuts.
- Phone B07: step 3 wrapped out of its box; the steps were shortened to one line each.
- The phone final was refused once: B07's card had timed out while another final was using the memory. The card was
  rendered on its own and the final re-run.

**Finals** (`./art final <reel> --height 2160 --out <reel>`, `./art final <reel>/vertical --height 3840 --out
<reel>/vertical`):

| Cut | File | Size | Duration | SHA-256 | Receipt |
|---|---|---|---|---|---|
| 16:9 | `touchscreens-explainer.mp4` | 51.5 MB | 117.62 s | `a8cc6ce87a5af4c887601c27d1d3901fc0e1843b1ed3f221b1e2476186071de7` | ready, 2026-12-23 20:51 UTC |
| 9:16 | `vertical/touchscreens-explainer-vertical.mp4` | 45.7 MB | 117.62 s | `57405e9119d475ac99dd508835f713f5bb29c30014fca5465e47617a813975c2` | ready, 2026-12-23 21:11 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`; 0 BLOCKER, 0 MAJOR); one waiver: phone B04 is declared sparse by design, because its numbers arrive on narration cues (54% filled at the halfway sample, 84% by 85% of the beat). QC sheets (one frame per beat at 85% of the beat):
[`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).
