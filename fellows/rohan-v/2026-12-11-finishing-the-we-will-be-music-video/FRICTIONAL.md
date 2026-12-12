# FRICTIONAL — Finishing the We Will Be Music Video

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned, appended as the work goes and never rewritten. What an
entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-11 — The film is finished; the on-screen lyrics had to be the confident ones

> Written during the build (11 Dec, for the week of 7–11 Dec).

**Working on.** This week's progress video. Today our team finished the We Will Be music video for Homes of Hope:
I made the song in Suno, three of us made the visuals in Midjourney, our video editor cut the film, and I did the
lyrics with motion-lyrics, the skill I built for this. I chose the angle "motion-lyrics in production" and "lyric
text only", so none of the film's imagery appears. Hours: 20 for the week (Rohan's own figure, given 2026-12-11).
The Kannada and Tamil versions are separate: both songs are done, but they don't sound as natural as the Hindi,
and native speakers are reviewing the pronunciation and the translations.

**Tried, and expected.**
- No prediction was written down before the build.
- What was tried: reading the final project's own files (`project.json`, `alignment.json`, `review/report.json`,
  the two renders) into `evidence/project_facts.json`, and drawing every number on screen from them: 99 lines (52
  Hindi, 47 English), 343 words, 33 lines to check, 37 to glance at, two cuts of 180.1 s.

**Where it resisted, and what I did next.**
- The first build put four chorus lines on screen in the word-by-word scene. Their short words overlapped
  ("Weille", "Dreamscome"), and the lines turned out to be ones the skill had flagged as least certain. The scene now
  uses a Hindi line and its English answer that the skill marked confident (आगे बढ़ती रहो / Keep moving forward,
  confidence 0.98 and 0.81), and the two-cuts scene uses "Listen to your heart" (0.81). The on-screen timing is now
  the timing the skill was sure of.
- Even the confident pair overlapped on the phone, because the English words are short. Each line now gets its own
  full-width track scaled to its own span, with its own playhead.
- The two-cuts scene clipped its lyric at the left edge of the stage, and the lyric ran past the vertical frame; the
  frames were moved clear of the edge fade and the lyric is now measured to fit.
- On the phone, the three language names (हिन्दी, ಕನ್ನಡ, தமிழ்) ran into each other; they were spread wider.
- `project_facts.py` crashed on `len()` of the anchor count (an integer, not a list); fixed.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude offered the angle and footage options, read the project files, wrote the narration from what I said, built
  the three.js scenes, the HUD and the docs. I chose the angle and "lyric text only", asked for teammates to be
  credited by role, told it the 33 flagged lines were checked by eye and kept, and gave the Kannada and Tamil status
  in my own words. Review of the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: a finished lyric video is the skill's alignment plus a person's checks, and the review counts are what to
  report; and the lines a progress video shows should be the ones the tool was sure of.
- Still don't: how the Kannada and Tamil versions will change after the native speakers' feedback, and whether the
  skill's confidence scores mean the same thing in those languages.

Evidence: [`evidence/project_facts.json`](./evidence/project_facts.json), [MEASUREMENTS](./MEASUREMENTS.txt).
