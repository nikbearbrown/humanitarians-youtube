# FRICTIONAL — How Vinyl Records Store Sound

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned, appended as the work goes and never rewritten. What an
entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-03 — A simulated record, a stereo number that didn't add up, and a record you couldn't see

> Written during the build (3 Dec, for the week of 30 Nov – 4 Dec).

**Working on.** A STEM explainer on how vinyl records store sound. I asked for a variety of topics, then for audio
ones too, picked this one, asked for HyperFrames again and asked to skip the slides for now. Hours: 20 for the week (Rohan's own figure, given 2026-12-03). The evidence is a simulation built from textbook parts: a synthetic pop track cut into a simulated groove
with the RIAA curve made from its three time constants (3180 / 318 / 75 µs), the groove's swing measured with and
without the curve and with the bass moved to one speaker, groove noise added and played back with and without the
curve, and the spiral's geometry for a 20-minute side. B05 plays the track without the curve, then with it, so
viewers can hear the hiss drop.

**Tried, and expected.**
- No prediction was written down before the build. What the fact sheet said the textbook result is: that cutting
  without the bass cut makes the groove swing much wider, that the playback curve turns the groove's hiss down with
  the treble, that a stereo track with its bass in the middle moves the groove mostly sideways, and that the groove
  near the label passes the needle at less than half the speed. Those held in the run: 7.1 times wider without the
  curve; the hiss above 2 kHz 11.0 dB quieter with the round trip; the up-and-down swing 1.9% of the sideways with
  the bass in the middle and 24.2 times larger (59% of the sideways) with it moved left; 0.51 m/s outside against
  0.21 m/s inside.

**Where it resisted, and what I did next.**
- The stereo sentence first paired two numbers measured different ways: "six percent" was the RMS of L−R over L+R
  before the cutting curve, "twenty-four times" the swing after it, so a viewer multiplying them would get 144%. The
  fact check held it; both are now the swing (2%, 24 times, to more than half the sideways). It held two more lines:
  "the needle … follows every bump" (now "traces that wiggle") and "your record player does the exact opposite" (now
  "the phono stage"). All three were re-voiced (BUILD-LOG §2).
- `scene.json` had no groove stretch for the bass-moved-left case, which B02 needs for its morph. `build_hf.py`
  re-makes it with `vinyl.py`'s own filters, track and swing and the same 40 ms slice, and
  asserts that its centre stretch matches `scene.json` before using it (BUILD-LOG §4).
- Seen from above on the dark stage, the record was nearly invisible. The groove texture was brightened and made the
  disc's emissive map, and B06's top-down view is lit more. B06's speed marks and 1 kHz wiggles were too small to
  read and were enlarged.
- On the phone, B02's and B03's text ran past the 0.86 safe line. The labels were shortened ("WHAT BOTH SHARE",
  "AT 20 Hz", "WIDER WITHOUT IT" and others), and the snapshots were checked with `_kit/inkfloor.py` until it reported
  OVER: 0 (BUILD-LOG §5).
- Some of the picture is a drawing, not the run: the spiral has 30 turns where the simulated side has 667, and the
  groove widths are exaggerated so the wiggle shows. The description says so.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude proposed the topic list, researched the groove, stereo, the RIAA curve and the inner grooves (the graded
  fact sheet), wrote the simulation, the listening mix, the three.js scenes, the HUD and the docs, and ran an
  independent fact-check pass. I asked for audio topics, chose this one, asked for HyperFrames again and to skip the
  slides for now, kept my week-11 phone rule, and kept the fellows-repo rule that no surnames appear, so no inventor
  is named. Review of the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: a record is one long spiral, and the music is its wiggle; stereo is the same groove moving two ways, sideways
  for what both speakers share and up and down for the difference, which is why bass stays in the middle; the RIAA
  curve turns the bass down and the treble up when cutting so the grooves fit, and undoing it on playback turns the
  hiss down too; and the inner grooves move past the needle more slowly, so the same sound is squeezed shorter.
- Still don't: how much detail a real stylus actually loses near the label (the run computes wavelengths, not the
  loss); how a real record's surface noise compares with the white noise in the simulation; and whether the hiss
  drop in B05 is clear on a phone speaker. The last is open in FEEDBACK.

Evidence: [`evidence/run.log`](./evidence/run.log), [BUILD-LOG](./BUILD-LOG.md).
