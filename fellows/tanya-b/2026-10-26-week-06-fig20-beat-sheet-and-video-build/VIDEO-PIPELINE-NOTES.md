# How a Medhavy figure video is generated (study notes)

Everything below runs locally and for free inside brutalist.art.

## 1. The reel folder
`<ChapterFolder>/youtube/<slug>/`, for Figure 20 `youtube/topoisomerase-inhibitors/`.
Never inside the toolkit folder.

## 2. Panels into `pantry/`
Each panel is copied in with a beat prefix: `B01_two-enzymes-one-job.png` … `B06_…`
(see `reel/PANTRY-FILES.txt`). `runtime/scripts/pantry.py` copies them to `media/B0N.png`
and writes a provenance stub for each ("Own asset, generated via Illustrae").
Gotcha: pantry.py runs alphabetically, so delete an old panel before adding its replacement.

## 3. The beat sheet (`reel/beat_sheet.json`)
The one file that drives everything:
| Field | Meaning |
|---|---|
| `title`, `slug`, `voice_kokoro` | metadata: names and the default voice |
| `beat_id` | `B01`, `B02` … must match the pantry prefix |
| `narration_text` | the exact sentence(s) spoken, and the caption text |
| `new_visual_element` | the 3–5 word on-screen caption |
| `tts_phonemes` | optional pronunciation patch for that beat |
| `actual_duration_s` | written back after audio is measured |

## 4. Gate P: pedagogy review (`reel/PEDAGOGY.md`)
Learning outcome, one line per beat, an evidence table (claim / source / verdict) and the
full narration for a read-aloud check. The audio script refuses to run until the file
says `VERDICT: PASS`, and only the human reviewer writes that.

## 5. Narration audio
`python runtime/scripts/generate_audio_kokoro.py <reel>` writes `mp3/beat-B0N.mp3`
and measures each with ffprobe. Those durations are the master clock.
Useful flags: `--only B03`, `--speed 1.12`, `--dry-run`.

## 6. Word alignment
`python runtime/scripts/align.py <reel>`: faster-whisper timestamps, aligned onto the
known narration text → `mp3/words.json`.

## 7. Assembly (`reel/build_custom.py`)
1920×1080, 30 fps, white. Zone 1 (880 px) panel fitted, never cropped; Zone 2 (80 px)
caption; Zone 3 (120 px) reserved for subtitles. 2 s silence on panel 1, each panel lasts
as long as its narration, 1.5 s cross-dissolves, and a 1 s fade to white after the last word.

## 8. Captions (`reel/make_vtt.py`)
Turns `words.json` into a WebVTT caption file on the final timeline.

## 9. QC
Pull real frames from the finished file and look: right panel, right caption, dissolves
that genuinely blend, narration finishing before the fade. A clean exit code is not enough.

`scenes.py` is an intentionally empty placeholder: `run.sh` requires it to exist.
