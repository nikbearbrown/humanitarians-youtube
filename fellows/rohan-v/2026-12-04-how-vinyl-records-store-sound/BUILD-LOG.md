# BUILD-LOG — "How Vinyl Records Store Sound"

What broke, what it cost, and what changed because of it. Built 2026-12-03 for the week of 30 Nov – 4 Dec (the reel
is dated 4 Dec), alongside this week's passwords reel. Rohan V. asked for a variety of topics, then for audio ones
too, picked this one, asked for HyperFrames again and asked to skip the slides for now. Hours: 20 for the week (Rohan's own figure, given 2026-12-03). B01–B06 are HyperFrames compositions with three.js scenes; B00, B07 and B08 are the channel's Remotion cards.

## 1 — Evidence: a simulated record, cut and played back

There is no lathe, vinyl or stylus here, so `vinyl.py` builds each part and measures it. A synthetic pop track at
96 kHz, stereo, 9.6 s (C–Am–F–G at 100 bpm; bass, kick, snare and melody in the middle, chords spread a little, hats
a little right), Western in style per Rohan's standing preference for STEM test material, is "cut" as groove
velocity through the RIAA cutting curve built from its three time constants (3180, 318 and 75 µs, turnovers 50.05,
500.49 and 2122.07 Hz), with one extra pole far above hearing only so the digital cutting filter is realisable. The
groove's swing is the integral of its velocity (99.9th percentile). Stereo is split as sideways = (L+R)/2 and up and
down = (L−R)/2. Groove noise is white noise in groove velocity at 3% of the music's level, deliberately far louder
than a real record's. The spiral is geometry: one 20-minute side at 33⅓ rpm at a uniform pitch from a 146 mm to a
60.3 mm radius. Seeded (1204 for the track's hats and snare, 42 for the noise); NumPy and SciPy.

What the run measured (`evidence/run.log`, `evidence/results.json`):

- **The curve**: cutting response against 1 kHz −19.27 dB at 20 Hz, −13.09 at 100 Hz, +13.73 at 10 kHz, +19.62 at
  20 kHz; the playback curve is its mirror image.
- **Why cut the bass**: cut flat, the groove swings 7.1 times wider (7.11) than cut with the curve, at the same level
  at 1 kHz.
- **Why boost the treble**: with the RIAA round trip, the groove hiss above 2 kHz is 11.0 dB quieter than with no EQ;
  whole-band signal-to-noise 32.8 dB against 26.2 dB (+6.6 dB).
- **Stereo**: with the bass in the middle, the up-and-down swing is 1.9% of the sideways (0.019); with the bass moved
  to the left speaker (1.4× in the left channel only), it grows 24.2 times, to 59% of the sideways.
- **The spiral**: 667 turns, 129 µm between grooves on average, 432 m of groove; 0.51 m/s past the needle outside
  and 0.21 m/s inside (2.42 times slower); one wiggle of 1 kHz is 0.51 mm long outside and 0.21 mm inside (10 kHz:
  51 µm and 21 µm).

Sanity checks on the run, and what they changed:

- **Two stereo numbers on different measures.** The log's "6% … by level" is the RMS of L−R over L+R before the
  cutting curve (0.055); the "24 times" is the swing after it. Spoken together they implied 6% × 24 ≈ 144% of the
  sideways, where the run measures 59%. Found by the fact check (§2); the narration now uses the swing for both
  (1.9%, said as "two percent"; 24 times; 59%, said as "more than half"). The 59% is against the bass-left sideways
  swing, which is smaller than the centred one because only 0.7 of the bass now reaches the sum (FACTCHECK,
  "Stereo").
- **The filters drift in the top octave.** The exact curves are computed from the time constants; the digital filters
  used for the audio land at +20.13 dB (cut) and −20.99 dB (play) at 20 kHz, a round trip within 0.86 dB, from the
  extra pole and the bilinear transform. Nothing spoken depends on that octave except the 2–20 kHz hiss band, which is
  measured through these same filters.
- **Only the band is claimed.** The 11.0 dB is the 2–20 kHz band; the whole-band gain is smaller (+6.6 dB) and is not
  spoken.
- **The noise is far too loud on purpose.** 32.8 dB signal-to-noise after the curve, against an LP's "about 70
  decibels" of dynamic range (fact sheet §5); B05 says so before the clips play.
- **The spiral is an idealisation.** A uniform pitch with no lead-in or lead-out; real lathes use variable pitch, so
  a real side's groove length differs. B01 says "in my simulation".
- **What is not modelled.** No stylus shape, tracing, wear, groove-wall contact or real surface noise; the run
  computes the inner wavelengths, not the detail lost, which is why B06 says the last song "can" lose detail.

The 3D groove stretch in `evidence/scene.json` is 40 ms of the track from 2.4 s, RIAA-cut (`lat`, `vert`) and cut
flat (`lat_flat`), 160 points (every 24th sample; `vinyl.py`'s comment says every 4th, the code's step is 24),
normalised to the RIAA sideways swing.

## 2 — Script

Nine beats, authored by `author_sheet.py` into `beat_sheet.json` and `cues.json`; later edits went into the sheet.
Every spoken number is the run's (B01–B04, B06) or from `week-15/_research/facts-vinyl.md` (nineteen decibels at
20 Hz; RIAA, 1954; 33⅓ rpm). Each measured number is introduced with "in my simulation", "on my test track" or "my
groove". No person is named (fellows-repo rule); RIAA is named as the organisation whose curve it is. The name is
spelled phonetically in the narration, "Row-Haan"; "Rohan V." on screen. The title is plain: "How Vinyl Records Store
Sound"; the handoff name is `Vinyl_RohanV`.

The fact-check pass (an independent Claude agent, against the fact sheet and `evidence/`; FACTCHECK) held three
claims; all were re-voiced as proposed and are now CORRECTED:

- **B01 (row 8).** "… and the needle riding in it follows every bump" said more than the run, which models no
  stylus, and more than the sources (a rounded stylus cannot exactly follow a groove cut by a sharp chisel). Now
  "… and the needle riding in it traces that wiggle". The `bump` cue was re-anchored to "traces that wiggle".
- **B02 (row 14).** "On my test track, the up-and-down motion was just six percent of the sideways. Move the bass to
  one speaker, and it swings twenty-four times further." Now "On my test track, the up-and-down swing was just two
  percent of the sideways. Move the bass to one speaker, and that swing grows twenty-four times, to more than half the
  sideways." (results.json `stereo` 0.019 and 0.59). The `six` cue keeps its name and now anchors on "two percent";
  the HUD shows 1.9%.
- **B04 (row 23).** "Your record player does the exact opposite: …" Now "On playback, the phono stage does the exact
  opposite: bass back up, treble back down." The phono stage is often in the amplifier or a separate box, and B07's
  "proper phono stage" now has something to point back to. The `opposite` cue still resolves.

GATE F (`factcheck_check.py`) is clean on the re-voiced sheet. The B01–B06 visuals were not built when the fact check
ran, so their on-screen strings were not part of it (see FEEDBACK question 2 on B03's card).

## 3 — Audio, and the listening clips

- **Narration**: Kokoro `af_bella`, nine beats, all aligned by `align.py` with 0 fallbacks (`_audio.log`); all 45 cue
  anchors in `cues.json` resolved. B05's narration is 6.02 s.
- **The listening clips** (`mix_listen.py`, run by `bash ../run_audio.sh <reel>` after `align.py` and before
  `sync_cues.py`): B05's narration, then a 0.6 s pause, then the first 6.0 s of `flat.wav` (the track with the same
  groove noise, no EQ), 0.7 s, the first 6.0 s of `riaa.wav` (cut with the curve, groove noise, played back with the
  curve), then a 0.8 s tail; each clip fades in over 0.02 s and out over its last 0.4 s, since it is cut mid-music.
  Both clips get one gain, −4.4 dB, the one that sets `flat.wav` to the narration's RMS level, so the hiss drop is
  not levelled away (each file was peak-normalised by `vinyl.py` when written). Stereo, 48 kHz, 192 kbit/s like the
  rest of the series. The mixed file `mp3/beat-B05-listen.mp3` became B05's `audio_file`; the beat was re-measured at
  20.12 s, and the two windows (6.616–12.616 and 13.316–19.316 s) went into the beat's `listen_clips` and
  `props.listen`, which B05's scene uses to switch the hiss grains and the "NOW PLAYING" card.
- `run_audio.sh` then writes `props.durationSeconds` into every beat, so each scene plays on its measured clock.
  Nine beats, 136.32 s in all.

## 4 — HyperFrames + three.js build

Rohan asked for HyperFrames again. three.js 0.187.0 (MIT; the version approved in week 12) is vendored in
`week-15/_vendor` and ships inside this folder as `hyperframes/assets/three.module.min.js` and `three.core.min.js`,
with its licence as `three-LICENSE.txt`.

- **One composition per beat and aspect**: `hyperframes/B0x-l.html` (3840×2160) and `B0x-v.html` (2160×3840),
  written by `build_hf.py` with the shared week kit (`week-15/_kit/`: `hfkit.py`, `hfparts.py`, `kit3.js`, the
  week-14 kit carried over unchanged); `build_hf.py` copies `kit3.js` into `hyperframes/assets/` only when it has
  changed (file times drive re-renders). Each page has a WebGL canvas drawn by `hyperframes/scenes/B0x.js` through
  `assets/kit3.js` and this reel's `scenes/_vin.js`, and an HTML HUD revealed by a paused GSAP timeline on the beat's
  word-clock cues.
- **Seek-safe**: every three.js frame is drawn from timeline time alone: no clocks, no `requestAnimationFrame`,
  seeded randomness only.
- **New for this reel, `scenes/_vin.js`**: `stage`, `disc` (the record, its face a painted spiral texture),
  `spiralPts`, `groovePts` (sideways and up-and-down swing at one scale) and `needle`.
- **The bass-left groove stretch.** `scene.json` holds the groove stretch with the bass in the middle only; B02's
  morph needs the bass-left version too. `build_hf.py` (`bass_left()`) re-makes it by importing `vinyl.py` and using
  its own `filters()`, `track()` and swing, the same 40 ms slice from 2.4 s at every 24th sample, and the same scale.
  Before using it, it re-makes the centred stretch the same way and asserts that it matches `scene.json`'s `lat`
  (to 2e-4), so the two stretches B02 morphs between come from one code path.
- **Design decisions**: "the listening room" (warm black, a black record with a lit groove and a rust-red label);
  sideways swing amber, up-and-down cyan, the cutting curve rose, the playback curve mint and hiss warm grey
  throughout, in 3D and in the HUD. Drawn, not measured: the spiral has 30 turns (the simulated side has 667), groove
  widths are exaggerated so the wiggle can be seen, and B06's record turns at 0.55 radians a second where 33⅓ rpm
  would be 3.5; its two 1 kHz wiggles are drawn to the run's 2.42 ratio. B04's and B05's hiss grains dim by the
  measured 11 dB (amplitude × 0.28); that is a picture of the number, not a measurement of the clips.
- **Data**: the HUD numbers come from `evidence/results.json`; the curves are its 120-point `curve`; the groove
  stretches are `scene.json`'s and the bass-left pair above.
- Rendered by `build_hf.py --render` (or `week-15/render_hf.sh`) into `media/B0x.mp4` (16:9) and
  `pantry/B0x-916.mp4` (9:16), where the Brutalist compiler picks them up like any beat clip. Temporary frames go to
  `D:/Rohan/Claude/HyperFrames/tmp`, never C:.

## 5 — Snapshot review fixes

Snapshots of every beat in both aspects (`_snap/`, `../snap.sh`) were looked at before the 4K renders. What they
found, and the fix:

- **The record was nearly invisible from above.** On the warm-black stage the black disc and its painted grooves
  barely read. The groove texture was brightened and is now also the disc's emissive map (`_vin.js` `disc`); B06,
  which looks straight down on the record, lights it more (emissive intensity 1.3).
- **B06's speed marks and 1 kHz wiggles were too small** to read at the snapshot scale; both were enlarged.
- **Phone text past the safe band.** On the phone, B02's and B03's HUD columns ran past the 0.86 line of the frame
  height. Their labels were shortened: B02 "WHAT BOTH SHARE", "THE DIFFERENCE", "UP-DOWN VS SIDEWAYS", "UP-DOWN · NOW
  59%"; B03 "AT 20 Hz", "AT 20 kHz", "STANDARDISED", "WIDER WITHOUT IT". `_kit/inkfloor.py` (the lowest bright row of
  every snapshot frame, phone limit 0.865, landscape 0.935) then reported OVER: 0.
- B05's "NOISE SET FAR LOUDER THAN A REAL RECORD'S" card is landscape only; on the phone the narration carries it.

The phone layout follows Rohan's rule from week 11: no overlapping panels or text on the phone; if it doesn't fit,
remove text from the bottom and use the room to space the panels.

**Clip gate exemption.** As for week 14, this reel's composition names (`HyperFrames:groove`, `stereo`, `cut`,
`play`, `inner`; `listen` was already there from week 13) were added to GATE T's exemption list in the brutalist.art
checkout's `runtime/scripts/type_check.py`, with the same reason: the live WebGL stage's grooves, curves and hiss
grains read as sub-floor text runs, while the HUD text is set at ≥ 0.9× the label size and the labels are checked by
eye on contact sheets and by `inkfloor.py`. The change is local and has not been pushed.

## Finals (filled after ./art final)

**Fixes found by Gate V on the finals and by the clip pre-check (each re-rendered):**
- B01, both cuts: the clip pre-check found the HUD region empty at 50% of the beat; the side panel (667 turns,
  432 m) now appears 1.0 s before "side".
- B03: the HUD card under "1954" read "ONE CURVE FOR EVERY RECORD" (phone "EVERY RECORD"). FACTCHECK lists "that
  every label used the RIAA curve from 1954" under *Not claimed*, so it now reads "THE RIAA CURVE · STANDARDISED
  THAT YEAR" (phone "STANDARDISED").
- B05: the WITH RIAA row and the spark said "same noise". `vinyl.py` puts the same groove noise, at the same level, on
  both grooves, but in the RIAA path the playback curve then filters it, so what is heard is not the same noise. Both
  now say "same noise level".
- **Stale phone clips.** `./art vertical` copies the pantry clips into `vertical/media/` once, when it builds the
  phone sheet; a pantry clip re-rendered later is not copied again. The QR phone final was the first to be refused
  for it: Gate V reported the B03 and B05 problems that had already been fixed, because `vertical/media/` still held
  the 18:08 and 18:23 clips. Every pantry clip of the four reels was then compared byte for byte with its
  `vertical/media/` copy; the five that differed (QR B03 and B05, MIDI B02, passwords B03, vinyl B01) were copied
  across, their prepared `vertical/clips/` copies deleted, and the phone finals run again. Landscape clips are
  written straight into `media/`, so they were not affected.

**Finals** (`./art final <reel> --height 2160 --out <reel>`, `./art final <reel>/vertical --height 3840 --out
<reel>/vertical`):

| Cut | File | Size | Duration | SHA-256 | Receipt |
|---|---|---|---|---|---|
| 16:9 | `vinyl-explainer.mp4` | 78.9 MB | 136.46 s | `a5f1ba757e64b034cf54a424ad623368649c5dcfbf1eb9b5a0ebd1202868487f` | ready, 2026-12-04 03:55 UTC |
| 9:16 | `vertical/vinyl-explainer-vertical.mp4` | 63.2 MB | 136.46 s | `8c206adaa8856b56bbf8dd09854df565e848aaaccdb43d0cfa057fe6884eff56` | ready, 2026-12-04 04:04 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`), with title + HUD contrast regions declared on B01–B06. QC sheets (one frame per beat at 85%
of the beat): [`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).
