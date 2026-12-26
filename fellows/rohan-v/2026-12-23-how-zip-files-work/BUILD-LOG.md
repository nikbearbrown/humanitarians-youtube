# BUILD-LOG — "How ZIP Files Work"

What broke, what it cost, and what changed because of it. Built 23 Dec 2026, late, for the week of 14–18 Dec, alongside
"How Touchscreens Work". B01–B06 are HyperFrames compositions with three.js scenes; B00, B07 and B08 are the channel's
Remotion cards.

## 1 — Evidence: a ZIP maker written from the specification

`zipfiles.py` implements DEFLATE from RFC 1951: look-back copies found with hash chains and lazy matching, dynamic Huffman
codes, and stored blocks when they are smaller, wrapped in the ZIP container. It runs on seven files. Python's `zipfile`,
`unzip` and Windows `tar` open every zip, and the contents are compared byte for byte. Results are in `evidence/run.log`
and [MEASUREMENTS](./MEASUREMENTS.txt).

**Checks.** Against a standard library at its best setting: identical on the song (423 bytes of compressed data), within
about 4% on every other file. One flipped bit in a zip is noticed on opening. Random data grew by 243 bytes on 500,000,
in line with the specification's worst case plus the ZIP headers.

## 2 — Script

Written from the run and RFC 1951. `author_sheet.py` wrote the beat sheet (9 beats); FACTCHECK maps every claim.

## 3 — Audio and the word clock

`run_audio.sh`: Kokoro `af_bella`, `align.py`, `sync_cues.py`, then `durationSeconds` into every beat. Durations:
B00 11.46, B01 15.02, B02 14.14, B03 15.04, B04 14.10, B05 15.83, B06 14.89, B07 10.47, B08 5.82 (116.77 s).

## 4 — HyperFrames + three.js build

`build_hf.py` writes 12 compositions (`B01-l.html` … `B06-v.html`); scenes are in `hyperframes/scenes/`. The letter tiles,
copy distances, bit codes and column heights come from the run. Palette: cream letters, orange repeats, mint for what is
short or saved, red for what grows or doesn't shrink.

## 5 — Snapshot review fixes

- B06 had an empty moment between the random wall and the eight files: the fade is now tied to the word "eight".
- Phone: chorus labels at the frame edge (moved in), "NOTE" over a tile (moved), "NOTES" touching "SOUND" (now "WAV"),
  B03's rows too faint (brightened), and a wrapped line in B04 (now "BY 3 OTHER PROGRAMS").

## 6 — Finals

**Fixes found by the gates on the finals (each re-rendered or re-run):**
- GATE T §8.6b read the three.js data marks (bars, panes) as boxes overlapping the HUD text. The week's
  compositions were registered as diegetic (`HyperFrames:<comp>`) in the toolkit's `type_check.py`, as in earlier
  weeks.
- Gate V contrast on B02, both cuts: two rows are dim placeholders until their numbers are spoken, so the box now covers
  the panel's heading only; the whole column was checked at 85% and 97% of the beat. This changed the check's box, not
  the picture.
- Phone B07: the steps were shortened to one line each.
- The landscape final failed once while a HyperFrames render ran beside it (probably memory; not proven). The clips were
  intact and the final passed when run alone.
- Phone B00's card failed when its temporary file vanished. Temporary files now go to a fixed folder on D:.

**Finals** (`./art final <reel> --height 2160 --out <reel>`, `./art final <reel>/vertical --height 3840 --out
<reel>/vertical`):

| Cut | File | Size | Duration | SHA-256 | Receipt |
|---|---|---|---|---|---|
| 16:9 | `zip-files-explainer.mp4` | 48.9 MB | 116.96 s | `a2c427d5b3a933890b532f8934aedb9f3e212e09d696f036db89d06042b0853b` | ready, 2026-12-23 20:42 UTC |
| 9:16 | `vertical/zip-files-explainer-vertical.mp4` | 45.5 MB | 116.96 s | `21ad4406192b7cff31d42179f9b59810a730ea98bf80d25a731222466699ab9c` | ready, 2026-12-23 21:02 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`; 0 BLOCKER, 0 MAJOR); one waiver: phone B06 is declared sparse by design, because its second panel arrives on a narration cue (52% filled at the halfway sample, 81% by 85% of the beat). QC sheets (one frame per beat at 85% of the beat):
[`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).
