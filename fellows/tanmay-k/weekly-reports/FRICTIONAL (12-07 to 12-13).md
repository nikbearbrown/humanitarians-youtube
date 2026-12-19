# Frictional log: 2026-12-07 to 2026-12-13 (Week 35)

**Reviewed by Tanmay.** Dated entries for the week as a whole; each film folder keeps its own detailed log ([work video](https://github.com/nikbearbrown/humanitarians-youtube/blob/main/fellows/tanmay-k/2026-12-13-one-name-two-places-mycroft/FRICTIONAL.md), [topic video](https://github.com/nikbearbrown/humanitarians-youtube/blob/main/fellows/tanmay-k/2026-12-13-how-wide-is-a-straight-line-stem-video/FRICTIONAL.md)). Drafted 2026-12-13 with Claude from those logs and the week's records, after the work was done rather than while it happened.

## 2026-12-13: my own port of the page's number formatter was wrong
- **Tried and expected:** a Python port of the dashboard's code that matches the workflow's own code.
- **Where it resisted:** the first check against the original in Node (400 generated summaries) found a number like 1e300 that my port could not format.
- **What was done:** the formatter now works in a wider decimal context, the check was extended with discriminating numbers, and the port matches Node on all 400. Of the twelve sample inputs, eleven pages are identical character for character; on the twelfth both stop in the same way.

## 2026-12-13: two checks of my own passed on the first run
- **Where it resisted:** three self-tests passed first time, which proved nothing about whether they could fail.
- **What was done:** I removed `$` from step 4's list of unsafe characters, confirmed the matching test failed, then restored it.

## 2026-12-13: the work video's first words judged someone else's page
- **Where it resisted:** draft 1 said the page "was built wrongly", fault-finding in the recipe's own workflow node. Two more lines were also wrong or incomplete ("the table makes it bold" when the cell is already bold; the audit alone could not support "every figure came out right", because it marks the odd-name pages "not available").
- **What was done:** both scripts now say what was measured, that the chart's script could no longer be read, and that my own quality step stops such names before a page is built; the audit scope is stated.

## 2026-12-13: the topic sweep hit a rate limit, and a compute estimate was wrong
- The GitHub API rate limit stopped the content read after 1,520 of 3,320 files not already local; the topic decision rests on folder names plus code search and says what that did not cover. Separately, the 96³ turbulence run took far longer per time unit than estimated, so it was stopped and resumed on a shorter schedule; a 128³ run (about 2.5 hours) was cancelled. The 96³ result is flagged as the least converged in `MEASUREMENTS.md`.

## 2026-12-13: stills, motion and audio found problems the scripts did not
- **Stills:** text overflowed a card in one frame, arrows crossed the page in another, one Short frame had two panels overlapping (I spotted it on review), and the Short's content ran below the phone-safe area. All were moved and re-measured. The 4K compile was started before I had reviewed the stills; it was stopped and the stills were reviewed one by one first.
- **Motion:** a caption line ran off the panel edge, labels floated before their box appeared, and the Short failed four of its eleven checks on the first render (type under 30 px, arrow trunk in the margin, static runs, nothing moving at frame one). Fixed and re-rendered.
- **Audio:** the "whaa" swell heard in earlier weeks was traced and measured: the narration peaks too high to reach -14 LUFS with a plain gain change, so ffmpeg's loudness filter silently moved into a dynamic mode and rode the volume (about 5.6 dB of swing). The masters are now built with one fixed gain, a fast compressor and a limiter; slow swing fell to 3.1 dB. A sweep for stray sounds between words found six brief residue blips in the work video's narration; they were silenced. That surfaced two real pauses just over one second in the Short, which were shortened.

## 2026-12-13: getting the records onto `main`
- **Where it resisted:** my working branch still carried Weeks 33 and 34 as history that `main` had taken in through other branches, so a pull request from it would have shown 97 files.
- **What was done:** a clean branch off `main` with only the Week 35 commit (32 files), [#618](https://github.com/nikbearbrown/humanitarians-youtube/pull/618), merged as `6776ab997`.

## Still open
- YouTube and Drive links (placeholders in both READMEs); weekly hours; page numbers inside the cited books and papers were not checked (the topic FACTCHECK rows say so); the work video's page was never opened in a browser, and the film says so; the topic video's 96³ run is the least converged.
