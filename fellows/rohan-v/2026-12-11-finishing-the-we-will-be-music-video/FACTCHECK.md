# FACTCHECK — Finishing the We Will Be Music Video (weekly progress, 2026-12-11)

Status: checked by Claude, 2026-12-11; Verdict column added 2026-12-23 after comparing the measured rows with the evidence files again.

Every spoken or on-screen claim, with where it comes from. Two kinds of source:

- **PROJECT FILE**: the final motion-lyrics project for the film, `D:/Rohan/Claude/motion-lyrics/projects/we-will-be-full/`
  (`project.json`, `lyrics.txt`, `work/alignment.json`, `review/report.json`, `out/*.mp4`). `project_facts.py` reads
  them into `evidence/project_facts.json`, and its assertions check that the line counts add up.
- **STATED**: told to me by Rohan on 2026-12-11.

| Beat | Claim | Value | Source | Verdict |
|---|---|---|---|---|
| B00 | Today our team finished the We Will Be music video for Homes of Hope | finished 2026-12-11 | STATED; project files dated 2026-12-11 (edit 10:17, renders 14:37 / 15:05) | PASS (stated by Rohan) |
| B00 | My part was the lyrics, with motion-lyrics, the skill I built for this | — | STATED; github.com/rohanvijaykumar/motion-lyrics | PASS (stated by Rohan) |
| B01 | I made the song in Suno | — | STATED | PASS (stated by Rohan) |
| B01 | Hindi lines, each answered in English | Hindi primary + English sung track | PROJECT FILE `song.json` tracks (hi primary, en sung), `lyrics.txt` | PASS |
| B01 | Three of us made the visuals in Midjourney | Rohan, the video editor and one teammate | STATED (credited by role, Rohan's choice) | PASS (stated by Rohan) |
| B01 | Our video editor cut them into a three-minute film | 180.08 s, 1280×720, 24 fps | STATED (role); PROJECT FILE `project.json` media | PASS |
| B02 | Ninety-nine sung lines: fifty-two Hindi, forty-seven English | 99 / 52 / 47 | PROJECT FILE `work/alignment.json` (also `report.json` sungLines 99) | PASS |
| B02 | Three hundred and forty-three words | 343 (172 Hindi, 171 English) | PROJECT FILE `work/alignment.json` | PASS |
| B03 | Pulls the voice out of the music | vocal separation on (Demucs) | PROJECT FILE `project.json` pipeline.separate; motion-lyrics README | PASS |
| B03 | Hindi goes through a romanized spelling, one aligner for both languages | uroman + Meta MMS forced aligner (`mms_fa`) | PROJECT FILE `alignment.json` model; motion-lyrics docs/languages.md | PASS |
| B03 | A speech recognizer listens as a second opinion | Whisper `medium` | PROJECT FILE `project.json` pipeline.whisperModel; docs/languages.md | PASS |
| B03 | One Hindi/English line pair, word by word, at its aligned times (आगे बढ़ती रहो / Keep moving forward) | 0:53.0–0:57.4, span 4.4 s; both lines unflagged by the skill (confidence 0.98 and 0.81) | PROJECT FILE `alignment.json` (word start/end) | PASS |
| B04 | Asked me to check thirty-three and glance at thirty-seven more | 33 check, 37 glance, 29 confident | PROJECT FILE `review/report.json` | PASS |
| B04 | I watched each one against the music, and kept the timing | — | STATED (2026-12-11: "Checked by eye, kept") | PASS (stated by Rohan) |
| B05 | Two cuts from one edit: 1920×1080 and 1080×1920, both three minutes | 180.1 s each, 24 fps | PROJECT FILE ffprobe of `out/we-will-be-full-1080p-16x9.mp4`, `-9x16.mp4` | PASS |
| B05 | Golden sparkle style in the lower third | preset `golden-sparkle`, position bottom | PROJECT FILE `project.json` style; motion-lyrics docs/styles.md | PASS |
| B06 | Making the song in Kannada and Tamil; both done | — | STATED (separate from this film; no files in a repository) | PASS (stated by Rohan) |
| B06 | They don't sound as natural as the Hindi yet; native speakers reviewing pronunciation and translations | — | STATED | PASS (stated by Rohan) |

## Choices and limits

- **Lyric text only.** Rohan's choice: none of the film's Midjourney imagery appears. The lyric lines on screen (one
  Hindi/English pair in B02 and B03, "Listen to your heart" in B05; all four lines were unflagged by the skill's review, so the on-screen timing is the skill's confident timing) are the song's own words.
- **Teammates credited by role** ("our video editor", "three of us"), not by name. That was Rohan's choice, and it
  also follows the fellows-repo naming rule.
- **The 64% mean timing confidence** from `report.json` isn't narrated. The film reports what the review asked for (33
  to check, 37 to glance at) and what Rohan did about it (watched each one, kept the timing).
