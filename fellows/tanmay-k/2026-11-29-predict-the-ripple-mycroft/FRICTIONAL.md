# Frictional Log: predict-the-ripple (Week 33 work video, long and Short)

**Record provenance:** drafted 2026-11-30 with Claude from this folder's own records (`ANGLE.md`, `FACTCHECK.md`, `PEDAGOGY.md`, `PROOF-REVIEW.md`) and the session's measurements, after the work was done rather than while it happened. **Review by Tanmay: pending.** Every entry points at the record it comes from.

## 2026-11-30: a README claim the rerun disproved
- **Work and expectation:** add a whole-run audit to the Portfolio Price Fetcher recipe ([nikbearbrown/mycroft#97](https://github.com/nikbearbrown/mycroft/pull/97), merged as `ec0744c`), and explain what it found.
- **Where it resisted:** my first README said the three rows that differ were stale step-6 output. Running step 6 again in a scratch copy gave the same three. The cause is that step 6 takes each step's status from the recipe's text, which still marks steps 2, 4 and 6 as open to-dos.
- **What was done:** the audit gained a "recipe against scripts" table, and the README, the run-log entry and the pull-request text were corrected before the pull request was opened (`FACTCHECK.md`).

## 2026-11-30: the audit's break tests did not match my expectations
- **Where it resisted:** the first run of the self-test showed that my written expectations were exactly right for 7 of 18 single changes. The other 11 missed rows that depend on a changed thing: a removed file also moves a hash row and the log's path row, not the row I had expected; a deleted flag also moves the report's counting sentence.
- **What was done:** in every miss the audit was right and the expectation wrong, so the expectations were rewritten from the logic of the rows and nothing in the audit changed. That became the film's angle (`ANGLE.md`, the first-list table in `FACTCHECK.md`).

## 2026-11-30: tallies in my own notes were wrong
- **Where it resisted:** the first angle note said "5 moved exactly one row, 12 moved more, 10 crossed a stage". Recounting from the committed results, with a clear rule for what counts as moved, gave 3, 15 and 11 (largest change 9), and one of the 18 had run on a different folder.
- **What was done:** the film and the descriptions use the recounted figures, and the picture says one change ran on the quality-duplicate folder (`FACTCHECK.md`, `PROOF-REVIEW.md`).

## 2026-11-30: the first Short draft was rushed
- The first Short draft packed eight lines and five new terms into the first minute and did not say what the recipe was. It was rewritten with the setting first, one example and one statistic, and checked by hand for a spoken pace near 3.4 words a second (`PEDAGOGY.md`).

## 2026-11-30: two homophones the recognisers disagreed on
- "Plain" and "pull" were heard as "playing" and "poll" by different speech models on the same take. No voice-only change satisfied both, so two words in the script were changed and the text re-signed (`PEDAGOGY.md`).

## 2026-11-30: measuring changed the pictures
- Five stills showed the two rows that already differ (L3, L6) as agreeing; the audit says they differ. Caught when the grid was wired to the audit's real states; the stills and legend were corrected. Two beats sat still for 5.6 and 6.0 s and two held their finished picture under 2 s; each was fixed and the previews re-checked (`PROOF-REVIEW.md`).
- The masters were compiled with an explicit BT.709 matrix and tags; solid fills read back within 2 levels.
