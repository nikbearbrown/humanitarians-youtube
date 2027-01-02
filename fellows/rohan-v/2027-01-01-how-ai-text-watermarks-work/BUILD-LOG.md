# BUILD-LOG — "How AI Text Watermarks Work"

What broke, what it cost, and what changed because of it. Built 1 Jan 2027 for the week of 28 Dec – 1 Jan, alongside "How Tailscale
Works". B01–B06 are HyperFrames compositions with three.js scenes; B00, B07 and B08 are the channel's Remotion cards.

## 1 — Evidence: marking a real model's text

`watermark.py` runs Qwen2.5-1.5B-Instruct (4-bit, llama.cpp) on this computer and picks every word piece itself from the model's 50
likeliest choices, with or without the lean toward green. Results are in `evidence/run.log` and [MEASUREMENTS](./MEASUREMENTS.txt).

**What broke.**
- The first run crawled: the graphics card wasn't found until its driver file was named directly, as last week.
- The model refused or cut short four topics. Spare topics took their place, by a rule that looks only at length.
- The plan said an AI rewrite removes the mark. It was still found in 71 of 100, because the model copied 69% of its three-word runs. A
  trip through French and a retelling from notes were added, and the film's ending was rewritten around all three.
- One round of word swaps was too noisy (17 in 100, then 33, for the same level). Each level is now ten rounds, 1,000 texts.

**Checks.** Ordinary stories, a wrong key and a novel from 1865 all go through the same checker: no false finds in 350 texts. Every number
was recomputed from the saved texts with the model switched off: identical. The model was then deleted.

## 2 — Script

Written from the run and the sources. `author_sheet.py` wrote the beat sheet (9 beats); FACTCHECK maps every claim.

## 3 — Audio and the word clock

`run_audio.sh`: Kokoro `af_bella`, `align.py`, `sync_cues.py`, then `durationSeconds` into every beat. Durations:
B00 14.74, B01 17.34, B02 17.58, B03 16.26, B04 15.70, B05 15.02, B06 19.99, B07 12.97, B08 5.74 (135.34 s).

## 4 — HyperFrames + three.js build

`build_hf.py` writes 12 compositions (`B01-l.html` … `B06-v.html`); scenes are in `hyperframes/scenes/`. Tiles are real word pieces and real
texts. Palette: green for a green piece or a found mark, rose for a red piece, gold for the key and for anything being edited.

## 5 — Snapshot review fixes

- Phone B01 and B02: the four word labels ran into each other. The cards are spread out and only the two words the narration names are
  labelled; the panel below lists all four.
- Phone B06: the labels over the four blocks collided. They now show the counts.
- Phone B01, B03 and B06: panels nearly touched. Shorter text and smaller numbers give them room.
- B04 ended on tiles too dark to see; they are lighter now.

## 6 — Finals

**Set up before the finals** (every final passed on its first run):
- GATE T §8.6b read the three.js data marks (bars, panes) as boxes overlapping the HUD text. The week's
  compositions were registered as diegetic (`HyperFrames:<comp>`) in the toolkit's `type_check.py`, as in earlier
  weeks.
- The contrast check averages each glass panel's own fill into the text. The boxes sit inside each panel, and every panel was also
  measured on its own; all clean.

**Finals** (`./art final <reel> --height 2160 --out <reel>`, `./art final <reel>/vertical --height 3840 --out
<reel>/vertical`):

| Cut | File | Size | Duration | SHA-256 | Receipt |
|---|---|---|---|---|---|
| 16:9 | `ai-watermark-explainer.mp4` | 36.9 MB | 135.50 s | `f4e3c814b29a1e5d8eecd6d9482ee493b339c20ca6d3cecf431d6539e92a5555` | ready, 2027-01-02 03:39 UTC |
| 9:16 | `vertical/ai-watermark-explainer-vertical.mp4` | 35.3 MB | 135.50 s | `d811baffaaf4a77f45f66fba4618230d6586956f7fc6396d25f012075402204a` | ready, 2027-01-02 03:52 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`; 0 BLOCKER, 0 MAJOR). QC sheets (one frame per beat at 85% of the beat):
[`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).
