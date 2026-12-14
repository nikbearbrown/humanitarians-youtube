# Frictional log — ML for SERS Review Paper (Paper 2 of 3), Week of 23 Nov

## 2026-11-23 — whole-paper review and conversion to Overleaf

- **Period:** 22–28 Nov 2026 (week 4 of the 1 Nov 2026 – 31 Jan 2027 agreement)
- **Video (progress):** https://drive.google.com/file/d/1Xe0Hc_ZWNPN7BQspyqsduYa561WXX8kl/view?usp=share_link — *Week of Nov 23: Ready for Review*
- **Evidence folder:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/kumar-n/11232026_ProjectUpdate
- **Evidence:** initial Google Docs draft
  (https://docs.google.com/document/d/1yMAE0CghIcEXnI67sW6jCQ1tVSY3qqnLF1kgoWTtlKo/edit);
  final Overleaf draft
  (https://www.overleaf.com/project/6afb959e39f607819b8eee47); whole-paper
  change log; video files `README.md`, `beat_sheet.json`, `scenes.py`,
  `FACTCHECK.md` and `PROMPTS.md` in this folder
- **Backfilled:** written in December 2026 from the video materials and drafts,
  not during the week it describes.
- **Supervisor updates:** bi-weekly progress meetings with Edward Olano
  continued; not written up or committed to GitHub at the time.

**What I was working on.** The whole paper as one document, for the first
time since the section-by-section rewrite began in August. Kunal had left the
project by this point, so I did the review alone. The work had two parts: a
full review of the text and every reference, and moving the manuscript from
Google Docs, with placeholder [U-xx] citation codes, into LaTeX on Overleaf
as a submission draft for Professor Brown.

**What I tried, and what I expected.**
- I expected a full review to change the core argument somewhere, after
  three months of section-level rewriting by two people.
- I expected the reference list to be mostly settled, since each section's
  citations had been checked when that section was rewritten.
- I expected the Overleaf conversion to be mechanical formatting.

**Where it resisted, and what I did next.**
- **The core argument held.** Validation, not algorithms, is still the
  bottleneck. Almost every change had one of four reasons: accuracy,
  consistency, readability or completeness.
- **The reference audit still found errors.** I checked every reference
  against the original paper. [U-51] was cited as Hajikhani et al. but is
  actually by Hegde et al. [U-23] was used as a PCA-LDA example but is an SVM
  study. Ho et al. was used as a SERS example but used conventional Raman.
  Russo et al.'s expert-missed anomalies turned out to be the authors'
  hypothesis, not a demonstrated finding. Section-level checks had not caught
  these because each section was checked on its own claims, not against the
  whole reference list.
- **The tier thresholds were inconsistent.** The earlier draft asked for at
  least 100 samples per class for Tier 1 but 200 for Tier 2, so the lower tier
  demanded more than the higher one. I set explicit thresholds of at least 100
  independent samples per class for Tier 2 and 200 for Tier 1, adapted from
  Collins et al. (2016), and the paper states the adaptation.
- **Applying the tiers evenly moved a headline study.** Huang et al.'s
  66,000-spectrum study had been placed on the Tier 2 and Tier 3 boundary. Most
  of those spectra were augmented, so counted as independent samples it falls
  to Tier 3. Dong et al. only approaches Tier 2: its external cohort had just
  58 healthy controls, and its headline figures came from the internal test
  set. Of the studies tabulated, one approaches Tier 2 and none meets Tier 1.
- **Readability and completeness needed real work.** The audience is
  chemists, so machine learning terms got definitions and drafting notes came
  out. The abstract, conclusion and declarations were added or completed.
- **Earlier open items were closed.** Section 2.7 now exists; the
  deep-learning distribution-shift statement in the conclusion is now sourced
  to Sineesh and Kamsali; and Russo et al. is framed as a hypothesis.
- **The Overleaf conversion was not just formatting.** Replacing every [U-xx]
  code with a numbered reference forced each code to resolve to one real
  paper. The final draft has 61 numbered ACS references, a title page with
  affiliations and a corresponding author, an abstract and keywords, numbered
  sections, three tables and linked cross-references.
- **The Section 5.1 drift wording is still wrong in the final draft.** It
  still implies the 72-hour drift result came from the field. This is the
  third time this error has been flagged, after Sections 5.1 and 5.3, and it
  went to Professor Brown uncorrected. I have since corrected it to
  separate the 72-hour laboratory test from the 24-hour field deployment.

**What Claude contributed, and what I did with it.**
- During research: I used AI mostly to find links to relevant papers. I read
  those papers myself, asked AI whether my reading of them made sense, and
  then revised the paper against the guidelines we had set for every section.
  The reference audit was my own work, checking each reference against the
  original paper.
- Video: I gave Claude my whole-paper change log and the initial and final
  draft PDFs, and asked it to write the beat sheet, the Manim scene files and
  the fact-check. I approved the beat structure, including the Overleaf beat,
  before any files were written, and reviewed the results.
- Accepted: the fact-check's confirmation of the Russo et al. correction
  against the source, and its flag that the Section 5.1 drift wording was
  still uncorrected.
- Rejected or changed: the earlier tier thresholds, which demanded more of
  Tier 2 than Tier 1, and the earlier placement of Huang et al. near Tier 2.
- This log was drafted with Claude from my beat sheet, scenes and fact-check.
  I reviewed and corrected it.

**What I understand now, and what I still do not.**
- Understood: checking sections one at a time does not check the paper.
  Some errors only show up when every reference is read against the whole
  reference list.
- Understood: count independent samples, not spectra. Augmented spectra can
  make a dataset look large without adding evidence.
- Understood: a framework has to be applied evenly to the paper's own
  favourite examples, or it is not a framework.
- Understood: a known error can survive repeated flagging if the fix lives
  only in the video and never reaches the paper.
- Done: the draft was sent to Professor Brown by email, and the Section 5.1
  drift wording has since been corrected.
- Feedback: Professor Brown's written feedback arrived the following week;
  it is recorded in the 30 November log.
