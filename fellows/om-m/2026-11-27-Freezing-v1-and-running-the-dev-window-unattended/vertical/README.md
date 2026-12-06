# vertical — 9:16 cut

`Mycroft_OmMali_27_11_2026.mp4` — **2160×3840, 24fps, 229.34s (3:49.3)**, identical in length to the 16:9 master.

## This is a re-layout, not a crop

Every scene is **one component with two registrations**. The portrait composition is
registered separately in `Root.tsx` under the `916` name and the component detects its
orientation through `useVideoConfig()`, choosing per-orientation values with an
`f(landscape, portrait)` helper. Nothing is scaled down from the landscape frame and
nothing is cropped out of it:

- B01's two before/after pairs keep their week legend, with the **label, value and legend
  columns all subtracted from the track width in portrait too** — the lesson from week 3.
- B02's three manifest cards go from a row to a column.
- B05's six bars move their two-line labels **above** each bar rather than beside it.
- B07's split-track labels sit under their own segments at portrait width without
  colliding.
- Portrait type on B05, B07 and B08 is **set explicitly lower** than landscape rather than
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
give a 1215-wide frame, not a 4K portrait one.

## Verified by looking

Every beat was sampled at ~0.95 of its own duration and read at full resolution, not
probed. The two frames worth re-checking after any edit:

- **B03** — the middle bar is 94 of 95, a gap of ~1% of the track width. If that sliver is
  not visible, the beat's argument and B04's reason to exist both disappear. It is visible
  in this cut.
- **B08** — six claim/limit pairs, the gate box and three next steps: the densest foot in
  the reel. Read it in 9:16 before 16:9.

Spend: **$0.00**. Never published.
