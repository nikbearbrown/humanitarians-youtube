# Feedback: "The Average Says Nothing Is There", Week 34 topic video, long (16:9) and Short (9:16), review through to the compiled masters (2026-12-06 to 2026-12-07)

**Files reviewed:** the long master (3840x2160, 30 fps, 4:25.87) and the Short master (2160x3840, 30 fps, 2:12.17); narration of record = the Gate P signed text (sha256 in `PEDAGOGY.md`). These are my own reviews of my own work, with Tanmay's notes applied where he gave them. No numeric rubric score is claimed this week; the measured checks below are what was run.
**Risks Tanmay named, checked at every stage:** channel safety (own program, data, wording and pictures; nothing from any other video; the library film's title is not used) and physics scope (a model, not water, not a real magnet, nothing claimed at the critical temperature, the hop trend is a trend, not a law). Both films state the scope (B09, S07).

## How the review ran, in order
| Stage | What it found |
|---|---|
| Script | Mechanical pass and a uniqueness lint against earlier narration; every claim in `FACTCHECK.md` (page numbers inside the cited sources not checked) |
| Stills (12 long beats, 7 Short lines) | Every number drawn equals its source (hops 2126 / 628 / 230 / 85 / 34 / 3; alignment 0.919 / 0.913 / 0.911; hot side 0.73 to 0.30; 0.9% within 0.15 of zero; 4×4 exact table; Onsager 2.269; Yang 0.911). Every picture is real data: grids are configurations from the seed-1 run, traces its score series, histograms the five-seed counts, free energy computed as −T ln(how often). A geometry audit found label collisions and spacing faults, all fixed (below). |
| Motion | Grids play real sweeps; traces draw left to right; bars grow; the ball hops between the valleys and the grid beside it agrees; held pictures got motion; beat joins fade |
| Compiled masters | Measured below |

## Defects found by the review and fixed
1. 4×4 histograms showed gaps and spikes (17 possible scores); redrawn on the 17 real values.
2. Label collisions in B00, B03, B05, B07, B08 and Short S04; axis tick and caption overlaps; Short panels past the right margin and content below the safe area.
3. Tanmay's notes: B01 rule-card margins and the B03 and S04 "hump" labels merging into bars.
4. The frozen "one moment" was a perfect all-down grid (1.00) while the narration says almost completely lined up; now a real 0.875 moment from the run.
5. Free-energy picture: two shaded valleys between walls under a barrier line, labelled.
6. Short had 5 to 6 s with nothing changing; grids now play real sweeps faster; the 16×16 grid is animated.
7. Ball and grid disagreed (ball in the left valley, grid +1.00); the grid now matches the ball's side.
8. Long film: six silences of about 1.1 s at beat joins (silent tails trimmed by 0.35 s), a hard cut at one join (0.5 s fades), static held pictures (real sweeps, a scanning line on the plot panel, a growing line on the end card).
9. A stray vowel burst at 3:38 to 3:40 (a synthesiser artifact after B08's last word) silenced; every other beat scanned for the same.
10. Loudness stopped at −14.8 and −14.7 LUFS; a gentle compressor ahead of the two-pass normalisation gives −14.1 and −14.0.
11. Tanmay's note on the Short: text merging into graphs. Fixed: "hump" labels, "expected: one hump" (now fades out before the humps), "valley" labels, "all down" and "all up", and the amber average line stopping at the baseline.

## Measured on the compiled masters
| Check | Long | Short |
|---|---|---|
| Size, frame rate, colour tags | 3840x2160, 30 fps, BT.709 | 2160x3840, 30 fps, BT.709 |
| Duration | 265.87 s | 132.17 s |
| Audio | AAC, 48 kHz | AAC, 48 kHz |
| Loudness / range / true peak | −14.1 LUFS / 2.2 LU / −2.3 dBFS | −14.0 LUFS / 2.4 LU / −2.4 dBFS |
| Silence of 0.9 s or more | none | none |
| Picture unchanged for 3 s or more | two stretches (3.0 s and 4.6 s) on the last beat and the end card, where only a thin line moves | none (longest 2.03 s, review render) |
| Hard cuts (scene score over 0.25) | none; two grid-size changes between beats register at 0.15, audio continuous | none |

## The 11-point Shorts gate (compiled Short)
| # | Check | Result |
|---|---|---|
| 1 | 2160x3840, 30 fps | PASS |
| 2 | Duration | 2:12.17. The narration plan estimated about 2:25; the slower voice and the measured timing gave 2:12, which still leaves each term defined before it is used |
| 3 | 48 kHz audio | PASS |
| 4 | Loudness near −14 LUFS | PASS (−14.0) |
| 5 | No silence of 1 s or more | PASS |
| 6 | Content inside the safe area (x 40 to 950, y 240 to 1430 logical) | x 36 to 951, lowest y 1428: within 1 to 4 px of the edge on the sides (rule and bar edges), inside vertically; sampled every 2 s |
| 7 | Type at least 30 px at 1080 wide | PASS (smallest 30) |
| 8 | Nothing static over 3 s | PASS (longest 2.03 s) |
| 9 | The picture moves from frame 1 | PASS: grid plays from the first frame (small change, one cell at a time) |
| 10 | No hard cuts | PASS |
| 11 | Loop-friendly last frame | Last 0.7 s fades back to the first frame; the grid state differs slightly (mean pixel difference 0.2 of 255) |

## Not verified
- Page and section numbers inside the cited books and papers (rows marked "page not checked" in `FACTCHECK.md`); the formulas and numbers were recomputed here.
- The long film was not re-measured for static stretches after the final two-beat re-render; those two beats changed only by moving labels.
- Loop and hook checks are measured on a few frames, not every frame.
