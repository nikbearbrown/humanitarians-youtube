# vertical — 9:16 cut

`Mycroft_OmMali_04_12_2026.mp4` — **2160×3840, 24fps**, identical in length to the 16:9
master.

## This is a re-layout, not a crop

Every scene is **one component with two registrations**. The portrait composition is
registered separately in `Root.tsx` under the `916` name and the component detects its
orientation through `useVideoConfig()`, choosing per-orientation values with an
`f(landscape, portrait)` helper. Nothing is scaled down from the landscape frame and
nothing is cropped out of it:

- **B02 is the clearest case.** In landscape it is a four-column table. In portrait it
  becomes **one card per system** — the same four systems and the same three figures,
  re-laid out. A four-column grid at 972px wide would set every figure at a size nobody
  can read, and shrinking the landscape table is exactly the thing this series does not do.
- B03's two intervals keep the full signed scale; the band name, point estimate and range
  stack instead of sitting on one line.
- B05's two outcome cards go from a row to a column.
- B06's bar rows keep their legend column, with the **legend, track and value columns all
  subtracted from the track width in portrait too** — the lesson from week 3.
- Portrait type on B02, B07 and B08 is **set explicitly lower** than landscape rather than
  inherited — weeks 5 and 6 are written into this chassis.

## Audio

The mp3s here are **copies of the landscape mp3s, byte for byte**. `make_vertical.py`
rewires the sheet to the portrait compositions and copies the audio across; it never
regenerates it. One voice, one clock, two pictures.

`make_vertical.py` matches the **registration tuple shape** in `Root.tsx`, not a naming
convention. Do not "simplify" that regex back to a `W<digits>` pattern.

## Compiling

```bash
./art run <reel>/vertical --height 3840
```

The vertical sheet carries `"aspect_ratio": "9:16"`. Passing `--height 2160` here would
give a 1215-wide frame, not a 4K portrait one. Leaving `--height` off entirely would give
720p, which is `compile.py`'s default.

## Verified by looking

Every beat was sampled at ~0.95 of its own duration and read at full resolution, not
probed. The frames worth re-checking after any edit:

- **B03** — the frame the reel turns on. Neither interval may touch the dashed zero rule,
  and no end cap may be mistaken for it. The narrow portrait column is where that gap is
  most likely to close.
- **B07** — the two ablation slivers are 0.1 and 0.4 points against a 17.8-point scale.
  They must render as visible marks and still read as tiny. Portrait has the shortest
  track, so this is where a sliver disappears first.
- **B08** — seven claim/limit pairs, the gate box and three next steps: the densest foot
  in the reel. Read it in 9:16 before 16:9.

Spend: **$0.00**. Never published.
