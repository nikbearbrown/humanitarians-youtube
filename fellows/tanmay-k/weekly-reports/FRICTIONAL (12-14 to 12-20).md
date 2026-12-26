# Frictional log: 2026-12-14 to 2026-12-20 (Week 36)

**Reviewed by Tanmay.** Dated entries for the week as a whole; each film folder keeps its own detailed log ([work video](https://github.com/nikbearbrown/humanitarians-youtube/blob/main/fellows/tanmay-k/2026-12-20-the-day-moves-the-line-mycroft/FRICTIONAL.md), [topic video](https://github.com/nikbearbrown/humanitarians-youtube/blob/main/fellows/tanmay-k/2026-12-20-counted-twice-stem-video/FRICTIONAL.md)). Drafted 2026-12-24 with Claude from those logs and the week's records, after the work was done rather than while it happened.

## 2026-12-24: my first topic check looked at an out-of-date copy
- **Where it resisted:** the first sweep for the topic ran on my local checkout, which was far behind `main`, reported "clear", and missed an existing film on the winner's-curse angle I had picked.
- **What was done:** I withdrew the result, redid the sweep on `main` and through the GitHub API, dropped that angle and chose a different one (stacked corrections); the decision file records both.

## 2026-12-24: a sentence of mine in the measurements was wrong
- **Where it resisted:** my MEASUREMENTS file said the stacked total had a smaller spread than the joint fit; the fact-check found the opposite is true at one setting.
- **What was done:** the sentence was corrected, and it became the trap the film asks the viewer to guess before the answer.

## 2026-12-24: the narration said numbers the voice read wrongly
- A respelling made the voice say letters, and "point four one, forty-two" was read as a decimal. Both were reworded for the voice only, and the audio was re-checked. The "whaa" swell was avoided by mastering with one fixed gain instead of a moving loudness filter, and re-measured: about 1 dB of gain movement per beat against about 7 dB with the old filter.

## 2026-12-24: the recipe's own gate tests could not fail
- **Where it resisted:** five of the recipe's six gate tests exit 0 when broken and the sixth never passes; my first demonstration of this mis-tested one gate.
- **What was done:** a gate check that can fail, a corrected demonstration, and a self-test (56 checks, 34 deliberate breaks) in [Mycroft #123](https://github.com/nikbearbrown/mycroft/pull/123).

## 2026-12-24: the first final review scored the work film 9 of 12
- A three-step check appeared only at the end, had no way to read its result, and the rule had only been tested on its mirror side. The test is now on screen early, the result has a reading guide, and the rule's prediction was checked at two other prices (1.70 predicted, 1.71 measured; 9.07 predicted, 9.08). The first 4K masters also held still too long, and the work Short ended with 0.93 s of silence; both fixed and re-measured.

## 2026-12-24: getting the records onto `main`
- **Where it resisted:** my branch had drifted far from `main`; a pull request straight from it conflicted on files `main` already held, and my first attempt used a second branch you had not asked for.
- **What was done:** a merge commit on my own branch (main plus the Week 36 files, a plain fast-forward push, no force), [#681](https://github.com/nikbearbrown/humanitarians-youtube/pull/681); the extra branch and its pull request were removed.

## Still open
- YouTube and Drive links (placeholders in both READMEs); weekly hours; the 4K masters are not yet watched in full.
