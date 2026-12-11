# Frictional log — ML for SERS Review Paper (Paper 2 of 3), Week of 2 Nov

## 2026-11-02 — revising Section 5.2, Ensemble Approaches for Monitoring Robustness

- **Period:** 1–7 Nov 2026 (week 1 of the 1 Nov 2026 – 31 Jan 2027 agreement)
- **Video (progress):** https://drive.google.com/file/d/1pyolUrg2nrINzD8jB5RwUesq8NBwQUzG/view?usp=share_link — *Week of Nov 2: Ensembles for Monitoring*
- **Evidence folder:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/kumar-n/11022026_ProjectUpdate
- **Evidence:** paper draft, with the original and current versions of
  Section 5.2 (https://docs.google.com/document/d/1yMAE0CghIcEXnI67sW6jCQ1tVSY3qqnLF1kgoWTtlKo/edit);
  video files `README.md`, `beat_sheet.json`, `scenes.py`, `FACTCHECK.md`
  and `PROMPTS.md` in this folder
- **Backfilled:** written in December 2026 from the video materials and drafts,
  not during the week it describes.
- **Supervisor updates:** bi-weekly progress meetings with Edward Olano
  continued; not written up or committed to GitHub at the time.

**What I was working on.** Section 5.2 of the review, on keeping a
continuous monitoring system robust. It makes three claims: averaging
predictions over a time window reduces false alarms, running several models
in parallel and flagging disagreement quantifies uncertainty, and an
autoencoder trained on normal spectra can flag anything unusual. The goal
was to find out how much evidence each claim actually had.

**What I tried, and what I expected.**
- I expected the averaging-window trade-off to be complete as written, since
  the draft already named it.
- I expected the ensemble claim to need little work, because Section 3.3 had
  already covered ensembles.
- I expected that a wastewater autoencoder study, once found, would close the
  anomaly-detection gap.

**Where it resisted, and what I did next.**
- **The averaging window named a trade-off but not what it depends on.** A
  short window catches real events fast but lets noise through; a long window
  hides noise but catches events late. I added the rule the draft lacked: set
  the window from the sensor's real noise level and how fast the system needs
  to react.
- **The ensemble evidence is analogy, not direct proof.** I linked the claim
  to the Xi et al. (2025) system from last week, where models using one sensor
  channel had 20–40% more error than the fused model (30% for lead on the
  graphene channel, 20% for atrazine on the SERS channel, 40% for
  nanoplastics on the quantum-dot channel). But that is one jointly trained
  fused model, not separate models disagreeing. My revision called it
  "direct, quantified evidence"; the fact-check showed it is evidence by
  analogy, and the video says so. The paper still needs softening.
- **Section 3.3's rule still governs.** Combining sources helps only when
  they fail independently. The revision carries that condition forward
  instead of treating more models as automatically safer.
- **Anomaly detection is still unvalidated for SERS, and I confirmed the
  gap.** The closest precedent is Russo et al. (2020), a 1D-CNN autoencoder on
  in-sewer multivariate monitoring data, which flagged some anomalies the
  expert had not labeled. It is a conference paper, it uses process data rather
  than spectra, and its authors say the result could not yet be quantified.
- **I overstated that study too, and left it uncited.** My revision said it
  "successfully flagged anomalies a domain expert's manual labeling had
  missed," which reads as a measured success. The fact-check narrowed it to
  "flagged some anomalies the expert had not labeled." The revision also
  described the study without citing it. Both fixes are still needed in the
  paper.
- **The Xi et al. split still applies.** Their random split of overlapping
  windows puts their accuracy figures at likely Tier 3 under Section 3.4, as
  noted last week.

**What Claude contributed, and what I did with it.**
- During research: I used AI mostly to find links to relevant papers. I read
  those papers myself, asked AI whether my reading of them made sense, and
  then rewrote Section 5.2 against the guidelines we had set for every
  section.
- Video: I gave Claude my original and revised Section 5.2 and the change
  log, and asked it to write the beat sheet, the Manim scene files and the
  fact-check. I approved the beat structure before any files were written,
  and reviewed the results.
- Accepted: the fact-check's two softenings, from "direct, quantified
  evidence" to evidence by analogy, and from "successfully flagged" to
  "flagged some"; labelling the averaging graphic as illustrative and the
  classifier and autoencoder graphic as schematic.
- Rejected or changed: the assumption that more models always make a
  monitoring system safer, which Section 3.3 and the Xi et al. result both
  contradict.
- This log was drafted with Claude from my beat sheet, scenes and fact-check.
  I reviewed and corrected it.

**What I understand now, and what I still do not.**
- Understood: the three claims in one section can rest on three different
  kinds of evidence, here reasoning, analogy and a confirmed gap, and the
  text should say which is which.
- Understood: fusing sensor channels and ensembling separate models are
  different things, even when both combine information.
- Understood: I tend to upgrade evidence in the wording. "Direct" and
  "successfully" both came from my revision, and both had to come back
  down. This is the same pattern as the Section 5.1 drift claim last week.
- Still open: cite Russo et al. (2020) in Section 5.2; soften "direct,
  quantified evidence" to "analogous evidence"; soften "successfully flagged"
  to "flagged some anomalies the expert had not labeled."
