# BUILD-LOG — "Finishing the We Will Be Music Video"

What broke, what it cost, and what changed because of it. Built 11 Dec 2026 for the week of 7–11 Dec (dated
2026-12-11, on time), alongside this week's green-screen explainer. Rohan V. asked for one video on his weekly
progress, chose the angle "motion-lyrics in production" and "lyric text only". Hours: 20 for the week (Rohan's own
figure, given 2026-12-11). B01–B06 are HyperFrames compositions with three.js scenes; B00, B07 and B08 are the
channel's Remotion cards.

## 1 — Evidence: the final project's own files

`project_facts.py` reads the final motion-lyrics project (`D:/Rohan/Claude/motion-lyrics/projects/we-will-be-full/`)
into `evidence/project_facts.json`: the edit (180.08 s, 1280×720, 24 fps), every sung line and word from
`work/alignment.json` (99 lines: 52 Hindi, 47 English; 343 words: 172 and 171; 10 sections), the pipeline settings
(vocal separation, Whisper `medium`, aligner `mms_fa`, 141 anchors), the skill's review (`review/report.json`: 33
check, 37 glance, 29 confident; mean confidence 0.641), the style (golden-sparkle, bottom), and ffprobe of the two
renders (1920×1080 and 1080×1920, 24 fps, 180.1 s). Its assertions check that the line and word counts add up. The
first run crashed on `len()` of the anchor count, which is an integer; fixed.

**The lines shown on screen.** The first build used four chorus lines; on screen their short words overlapped, and
they turned out to be lines the skill had flagged (low confidence). `project_facts.py` now picks lines by id and
asserts they carry no review flag: g11 (आगे बढ़ती रहो / Keep moving forward, 52.99–57.36 s, confidence 0.98 and
0.81) and g36 (दिल की आवाज़ सुनो / Listen to your heart, confidence 0.93 and 0.81).

## 2 — Script

From what Rohan said on 2026-12-11: the team finished the film today; he made the song in Suno; three of the team
made the visuals in Midjourney; the video editor cut the film; he did the lyrics with motion-lyrics; teammates by
role; the 33 flagged lines were checked by eye and kept; Kannada and Tamil are separate, done, not yet as natural as
the Hindi, and with native speakers. `author_sheet.py` wrote the beat sheet; FACTCHECK maps every claim to a project
file or to what Rohan stated.

## 3 — Audio and the word clock

`run_audio.sh`: Kokoro `af_bella`, `align.py`, `sync_cues.py`, then `durationSeconds` into every beat. Durations:
B00 13.99, B01 13.01, B02 13.44, B03 15.02, B04 10.11, B05 12.33, B06 12.39, B07 8.41, B08 5.85 (104.55 s).

## 4 — HyperFrames + three.js build

`build_hf.py` writes 12 compositions on a violet stage with gold (Hindi), white (English), coral (check), lavender
(glance) and mint (confident). Devanagari, Kannada and Tamil are HTML text in Nirmala UI; Kannada's conjuncts were
checked in the snapshots. B02 draws all 99 lines on a spiral in song order; B03 the line pair's words as boxes at
their aligned times; B04 the 99 lines coloured by the skill's review; B05 the wide and vertical frames; B06 the three
languages.

## 5 — Snapshot review fixes

- B03: the flagged chorus lines replaced (§1). Even the confident pair overlapped on the phone, because the English
  words are short; each line now has its own full-width track scaled to its own span, with its own playhead, and in
  landscape the tracks sit clear of the left-edge fade. The stat label now reads "OF ONE LINE PAIR, WORD BY WORD".
- B05: the lyric was clipped at the left edge of the stage and ran past the vertical frame; the frames were moved
  right, and the lyric's font is measured down until it fits its frame.
- B01 and B06: cameras moved closer. Phone B06: the three language names ran into each other; spread wider.

## 6 — Renders and gates

All 12 HyperFrames clips rendered at 4K (`render_hf.sh`), B00/B07/B08 by `remotion_scenes.py` at scale 2; then
`./art vertical`, `vertical_strings.py`, `add_qc.py` and both finals.

## 7 — Finals

**Fixes found by the gates on the finals (each re-rendered or re-run):**
- GATE T §8.9 flagged on-screen strings that ended in "of" as truncated; they were reworded.
- GATE T §8.6b read the three.js data marks (bars, panes) as boxes overlapping the HUD text. The week's
  compositions were registered as diegetic (`HyperFrames:<comp>`) in the toolkit's `type_check.py`, as in earlier
  weeks.
- Phone B07 (apply card): GATE T measured type at 65 px against the 72 px floor at 3840. First the steps wrapped
  ("review" alone on a line), so they were shortened ("Time every word", "Check the flags", "Ask native speakers");
  then the italic lede ("Timed …") still measured low, so it became "Lyrics that land." Checked with
  `type_check.check_min_size` before the re-run: 74 px.
- B00: after its text changed ("check the lines it flagged"), the old card was still used, because
  `remotion_scenes.py` skips a card whose clip already exists. It was re-rendered with `--only B00 --force` after
  deleting `clips/B00.mp4`.

**Finals** (`./art final <reel> --height 2160 --out <reel>`, `./art final <reel>/vertical --height 3840 --out
<reel>/vertical`):

| Cut | File | Size | Duration | SHA-256 | Receipt |
|---|---|---|---|---|---|
| 16:9 | `we-will-be-progress.mp4` | 26.3 MB | 104.71 s | `fdc36451e0854559e2ba94c7af0453432d3baa15db7a351d59498ecea153a8d9` | ready, 2026-12-12 00:33 UTC |
| 9:16 | `vertical/we-will-be-progress-vertical.mp4` | 23.7 MB | 104.71 s | `75218eda75313ba0ab85a6004438ef9ff6ee7dfb5c1c8c79095d55c3fb9d764f` | ready, 2026-12-12 02:50 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`; phone 0 BLOCKER, 0 MAJOR); phone B07 is declared sparse by design (`qc.sparse_by_design`, reason in the beat sheet). QC sheets (one frame per beat at 85% of the beat):
[`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).

## 8 — Correction (2026-12-23)

Section 7 says `factcheck_check.py` came back clean. That was wrong. `./art final` only checks that FACTCHECK.md exists;
run on its own, the checker refused this file because its claims table had no Verdict column. The column was added on
2026-12-23, after comparing the measured rows with the evidence files again. No claim changed, and the check is now clean.
The videos are unaffected.
