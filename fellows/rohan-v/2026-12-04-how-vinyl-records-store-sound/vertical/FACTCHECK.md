# FACTCHECK — How Vinyl Records Store Sound

Status: claims checked 2026-12-04 by an independent fact-check agent (Claude Code) against
`week-15/_research/facts-vinyl.md`, `vinyl.py`, `evidence/run.log` and `evidence/results.json`; 3 claims held
UNVERIFIED (rows 8, 14 and 23) and re-voiced as proposed (now CORRECTED); Rohan V.'s review of the 4K finals still to come.

Every spoken claim, plus the on-screen strings of B00, B07 and B08 (B01–B06 visuals not built at check time, so
their narration only), its source, and its verdict. "The run" means `vinyl.py` → `evidence/run.log` /
`evidence/results.json` / `evidence/scene.json`. It is a **simulation**, not a record: no lathe, no vinyl, no stylus.
A synthetic Western pop track (C–Am–F–G, 100 bpm, 9.6 s, stereo, 96 kHz; bass, kick, snare and melody centred,
chords spread a little, hats a little right) is "cut" as groove velocity through the RIAA cutting curve built from its
three time constants (3180 / 318 / 75 µs, plus one extra pole at about 50 kHz only so the digital cutting filter is
realisable). Swing is the integral of velocity (99.9th percentile). Stereo is split as lateral = (L+R)/2, vertical =
(L−R)/2. Surface noise is white noise in groove velocity at 3% of the music's level, **deliberately far louder than a
real record's**. The spiral is pure geometry: one 20-minute side at 33⅓ rpm at a uniform pitch from a 146 mm to a
60.3 mm radius (no lead-in, lead-out or variable pitch). No stylus shape, tracing, wear, groove-wall contact or real
surface noise is modelled. No person is named (fellows-repo rule: only "Rohan V.", first name + last initial). Confidence:
HIGH / MED as graded in the fact sheet; "measured" = a number from the run. Verdicts: PASS, PASS (simplified),
EXEMPT (a sign-off or title card, not a claim); UNVERIFIED = held, blocks GATE F.

| # | Beat | Claim (as spoken / shown) | Source | Confidence | Verdict |
|---|---|---|---|---|---|
| 1 | B00 | Opening line "Hi, I am … and this video is about …" | verbatim, `docs/FELLOWS-SUBMISSION.md` line 29 | — | PASS |
| 2 | B00 | AI narration disclosed | on screen "Narration: AI voice (Kokoro af_bella), script by Rohan V." + `metadata.ai_disclosure` | — | PASS |
| 3 | B00 | How vinyl records store sound: how music becomes a wiggle in plastic | §1 (sound stored as the groove's side-to-side and up-down wiggle); a record is PVC, so "plastic" holds | HIGH | PASS (simplified) |
| 4 | B00 | "I simulated a record to see how." | `vinyl.py` docstring: "A simulation: no lathe, no real record" | — | PASS |
| 5 | B00 | Screen: "How does a vinyl record hold music in a groove?" / "one long spiral, and the music is the wiggle" / "turn the bass down when cutting" / "turn it back up when playing" | §1 safe wording; §3 (cut bass when cutting, exact inverse on playback) | HIGH | PASS |
| 6 | B01 | A record side is one long spiral groove | §1 ("An LP side holds one continuous spiral groove"; LoC on the 1948 LP). The separate locked run-out circle and rare multi-groove novelty discs are the exceptions; trivia for this audience | HIGH | PASS (simplified) |
| 7 | B01 | The music is the groove's wiggle | §1 safe wording ("The music is the wiggle") | HIGH | PASS |
| 8 | B01 | "… and the needle riding in it follows every bump" → now "… and the needle riding in it traces that wiggle" | §4: "a rounded stylus cannot exactly follow a groove cut by a sharp chisel" (tracing distortion), and short wavelengths "approach the grain size of the vinyl"; §5 DON'T "captures everything". The film itself says in B06 that detail is lost. The run models no stylus at all, so nothing supports "every". **Proposed:** "The music is the groove's wiggle, and the needle riding in it traces that wiggle." Re-voiced as proposed. | MED | CORRECTED |
| 9 | B01 | A twenty-minute side (in my simulation) | §2: cutting houses say "Don't go over 20 mins", 18–22 min typical; run assumes 20 min | HIGH | PASS |
| 10 | B01 | … makes six hundred and sixty-seven turns | run: "667 turns" (33⅓ × 20 = 666.7) | measured | PASS |
| 11 | B01 | … and the groove is about four hundred and thirty metres long | run: "groove length 432 m". Same sentence as "in my simulation"; it assumes the whole band from 146 to 60.3 mm at one uniform pitch (129 µm). Real lathes use variable pitch (§2), so a real side's length differs | measured | PASS |
| 12 | B02 | For stereo, the groove moves two ways at once | §1 (one groove cut at ±45°, the stylus moves along two diagonal axes at once; equivalent to sideways + up-down) | HIGH | PASS (simplified) |
| 13 | B02 | Side to side carries what both speakers share; up and down carries the difference | §1 (lateral = L+R, vertical = L−R; Westrex 45/45 paper) and safe wording near-verbatim. Does **not** say one wall per channel, so the §1 DON'T is respected. Run: lateral = (L+R)/2, vertical = (L−R)/2 | HIGH | PASS (simplified) |
| 14 | B02 | "On my test track, the up-and-down motion was just six percent of the sideways." → now "On my test track, the up-and-down swing was just two percent of the sideways (results.json `vertical_vs_lateral_swing_centre` 0.019)" | run: "up-down motion (L-R) is 6% of its sideways motion (L+R) **by level**" = `vertical_over_lateral_rms` 0.055, the RMS of the two velocity signals **before** the cutting curve (5.5%, rounded up). The next sentence's "twenty-four times" is a different quantity: the 99.9th-percentile **swing** after the cutting curve. On that measure the centred track's vertical swing is 1.9% of the sideways (`vertical_vs_lateral_swing_centre` 0.019), and with the bass moved it reaches 59%, not the 6% × 24 ≈ 144% a viewer would multiply out. **Proposed:** "On my test track, the up-and-down swing was just two percent of the sideways. Move the bass to one speaker, and it swings twenty-four times further, to more than half the sideways." Re-voiced as proposed. | measured | CORRECTED |
| 15 | B02 | Move the bass to one speaker, and it swings twenty-four times further → now "and that swing grows twenty-four times, to more than half the sideways" (results.json `vertical_vs_lateral_swing_bass_left` 0.59) | run: "move the bass to the left speaker and the up-down swing grows 24 times" (24.2; bass at 1.4× in the left channel only). Both now on the same measure (swing), so they no longer contradict | measured | PASS |
| 16 | B02 | That's why engineers keep bass in the middle | §5: bass in one channel "can push the needle out of the groove", so engineers keep low bass centred (Tufts; Masterdisk). The run shows the large vertical swing behind it; it does not model the needle leaving the groove | HIGH | PASS (simplified) |
| 17 | B03 | Bass makes big, wide wiggles | §3 ("Unreduced bass makes the cutter swing too wide"); the cutter records velocity, so swing grows as frequency falls (`vinyl.py` §2) | HIGH | PASS (simplified) |
| 18 | B03 | When a record is cut, the bass is turned down … and the treble is turned up | §3 ("reducing low frequencies and boosting high frequencies") | HIGH | PASS |
| 19 | B03 | … by about nineteen decibels at the very bottom | run: cutting curve "20: -19.27" dB vs 1 kHz; §3 "about −19.3 dB at 20 Hz". "The very bottom" = 20 Hz, the bottom of hearing; the reference is 1 kHz (implicit) | HIGH / measured | PASS |
| 20 | B03 | This curve, called RIAA, was standardised in nineteen fifty-four | §3 (RIAA approved 29 Jan 1954). Not claimed: that every label switched in 1954 (changeover "difficult to determine") | HIGH | PASS |
| 21 | B03 | Without it, my groove swung seven times wider | run: "7.1 times wider without the bass cut" (7.11; same level at 1 kHz, sideways swing) | measured | PASS |
| 22 | B03 | … and the grooves would need far more room | §3 (the bass cut permits "greater recording times (by decreasing the mean width of each groove)"); §2 ("more bass … will use more disk space"). Not measured by the run (`results.json` carries only a note) | HIGH | PASS (simplified) |
| 23 | B04 | "Your record player does the exact opposite: …" → now "On playback, the phono stage does the exact opposite: bass back up, treble back down" | §3: playback applies the exact inverse; §3 safe wording gives the **phono stage** ("Your phono stage does the exact opposite"). The phono stage is often in the amplifier or a separate box, not the turntable; a careful viewer whose turntable has no preamp could call this wrong. It also leaves B07's "proper phono stage" unexplained. **Proposed:** "On playback, the phono stage does the exact opposite: bass back up, treble back down." Re-voiced as proposed. | HIGH | CORRECTED |
| 24 | B04 | … bass back up, treble back down | §3 (playback +19.3 dB at 20 Hz, −19.6 dB at 20 kHz); run playback curve | HIGH | PASS |
| 25 | B04 | Turning the treble down also turns down the hiss from the groove | §3 (reduces "high-frequency noise such as hiss and clicks that arise from the recording medium") | HIGH | PASS |
| 26 | B04 | In my simulation, the hiss above two kilohertz came out eleven decibels quieter | run: "hiss above 2 kHz is 11.0 dB quieter" (2–20 kHz band, RIAA round trip vs no EQ, same groove noise). The whole-band signal-to-noise gain is smaller (+6.6 dB) and is not claimed. Hiss modelled as white noise in velocity | measured | PASS |
| 27 | B05 | I made the groove noise far louder than a real record's | run: "set far louder than a real record's (3% of the music's level)"; signal-to-noise 32.8 dB after RIAA vs an LP's "about 70 decibels" dynamic range (§5) | measured / MED | PASS |
| 28 | B05 | Here's my track without the curve, then with it | run: `evidence/flat.wav` (same groove noise, no EQ) then `evidence/riaa.wav` (cut and played back with RIAA). Order must be flat first. No `listen_clips` in the beat sheet at check time; each clip is peak-normalised separately | measured | PASS |
| 29 | B06 | The record turns at a steady thirty-three and a third a minute | §2 (33⅓ rpm LP, 1948); constant rotational speed | HIGH | PASS |
| 30 | B06 | … so near the label the groove passes the needle at less than half the speed | §4 safe wording; run ratio 2.42 (inner speed 41% of outer) | HIGH | PASS |
| 31 | B06 | Point five one metres a second outside, point two one inside | run: "0.51 m/s outside, 0.21 m/s inside"; §4 (computed; Wikipedia "200–210 mm per second" at the end of a side). Radii 146 / 60.3 mm from a secondary standards table | HIGH (radii MED) | PASS |
| 32 | B06 | The same sound is squeezed into a shorter wiggle | §4 safe wording; run: one 1 kHz wiggle 0.51 mm outside, 0.21 mm inside | HIGH | PASS |
| 33 | B06 | … so the last song on a side can lose detail | §4 (inner grooves slower, steeper slopes, wavelengths near the grain size; tracing distortion worst at short wavelengths). "Can" hedges: it depends on how close to the label a side runs. The run computes wavelengths only, not the loss | HIGH / MED | PASS (simplified) |
| 34 | B07 | Keep the grooves clean | §5 ("Dust particles in the grooves of an LP cause crackles and ticks") | HIGH | PASS |
| 35 | B07 | Play them through a proper phono stage | §3 (playback must apply the inverse curve); B04 → B07. Makes sense to a beginner only once row 23 names the phono stage | HIGH | PASS |
| 36 | B07 | Expect the inner tracks to lose a little detail | §4; B06 (row 33) | HIGH | PASS |
| 37 | B07 | Screen: title "Get the Best From Vinyl", lede "A wiggle, a curve, a needle.", steps "Keep the grooves clean." / "Use a proper phono stage." / "Inner tracks: less detail.", spark "The curve goes down, then back up." | summary of B01–B06. The spark line reads as "bass down when cut, back up when played"; the cutting curve's own shape rises from bass to treble, so it is a summary, not a description of the graph | — | PASS (simplified) |
| 38 | B08 | "One spiral, one wiggle, and a curve that turns it all around." | summary of B01–B04 | — | PASS (simplified) |
| 39 | B08 | "I'm …, for Humanitarians AI." | sign-off | — | EXEMPT |
| 40 | B08 | Screen: "How Vinyl Records Store Sound", "@HumanitariansAI", "Rohan V." | title card | — | EXEMPT |

## Held for re-wording (rows 8, 14, 23)

- **Row 8 (B01).** Current: "… and the needle riding in it follows every bump." Proposed: "… and the needle riding in
  it traces that wiggle." Cue `B01.bump` ("every bump") must be re-anchored, e.g. to "traces that".
- **Row 14 (B02).** Current: "On my test track, the up-and-down motion was just six percent of the sideways. Move the
  bass to one speaker, and it swings twenty-four times further." Proposed: "On my test track, the up-and-down swing was
  just two percent of the sideways. Move the bass to one speaker, and it swings twenty-four times further, to more than
  half the sideways." Both numbers are then the same quantity (swing after the cutting curve). Cue `B02.six`
  ("six percent") must be re-anchored to "two percent"; any B02 visual showing 6% must change to 2% (and 59%).
  Alternative if the 6% is kept: say "by level" and drop the multiplication risk by not pairing it with "twenty-four".
- **Row 23 (B04).** Current: "Your record player does the exact opposite: bass back up, treble back down." Proposed:
  "On playback, the phono stage does the exact opposite: bass back up, treble back down." Cue `B04.opposite`
  ("the exact opposite") still resolves.

After re-voicing: regenerate the audio, run align.py and sync_cues.py, then change these verdicts to PASS.

## Arithmetic, checked separately

- **Turnovers.** f = 1/(2πτ): 3180 µs → 50.05 Hz, 318 µs → 500.5 Hz, 75 µs → 2122 Hz; the run prints 50.05 / 500.49 /
  2122.07, matching §3.
- **The curve.** Cutting response vs 1 kHz: −19.27 dB at 20 Hz, +19.62 dB at 20 kHz (exact), matching §3's −19.3 /
  +19.6. The digital filters drift in the top octave (cut 20.13, play −20.99 at 20 kHz; round trip within 0.86 dB),
  from the extra realisability pole and bilinear warping. Nothing spoken depends on that octave except the 2–20 kHz
  hiss band (row 26), which uses these same filters.
- **Spiral.** Turns = 33⅓ × 20 = 666.7 → 667. Average pitch (146 − 60.3) mm ÷ 666.7 = 128.5 µm ≈ 129 µm, about 198
  grooves per inch (inside §1's "up to about 260"). Length ≈ 666.7 × 2π × 103.15 mm (mean radius) = 432 m → "about
  four hundred and thirty".
- **Speeds.** v = 2πr × 33⅓/60: 0.146 m → 0.510 m/s; 0.0603 m → 0.210 m/s; ratio 2.42, so the inner speed is 41% of
  the outer: "less than half" holds. 1 kHz wavelength = v/1000: 0.51 mm and 0.21 mm.
- **Stereo (row 14).** 0.055 = RMS(L−R) ÷ RMS(L+R) of the raw track, before cutting. 0.019 = 99.9th-percentile
  vertical swing ÷ sideways swing after the cutting curve, bass centred. Bass moved left: vertical swing × 24.2, so
  0.019 × 24.2 ≈ 0.46 of the *centred* sideways swing; the run's 59% is against the bass-left sideways swing, which is
  smaller because only 0.7 of the bass now reaches the sum. Either way, under one: the 6% × 24 reading (≈ 1.4) is wrong.
- **Swing (row 21).** 7.11 = flat-cut ÷ RIAA-cut sideways swing, both normalised to the same level at 1 kHz.
- **Hiss (row 26).** 11.0 dB = 2–20 kHz noise RMS, no EQ ÷ after the playback curve; whole-band SNR 32.8 vs 26.2 dB
  (+6.6). The playback curve is −2.9 dB at 2.1 kHz, −13.7 dB at 10 kHz and −19.6 dB at 20 kHz, and white noise's
  energy sits mostly in the upper part of the band, so an 11 dB band average is consistent.

## Not claimed

- That any number here describes a real record. 667 turns, 432 m, 7×, 2% / 6%, 24× and 11 dB are the simulation's.
- That a real record's surface noise is white, or as loud as in B05 (it is set deliberately far louder).
- That each groove wall is a separate channel (§1 DON'T), or a date for the first stereo record (§1 DON'T).
- That every label used the RIAA curve from 1954 (§3), or that the 7950 µs rumble pole is part of RIAA (§3 DON'T;
  `vinyl.py` uses only the three standard time constants; its extra ~50 kHz pole is a filter-design detail, not spoken).
- That vinyl is lossless, higher fidelity than CD, or has more bass (§5 DON'T).
- Any sales figures or revival claims (§6 not used).
- Any person's name: the LP's, 45/45 stereo's and the RIAA curve's originators are not named.
