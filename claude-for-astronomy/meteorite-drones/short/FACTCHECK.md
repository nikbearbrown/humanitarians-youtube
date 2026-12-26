# FACTCHECK — Ep. 22, *Fly Higher.*

Every figure spoken or shown in this reel is **computed by this reel's own
code** and asserted before any plate is written. Nothing here is a number
recalled from a paper. Run the check yourself:

```
python -I assets/gen_search.py      # ten asserted claims, then five plates
python -I assets/search.py          # the grade table, printed
```

If any assertion fails the generator raises and **writes no plate at all**,
which is the point: a plate that disagrees with the narration is worse than
no plate.

---

## F1 — The scenario is constructed, and the film says so

The drone, the camera, the 20 km² field, the 6 cm stone and the 15-hour
weather window are a **worked example**, not a report of a particular
recovery. They are chosen to be ordinary: a 1-inch 20 MP sensor
(13.2 mm × 5472 px), an 8.8 mm lens, 1/2000 s, a 15 m/s survey speed cap.
A viewer can check each against a spec sheet. `SOURCES.md` states the same
thing. **No real recovery, team or meteorite is named or implied anywhere in
the reel.**

## F2 — Ground sample distance · C1

`GSD = p · h / f` with `p = 13.2 mm / 5472 = 2.4123 µm`. At `h = 30 m` this
gives **0.822 cm per pixel**, asserted to 1e-6 m. This is the standard
thin-lens photogrammetric relation, not a fit.

## F3 — Pixels on the stone, and the algebra behind B06 · C2

`n = d / GSD = d · f / (p · h)`. Asserted two ways: directly, that a 6 cm
stone is **8.00 px at 27.36 m**; and as a round trip, that
`pixels_on_stone(altitude_for_pixels(n)) == n` for every grade. So the
equation B06 sets is the equation `search.py` evaluates.

**Typography is not a correctness check.** The structured fraction in B06 was
verified against `search.pixels_on_stone()` separately. The grouping is also
load-bearing rather than decorative: read flat as `d f / p h`, the string
claims pixels *grow* with altitude — the opposite of the beat.

**One rounding is visible on screen.** `gsd.png` renders each panel on an
integer sampling grid (`round(n / 0.86)` → 19, 9, 5 cells), so the three
panels are 16.3, 7.7 and 4.3 px across the stone rather than exactly 16, 8
and 4. The labels say 16, 8 and 4. The difference is under half a pixel and
cannot change what the panel shows.

## F4 — The blur limit · C3

A moving camera smears the image by `v · t_exp`. Holding that under one pixel
gives `v ≤ GSD / t_exp`. At 27.36 m and 1/2000 s that is **15.0 m/s**,
asserted to 0.05 m/s — which is also this airframe's own survey cap. The
coincidence is real for *these* numbers and is not a law: a different shutter
moves the crossing. See F6.

## F5 — The scaling claim, and where it stops · C4, C5

Swath is linear in `h`; the blur-limited speed is also linear in `h`; so
ground covered per hour goes as **h²** — asserted as `rate(20)/rate(10) = 4.0`
to 1e-6. Above the airframe cap, speed is constant and the rate is linear —
asserted as `rate(80)/rate(40) = 2.0` to 1e-6.

That reversal is produced by `min(blur_limit, V_MAX)` in `search.py`. It is
not an editorial hedge, and it ships as beat B09 rather than a footnote.

## F6 — The 4× and 2× are exact *for this configuration* — stated honestly

Because the cap lands at 27.36 m, which is also the 8-px altitude, the two
halvings come out at exactly 4.000× and 2.000×. **That exactness is an
artifact of where the grades were placed, not a theorem.** With a different
exposure or speed cap the kink moves and the two ratios are no longer round.
The narration says "four times over" and "only two" because that is what this
configuration gives; it does not claim a general law. B09's claim — *the
second halving is worth less than the first* — is general; the digits are not.

## F7 — The search budget · C6, C7

20 km² at the 8-px altitude: **11.28 flight hours**, inside the 15-hour
window. At the 16-px altitude: **45.12 hours**, 3.0× the window — asserted as
`> 2.9 ×` and as `fits == False`. At 4 px: 5.64 hours.

## F8 — Frames, and why there is a model · C9

Frames are computed from the footprint and the stated overlaps (20 % sidelap,
70 % forward), not guessed: **74,216** at the 8-px altitude, asserted into
[74 000, 74 500]. At 4 s a frame that is **82.5 hours** of looking — asserted
to be more than 5× the window. The spoken "eighty two hours" is the floor of
that figure.

## F9 — The shortlist · C10

At one false positive per thousand frames the model returns **74 candidates**,
asserted into (70, 80). The reel says "74 rocks to walk to — for one stone",
and is explicit that this is a walk, not an answer. The 1-in-1000 rate is a
**stated assumption of the worked example**, not a measured property of any
published classifier; `SOURCES.md` repeats that.

## F10 — Every on-screen coordinate is derived, not eyeballed

The terracotta ring in B03, the ring on the kink in B07, and the three panel
captions in B05 are placed from coordinates the **generator prints**
(`STONE_DX/DY`, `KINK_DX/DY`, `PANEL_DX`), restated as constants in
`scenes.py`. Nothing is positioned by eye over a plate.

## F11 — What the reel does NOT claim

- It does not claim drones have replaced ground searches.
- It does not claim a particular model achieves a particular pixel floor; 16,
  8 and 4 px are **grades of a hypothetical classifier**, used to show a
  conversion.
- It does not claim altitude is the only thing that matters — B10 says
  explicitly that what altitude is worth is set by the airframe and the
  weather, neither of which is in the imagery.
- It does not claim the field prediction is free: the 20 km² is given, and
  the reel is about what you do once you have it.

---

**Fence.** Checked against `ideas.md` Notes and all 21 built episodes. This is
a ground search after the fall: not in-flight detection or orbit prediction
(Ep. 08), not image reconstruction (Ep. 09), not survey scheduling (Ep. 17),
not crater counting (Ep. 18), not a decision rule on a repeating stream
(Ep. 21). No number, plate or source is shared with any earlier episode.
