# BUILD-LOG — "How MIDI Works"

What broke, what it cost, and what changed because of it. Built 2026-12-03 for the week of 2026-11-23 to
2026-11-27 (late: built 2026-12-03), in `week-14/` alongside the QR-code reel. Rohan V. asked for topic ideas with
variety, then for audio-related ones too, and picked "How MIDI works"; he asked to use HyperFrames again, to skip the
slides for now, and that the late week be made too. Hours: 20 for the week (Rohan's own figure, given 2026-12-03). B01–B06 are HyperFrames
compositions with three.js scenes; B00, B07 and B08 are the channel's Remotion cards.

## 1 — Evidence: a MIDI file written by hand, read back, timed and played

`midi.py` builds each part from the spec and measures it. An original 8-bar tune in C major at 120 BPM (Western in
style per Rohan's standing preference for STEM test material): a melody, a bass, a chord pad on C Am F G C Am G C,
and kick, snare and hi-hat. It is written as a format-1 Standard MIDI File byte by byte (480 ticks per quarter note,
running status on): track 0 holds the tempo and time signature, then melody on channel 1, bass on 2, pad on 3 and
drums on 10. My own parser reads the file back; the cable timings are arithmetic from 31.25 kbit/s and 10 bits a byte;
the edits rebuild the file with one setting changed and compare it byte for byte; and the parsed notes are rendered
offline at 44.1 kHz by my own maths-only instruments (no samples): a soft electric piano or a bright pluck for the
melody, with the same bass, pad and drums in both. Deterministic (the drum noise is seeded by its note number);
NumPy and SciPy.

What the run measured (`evidence/run.log`):

- **The file**: 1,348 bytes (format 1, 5 tracks, 480 ticks per quarter note), 313 channel messages, 155 notes, 15.99 s
  at 120 BPM; without running status it would be 1,444 bytes. Parser round trip (melody: start tick, note,
  velocity): identical.
- **The first Note On** in the melody track: `90 40 60` (Note On, channel 1; note 64; velocity 96). Header bytes
  `4D 54 68 64 00 00 00 06 00 01 00 05 01 E0`.
- **Against audio**: the same 15.99 s as CD-quality audio (44.1 kHz, 16-bit, stereo WAV) is 2,820,608 bytes, 2,092
  times the MIDI file.
- **The wire**: 320 µs a byte; a Note On is 3 bytes, 960 µs. A 4-note chord pressed at once arrives note by note at
  960, 1,920, 2,880 and 3,840 µs with full messages (the last 2.88 ms after the first); with running status at 960,
  1,600, 2,240 and 2,880 µs. The whole song on one cable (one running-status stream, for simplicity): note-on delay
  median 1.6 ms, worst 7.68 ms. Neither of the whole-song figures is spoken.
- **Edits**: tempo 120 → 160 BPM changes 3 bytes of the file (the song goes from 15.99 s to 11.99 s); a different
  melody instrument number (4 → 81) changes 1 byte. Both files are the same length as the original.
- **Two instruments, one file**: `piano.wav` and `pluck.wav`, 17.19 s each.
- **Velocity in my piano**: the same C at velocity 110 is 14.1 dB louder than at velocity 40. This describes my
  instrument only, so it is not spoken or shown (velocity is not volume).

Sanity checks on the run, and what they changed:

- **The file is real.** The parser is independent of the writer (it reads delta times, running status and meta
  events from the bytes), and the melody comes back identical; the hex shown in B01 and B04 is `tune.mid`'s own.
- **The chord gap matches the narration's model.** The run logs "last note 2.88 ms after the press" with running
  status; the narration's "just under three milliseconds after the first" is the full 3-byte figure (3,840 − 960 =
  2,880 µs). B03 draws full 3-byte messages and labels its stat "LAST NOTE AFTER THE FIRST", so picture and words
  agree (FACTCHECK row 25).
- **The edits are measured, not assumed.** Each edit rebuilds the whole file and counts differing bytes; a count is
  only reported when the two files are the same length.
- **The renderer ignores the program number.** B04 counts the bytes of an instrument change; B05's two sounds are
  chosen in code. FACTCHECK says so, and the film doesn't claim the file picked the sound.

## 2 — Script

Nine beats, authored by `author_sheet.py` into `beat_sheet.json` and `cues.json`; later edits went into the sheet
and `cues.json` (see §3). Every spoken number is the run's (B02–B04) or from `week-14/_research/facts-midi.md`
(0–127; middle C is 60; 31,250 bits a second; 320 µs; 1981; January 1983). Each measured number is introduced with
"I wrote", "my tune" or "instruments I made". No person is named (fellows-repo rule): B06 names the two companies
whose synths played together. The name is spelled phonetically in the narration, "Row-Haan"; "Rohan V." on screen.
The title is plain: "How MIDI Works"; the slug is `midi-explainer` and the handoff name `MIDI_RohanV`.

The fact-check pass (an independent Claude agent, against the fact sheet and `evidence/`; FACTCHECK) held one
claim, and took one optional wording:

- **B01 (row 12).** "note on, which key, and how hard you hit it, each from zero to one hundred and twenty-seven"
  put the status byte in the 0–127 range; status bytes run 128–255 (Note On on channel 1 is 144, `0x90`). Now "note
  on, then which key and how hard you hit it, both from zero to one hundred and twenty-seven". Every B01 cue still
  resolves. CORRECTED.
- **B07 (row 35).** "a free music app" → "a free music-making app".

FACTCHECK now holds no UNVERIFIED row (GATE F clean).

## 3 — Audio, and the listening clips

- **Narration**: Kokoro `af_bella`, nine beats, all aligned by `align.py` with 0 fallbacks (`_audio.log`). B05's
  narration is 5.50 s.
- **A cue that wasn't in the narration.** The first `sync_cues.py` run reported `B04: NOT FOUND -> swap='Swapping the
  melody'` (1 anchor unresolved): the narration says "melody's", so the anchor's last word never matched. The
  anchor in `cues.json` was changed to "Swapping the" and `sync_cues.py` re-run; `swap` now resolves at 0.790 of
  B04 (11.17 s). All 47 cue anchors resolve. `author_sheet.py` was not re-run to make the fix: after the audio it
  would overwrite the sheet's audio fields.
- **The listening clips** (`mix_listen.py`, run by `bash ../run_audio.sh <reel>` after `align.py` and before
  `sync_cues.py`): B05's narration, then a 0.6 s pause, then the first four bars (8.0 s) of `piano.wav`, 0.7 s, the
  first four bars of `pluck.wav`, then a 0.8 s tail. Each clip is exactly as `midi.py` rendered it apart from a
  0.02 s fade-in and a 0.4 s fade-out (the clips are cut mid-music), each set to the narration's RMS level (−4.9 and
  −3.6 dB). Stereo, 48 kHz, 192 kbit/s like the rest of the series; the mono renders play in both ears. The mixed
  file `mp3/beat-B05-listen.mp3` became B05's `audio_file`; the beat was re-measured at 23.60 s, and the two windows
  (6.104–14.104 and 14.804–22.804 s) went into the beat's `listen_clips` and `props.listen`, which B05's scene uses to
  sweep the playhead in real time.
- `run_audio.sh` then writes `props.durationSeconds` into every beat, so each scene plays on its measured clock.
  Nine beats, 134.49 s in all.

## 4 — HyperFrames + three.js build

Rohan asked for HyperFrames again. three.js 0.187.0 (MIT; the version approved in week 12) is vendored in
`week-14/_vendor` and ships inside this folder as `hyperframes/assets/three.module.min.js` and `three.core.min.js`,
with its licence as `three-LICENSE.txt`.

- **One composition per beat and aspect**: `hyperframes/B0x-l.html` (3840×2160) and `B0x-v.html` (2160×3840),
  written by `build_hf.py` with the shared week kit (`week-14/_kit/`: `hfkit.py`, `hfparts.py`, `kit3.js`,
  `add_qc.py`, `vertical_strings.py`); `build_hf.py` copies `kit3.js` into `hyperframes/assets/` only when it has
  changed (file times drive re-renders). Each page has a WebGL canvas drawn by `hyperframes/scenes/B0x.js` (with this
  reel's shared `scenes/_midi.js`) through `assets/kit3.js`, and an HTML HUD revealed by a paused GSAP timeline on
  the beat's word-clock cues.
- **Seek-safe**: every three.js frame is drawn from timeline time alone: no clocks, no `requestAnimationFrame`,
  seeded randomness only.
- **This reel's scene helpers** (`scenes/_midi.js`): `roll` (the tune as a player-piano roll, drums on their own
  strip), `reveal`, `keyboard` (a two-octave 3D keyboard for B01) and `stage`.
- **Design decisions**: "a sequencer at night" (deep teal-black); melody lime, bass orange, chords sky blue and drums
  rose throughout, in 3D and in the HUD; message bytes as amber chips. B01's middle-C message is a labelled example
  next to the tune's own first message. B03's wire time is stretched about 600 times (0.6 s of film per millisecond
  on the wire). B04's tiles are the first 200 bytes of `tune.mid`. B06's synths and devices are plain boxes, with no
  brand marks.
- **Data**: the HUD numbers come from `evidence/scene.json` and `results.json`; the tempo and program bytes B04
  changes are found in the file's own bytes by `build_hf.py` (the `FF 51 03` tempo event and the first `C0`).
- **A builder that broke.** A Python f-string split across lines broke the B02 builder: the continuation line
  needed to be an f-string too.
- Rendered by `build_hf.py --render` into `media/B0x.mp4` (16:9) and `pantry/B0x-916.mp4` (9:16), where the
  Brutalist compiler picks them up like any beat clip. Temporary frames go to `D:/Rohan/Claude/HyperFrames/tmp`,
  never C:.

## 5 — Snapshot review fixes

Snapshots of every beat in both aspects (`_snap/`, `../snap.sh`) were looked at before the 4K renders. What they
found, and the fix:

- **B03's two MIDI boxes were invisible** on the dark stage. They were brightened and moved out to ±3.9, at the two
  ends of the cable.
- **The bass hid the pads on the piano roll** where the two shared a key. Each part is now nudged apart on the roll
  (melody +0.45, bass −0.45, pads in place; `roll` in `scenes/_midi.js`), so a shared key never overlaps.
- **The phone HUD ran past the 0.86 safe line.** On the phone: B01 dropped "MY TUNE'S FIRST NOTE" (the example
  message carries the idea); B02 dropped the parts key, "155 NOTES · 313 MESSAGES" (the roll itself shows the parts);
  B03 shortened its labels ("PER BYTE · ≈ 1 ms A NOTE"); B04 dropped the "1 BYTE CHANGED" stat (its panel head reads
  "INSTRUMENT · 1 BYTE" instead); B05 dropped the closing "THE NOTES DON'T CHANGE · THE SOUND DOES" panel; B06's cards
  are one line each ("RIVAL MAKERS, ONE LANGUAGE", "SEQUENTIAL CIRCUITS + ROLAND", "USB AND BLUETOOTH").
  `_kit/inkfloor.py` on the snapshots then reported OVER 0.

The phone layout follows Rohan's rule from week 11: no overlapping panels or text on the phone; if it doesn't fit,
remove text from the bottom and use the room to space the panels.

## Renders and gates

All twelve HyperFrames clips were rendered in one pass with HyperFrames 0.8.43 (`week-14/render_hf.sh` →
`hfkit.render`: `-q delivery --workers 2`), 18:09:57 to 18:50:49 (`week-14/_run.log`, exit 0), about 3.4 minutes a
clip: `media/B0x.mp4` at 3840×2160 and `pantry/B0x-916.mp4` at 2160×3840. The render log shows "Timed out closing
browser; forcing browser process shutdown" after some clips; every clip was written.

**Clip pre-check.** Every clip was pre-checked by `week-14/hfgate.py` at 50%, 85% and 97% of its beat (Gate V, GATE T
size / contrast / overlap; frames in `_gate/`). The first pass reported size and overlap FAIL on the HyperFrames
clips: this week's composition names were not yet in the toolkit's GATE T data-image exemption list. The names
were added to the list locally (not pushed), and all 12 clips then passed. Title and HUD contrast regions are declared on B01–B06 in the beat sheet (`qc.contrast_regions`).

## Finals (filled after ./art final)

**Fixes found by Gate V on the finals and by the clip pre-check (each re-rendered):**
- B02 phone: at Gate V's 50% sample the HUD column was underfilled and its region empty. On the phone the byte panel
  now appears on "eight-bar tune" (0.4 s after the cue) and its count starts 0.1 s later. The column then fills on
  its cues (MIDI vs CD bars on "CD-quality", the ratio on "times"): fill 46% at 50%, 74% at 85%, so it is declared
  sparse by design, with that reason. The contrast-region checks are not waived and pass.
- B05 phone: on the first phone final's QC sheet, both listening rows wrapped ("SAME 1,348 BYTES · MY INSTRUMENT" with
  the "1" or "2" alone on the next line). On the phone the rows now read "SAME 1,348 BYTES · INSTRUMENT 1/2" and fit
  on one line; B05's phone clip was re-rendered and the phone final run again (the first one had passed every gate).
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
| 16:9 | `midi-explainer.mp4` | 37.4 MB | 134.62 s | `29d62868341f88940ef38e43303d3e8601ed40bf51d68550f2a99d8b9f9793a2` | ready, 2026-12-04 03:16 UTC |
| 9:16 | `vertical/midi-explainer-vertical.mp4` | 32.2 MB | 134.62 s | `a0c36f20036b058e7a6a69736622890efe1316961fa820f1e53db4bf7991d78f` | ready, 2026-12-04 04:13 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`), with title + HUD contrast regions declared on B01–B06; phone B02 is declared sparse by design (`qc.sparse_by_design`, reason in the beat sheet). QC sheets (one frame per beat at 85%
of the beat): [`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).
