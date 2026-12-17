# SOURCES — Finishing the We Will Be Music Video (weekly progress)

This is a progress report, so its sources are the work itself and what Rohan told me.

## The project files

The final motion-lyrics project for the film, on Rohan's machine at
`D:/Rohan/Claude/motion-lyrics/projects/we-will-be-full/`: `project.json` (media, pipeline, style), `song.json`
(tracks), `lyrics.txt`, `work/alignment.json` (every sung line and word with start/end times and confidence),
`review/report.json` (the skill's own review counts) and the two renders in `out/`. `project_facts.py` reads them
into [`evidence/project_facts.json`](./evidence/project_facts.json). The film itself, its imagery and its audio are
not in this repository (Homes of Hope work; the film is shared by the team).

## The skill

motion-lyrics, Rohan's own skill: <https://github.com/rohanvijaykumar/motion-lyrics>. Its README and `docs/`
(languages, styles) describe the steps narrated in B03 and B05: vocal separation, uroman romanization with the
Meta MMS forced aligner, and Whisper as a second opinion. Commits on 2026-12-11: `dbd95a8` "Ask how the person
wants to choose a style" and `ad5621b` "Check GitHub for updates and add npm run update".

## Stated by Rohan (2026-12-11)

- The team finished the We Will Be video for Homes of Hope today; Rohan made the song in Suno; three team members
  made the visuals in Midjourney; the video editor cut the film; Rohan did the lyrics with motion-lyrics.
- Teammates are credited by role (Rohan's choice).
- The 33 "check" lines were checked by eye and the timing kept.
- Kannada and Tamil versions are separate from this film; both songs are done but don't sound as natural as the
  Hindi; native Kannada and Tamil speakers are reviewing the pronunciation and the translations.
- Hours for the week: 20.
