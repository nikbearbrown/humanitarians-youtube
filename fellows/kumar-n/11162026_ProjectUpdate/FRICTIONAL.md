# Frictional log — ML for SERS Review Paper (Paper 2 of 3), Week of 16 Nov

## 2026-11-16 — rewriting Section 6, Conclusion

- **Period:** 15–21 Nov 2026 (week 3 of the 1 Nov 2026 – 31 Jan 2027 agreement)
- **Video (progress):** https://drive.google.com/file/d/1VgQSdMrLPI6K5faxSVIIzN2WaYy7D1aF/view?usp=share_link — *Week of Nov 16: The Conclusion*
- **Evidence folder:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/kumar-n/11162026_ProjectUpdate
- **Evidence:** paper draft, with the original and current versions of
  Section 6 (https://docs.google.com/document/d/1yMAE0CghIcEXnI67sW6jCQ1tVSY3qqnLF1kgoWTtlKo/edit);
  video files `README.md`, `beat_sheet.json`, `scenes.py`, `FACTCHECK.md`
  and `PROMPTS.md` in this folder
- **Backfilled:** written in December 2026 from the video materials and drafts,
  not during the week it describes.
- **Supervisor updates:** bi-weekly progress meetings with Edward Olano
  continued; not written up or committed to GitHub at the time.

**What I was working on.** The conclusion of the review. The original listed
two gaps, validation and generalization, and stopped there. With Sections 2
to 5 revised, the conclusion had to say what the whole review now shows, and
what someone should do about it.

**What I tried, and what I expected.**
- I expected the conclusion to be a summary of the sections, which would be
  the easiest part of the paper to write.
- I expected the two gaps in the original to survive as the conclusion's main
  points.
- I expected a conclusion written last to be consistent with everything
  above it.

**Where it resisted, and what I did next.**
- **A summary was not enough; the conclusion needed a thesis.** I rebuilt it
  around one question: is the real obstacle for SERS machine learning the
  choice of algorithm? The revised answer is no, it is the evidence. Section
  3 shows classical methods staying competitive at typical sample sizes;
  Section 4 shows no general advantage for transformers in a controlled
  benchmark, which used general Raman data, not SERS; Section 5 shows
  monitoring only over short timescales inside multi-modal systems. Most
  studies sit at Tier 3, and none in this review met Tier 1. High accuracies
  show promise, not readiness.
- **Two abstract gaps became six concrete practices.** Fit preprocessing on
  training data only; split by sample, not by spectrum; hold out a substrate
  batch and an instrument; report preprocessing parameters; compare new
  models against a tuned classical baseline; and state the validation tier
  behind every claim. Most of these need no new methods.
- **The conclusion now says who can close the gap.** Independent substrate
  batches, samples collected over long periods, independent reference
  measurements and documented acquisition conditions are routine laboratory
  work for chemists. They are also what Tier 2 and Tier 1 validation require.
- **The conclusion contradicted Section 4.6.** It said deep learning helps
  mainly on large datasets "and under genuine distribution shift." Section 4.6
  reports the opposite: models perform poorly when site, instrument or
  substrate change. The fact-check flagged it, and it was left out of the
  video. I added a source for the distribution-shift statement in the following
  week, before the 23 November review; that work is recorded in the
  23 November log.
- **A cross-reference pointed to a section that did not exist.** The
  conclusion cited Section 2.7, but Section 2 ended at 2.6 when this was
  checked. I added Section 2.7 in the following week, before the 23 November
  review, so the reference now resolves.
- **Small errors survived to the final draft.** A stray page number ("27")
  sat inside the first paragraph, and the last sentence had no final period.
  A conclusion written after everything else is also the one read least
  carefully.
- **No change log this week.** For the earlier sections I gave Claude a
  change log alongside the two drafts. This time I did not, so the changes
  for the video were inferred from the two drafts, and I approved them before
  the beat sheet was written.

**What Claude contributed, and what I did with it.**
- During research: I used AI mostly to find links to relevant papers. I read
  those papers myself, asked AI whether my reading of them made sense, and
  then rewrote Section 6 against the guidelines we had set for every section.
- Video: I gave Claude my original and revised Section 6, and asked it to
  write the beat sheet, the Manim scene files and the fact-check. With no
  change log, Claude inferred the changes from the two drafts; I approved
  them and the beat structure before any files were written.
- Accepted: the fact-check's three paper fixes (the distribution-shift
  conflict, the Section 2.7 reference and the stray page number); keeping
  "none in this review" on the Tier 1 claim so it stays scoped.
- Rejected or changed: the original conclusion's framing of two abstract
  gaps, which I replaced with a thesis and six practices.
- This log was drafted with Claude from my beat sheet, scenes and fact-check.
  I reviewed and corrected it.

**What I understand now, and what I still do not.**
- Understood: a conclusion should answer a question, not repeat the
  sections. Asking "algorithm or evidence?" gave every section's findings
  somewhere to land.
- Understood: recommendations are more useful as practices someone can
  adopt tomorrow than as gaps someone else should fill.
- Understood: the conclusion is the section most likely to contradict the
  rest of the paper, because it is written from memory of the sections
  rather than from their text.
- Resolved the following week: the distribution-shift statement is now
  sourced, and Section 2.7 now exists.
- Still open: remove the stray "27" and add the final period.
