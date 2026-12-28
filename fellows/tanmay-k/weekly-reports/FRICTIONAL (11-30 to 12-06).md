# Frictional log: 2026-11-30 to 2026-12-06 (Week 34)

**Reviewed by Tanmay.** Dated entries for the week as a whole; each film folder keeps its own detailed log ([work video](https://github.com/nikbearbrown/humanitarians-youtube/blob/main/fellows/tanmay-k/2026-12-06-weight-on-paper-mycroft/FRICTIONAL.md), [topic video](https://github.com/nikbearbrown/humanitarians-youtube/blob/main/fellows/tanmay-k/2026-12-06-the-average-says-nothing-is-there-stem-video/FRICTIONAL.md)). Drafted 2026-12-07 with Claude from those logs and the week's records, after the work was done rather than while it happened.

## 2026-12-06: the work video's numbers had no file a viewer could open
- **Tried and expected:** cite the sensitivity counts in the film.
- **Where it resisted:** the counts came from a measurement kept only on my machine.
- **What was done:** the measurement became a second Mycroft change, [#102](https://github.com/nikbearbrown/mycroft/pull/102), merged as `6de4fc7`; the film now cites the committed file.

## 2026-12-06: two different measures put side by side
- **Where it resisted:** "a fifth of one simulator's score" and "changed the recommendation in 19 of 300 requests" are different things.
- **What was done:** the film says they are two measures and gives the mechanism, checked by listing the eight pass-or-fail combinations of the other three criteria.

## 2026-12-06: the topic had to be a real one
- **Where it resisted:** my first pick was a topic I invented, not a folder in the library; the second draw was already a finished library film.
- **What was done:** redrew from the real library folders and swept every branch read-only; no fellow had covered phase transitions or free energy ([`TOPIC-DECISION.md`](https://github.com/nikbearbrown/humanitarians-youtube/blob/main/fellows/tanmay-k/2026-12-06-the-average-says-nothing-is-there-stem-video/TOPIC-DECISION.md)).

## 2026-12-06 to 12-07: the topic video's measurement and pictures
- A running-total bug in my first Ising program was fixed, then the program was checked against an exact count of all 65,536 states of the 4×4 grid. The hop trend is stated as a trend, with the steps, not as a law.
- A 4×4 grid has only 17 possible scores, so the histograms showed gaps that are not in the physics; redrawn on the real values. Text that merged into graphs in the Short was moved clear after my review.
- A stray vowel burst the voice added at 3:38 to 3:40 of the long film was silenced; both masters now reach about -14 LUFS.

## 2026-12-07: getting the records onto `main`
- **Where it resisted:** my first pull request conflicted with `main` (the branch was 1,242 commits behind), and my description wrote "#101 and #102", which GitHub linked to two other fellows' pull requests instead of my two Mycroft ones.
- **What was done:** rebuilt as one commit on current `main` ([#537](https://github.com/nikbearbrown/humanitarians-youtube/pull/537), merged), closed the first, and replaced the bare numbers with full repository links.

## Still open
- Page and section numbers inside the cited books and papers were not checked (the topic FACTCHECK rows say "page not checked"; formulas and numbers were recomputed instead); YouTube links; slides for this week; hours.
