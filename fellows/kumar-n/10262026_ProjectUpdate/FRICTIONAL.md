# Frictional log — ML for SERS Review Paper (Paper 2 of 3), Week of 26 Oct

## 2026-10-26 — revising Section 5.1, What Changes in Continuous Operation

- **Period:** 25–31 Oct 2026 (week 13 of the 1 Aug – 31 Oct agreement)
- **Video (progress):** https://drive.google.com/file/d/1yMdN5XiOobqkjfaGF-cyyDFTi2NEx1f2/view?usp=share_link — *Week of Oct 26: Continuous Monitoring*
- **Evidence folder:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/kumar-n/10262026_ProjectUpdate
- **Evidence:** paper draft, with the original and current versions of
  Section 5.1 (https://docs.google.com/document/d/1yMAE0CghIcEXnI67sW6jCQ1tVSY3qqnLF1kgoWTtlKo/edit);
  video files `README.md`, `beat_sheet.json`, `scenes.py`, `FACTCHECK.md`
  and `PROMPTS.md` in this folder
- **Backfilled:** written in December 2026 from the video materials and drafts,
  not during the week it describes.
- **Supervisor updates:** bi-weekly progress meetings with Edward Olano
  continued; not written up or committed to GitHub at the time.

**What I was working on.** Section 5.1 of the review, on what changes when a
SERS model runs continuously instead of once. This is the first week of
Section 5, and from this week updates are weekly rather than biweekly. The
section makes three recommendations for continuous monitoring: use temporal
models, correct for sensor drift, and process data at the edge. The goal was
to check whether each one was supported, and to give each its reasoning.

**What I tried, and what I expected.**
- I expected the temporal-model recommendation to be self-explanatory, since
  monitoring data obviously arrives over time.
- I expected drift to remain what the draft called it: a recognized
  engineering need with limited experimental validation, and no SERS
  measurement to cite.
- I expected edge computing to stay a proposal, since the draft offered it
  as the practical approach without a working example.

**Where it resisted, and what I did next.**
- **The temporal-model recommendation had no reason attached.** The draft
  said models built for independent data would miss temporal dependencies,
  but not why that matters in practice. I added the missing why: a model that
  judges each spectrum alone has no memory, so a one-off noise spike and a
  real contamination event can look the same to it. A temporal model such as
  a CNN-LSTM sees the history and can tell a blip from a trend.
- **Drift turned out to have been measured.** Xi, Nicolas and Wei (2025,
  *Water*) built a multi-modal sensor array with a SERS channel. In a 72-hour
  laboratory flow-through test, its SERS signal changed by less than 1.6%,
  within ISO 15839. The system then ran for 24 hours in a real river. The
  draft's claim of little validation was out of date.
- **I overstated what that study showed, and the fact-check caught it.** My
  revision described the drift as measured over 72 hours "under real field
  conditions," within "commonly accepted field-sensor tolerance." In the
  paper these are separate results: drift came from the 72-hour lab test, the
  field run was a separate 24-hour deployment, and the 10% field-sensor
  tolerance came from a matrix-interference study, not the drift test. The
  video states the tests separately; the paper still needs the same fix.
- **The evidence has three limits, and the section has to keep them.** Drift
  was measured for days, not the weeks wastewater monitoring needs. The field
  run lasted one day. And SERS was one sensor among three, alongside a
  graphene field-effect transistor and quantum-dot fluorescence, so the
  result is not evidence about a SERS-only system.
- **Edge computing now has a demonstration.** One spectrum a minute is 1,440
  a day per site. The same Xi et al. system ran its CNN-LSTM on a small
  onboard computer (a Jetson Nano) in 31 milliseconds per reading, under 12
  watts, on battery power. The draft's recommendation to process locally and
  send only alerts is now backed by a working system.
- **The study fails the paper's own validation test.** Xi et al. split their
  28,000 samples randomly into training, validation and test sets, using
  overlapping five-second windows. By the paper's Section 3.4 framework, that
  makes their accuracy figures likely Tier 3. Citing them for drift and
  edge performance is fine; citing their accuracy as deployment evidence
  would contradict our own framework.
- **The study's methods and results disagree on field duration.** The
  methods mention 14 days of field data at two river sites, but the results
  report one 24-hour deployment. I cite the 24-hour figure, since that is
  what the results support.

**What Claude contributed, and what I did with it.**
- During research: I used AI mostly to find links to relevant papers. I read
  those papers myself, asked AI whether my reading of them made sense, and
  then rewrote Section 5.1 against the guidelines we had set for every
  section.
- Video: I gave Claude my original and revised Section 5.1 and the change
  log, and asked it to write the beat sheet, the Manim scene files and the
  fact-check. I approved the beat structure before any files were written,
  and reviewed the results.
- Accepted: the fact-check's correction separating the 72-hour lab drift
  test from the 24-hour river deployment; leaving the 10% tolerance figure
  out of the video; labelling the time series as illustrative and the
  timeline as not to scale.
- Rejected or changed: the draft's claim that drift correction had limited
  experimental validation, which was out of date once I read the Xi et al.
  paper.
- This log was drafted with Claude from my beat sheet, scenes and fact-check.
  I reviewed and corrected it.

**What I understand now, and what I still do not.**
- Understood: continuous monitoring is a different problem from one-off
  classification. Memory is what lets a model separate a real event from
  noise.
- Understood: "measured" needs a timescale and a setting attached. Days in
  a lab, one day in a river and weeks in wastewater are three different
  claims.
- Understood: a multi-sensor result is not a SERS result. When SERS is one
  channel of three, the evidence supports the system, not SERS alone.
- Understood: the paper's own tier framework applies to the studies it cites
  in later sections, not only to the classification studies in Section 3.
- Still open: reword the Section 5.1 drift paragraph to separate the 72-hour
  lab test from the 24-hour field deployment; consider noting that Xi et
  al.'s random split likely places their accuracy figures at Tier 3.
