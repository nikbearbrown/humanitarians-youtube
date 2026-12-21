# Weekly Report: week of 2026-12-14

**Project:** Brutalist (source-grounded hallucination verification)
**PM:** Tanmay Sangam
**Fellow:** Nilay R. ([@NilayRaut](https://github.com/NilayRaut))
**Week:** December 14 – December 20, 2026
**Total hours:** 21.88 ([hours file](../weekly-hours/2026-12-14-weekly-hours.md))

---

## Summary

This week tested how hallucination checkers treat RAGTruth's "true but not in the source" spans, on the train split only.

- **Claim-check exploration:** the two checkers not trained on RAGTruth flag these spans 10–19 points less often than other unsupported content in QA and summaries.
- **Label check:** an AI-judged check of 60 of these labels confirmed "true and not in the source" for only 40% of them.
- **Verification:** seven checks on the exploration; the numbers reproduce, the reading is still open.
- **Open question:** RAGTruth can't tell whether the gap comes from the content being true or just subtle.

---

## Work Completed

### Research

#### 1. Claim-Check Exploration on RAGTruth Train
*Research · Experiment*
- Four open checkers (LettuceDetect, HHEM-2.1-Open, MiniCheck, FactCG) run on train `implicit_true` spans and matched controls.
- Predictions and the codebook were committed before any results.
- **Split:** I set the question, scope and rules and reviewed the results. Claude Code built the pipeline, ran the checkers and wrote the write-up and predictions.
- **Deliverable:** write-up, results tables, figures and a local demo
- **Links:**
  - [Write-up](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/README.md)
  - [Results tables](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/results/tables.md)
  - [Flag-rates figure](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/figures/flag-rates.png)
- **Status:** Complete; numbers verified, reading not yet verified

#### 2. Label Check (60 Train Spans)
*Research · Data Audit*
- Two AI raters (Claude agents, same model) judged 60 `implicit_true` spans against a codebook committed first.
- 24 confirmed true and not in the source; 9 were in the source; 5 were false; 22 were filler or uncheckable.
- AI-only, so the agreement (κ 0.91) is an upper bound.
- **Deliverable:** codebook, judgements and label-check figure
- **Link:** [Label-check figure](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/figures/label-check.png)
- **Status:** Complete; 6 of 60 verdicts re-checked

#### 3. Verification
*Research · Verification*
- Seven checks: test split never loaded, predictions before results, measurement on 5 units, numbers reproduce on re-run, label items re-judged, outside claims checked against sources, demo behaves as described.
- **Split:** I ran steps 1–4 and 7; Claude Code ran steps 5 and 6 and wrote the spot-check script and label-item viewer.
- **Deliverable:** verification log, spot-check script, label-item viewer
- **Link:** [VERIFICATION.md](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/VERIFICATION.md)
- **Status:** Complete

#### 4. Follow-On Research: Swap Control, Label Check v2, Lenient-Rule Plan, Paper Skeleton
*Research · Planning*
- Swap-control pilot: 85 candidate true/false pairs gave 29 usable pairs, below the gate of 60 set in advance, so no checker was run.
- Label check v2: 120 train spans judged with a revised codebook (32 of 120 true and not in the source; κ 0.84, AI raters).
- A plan for the lenient rule, and a paper skeleton with a confirmed reference list.
- **Split:** I set the direction and reviewed the outputs; Claude Code and Claude agents built and ran them.
- **Links:** [swap control](https://github.com/NilayRaut/humanitarians-fellowship/commit/2f0e134051cff35af8bab54c01b4c3f29da8a149), [label check v2](https://github.com/NilayRaut/humanitarians-fellowship/commit/bb736e16ef331ddf8e38d4f2f7e254548c333b9b), [lenient-rule plan](https://github.com/NilayRaut/humanitarians-fellowship/commit/ff8d6450f27c7cbfd12e422206c1ba5a64604913), [paper skeleton](https://github.com/NilayRaut/humanitarians-fellowship/commit/0c4da2206551fcf222b3d64d43bb00d6d00f63a6)
- **Status:** Complete; reviewed

### Reporting

#### 5. Weekly Report, Deck and PM Updates
*Documentation · Reporting*
- Updated last week's report after missing the 12/15 office hours; replied to my PM on 12/14 and sent last week's update on 12/16.
- **Split:** Claude Code drafted this report, the deck and the frictional logs; I reviewed them, asked for changes and sent the PM emails.
- **Deliverable:** this report, the deck, frictional logs
- **Links:**
  - [Deck](../2026-12-20-weekly-presentation/slides.html)
  - [Frictional log](FRICTIONAL.md), [research frictional log](../2026-12-18-claimcheck-exploration/FRICTIONAL.md)
  - [Fork commit 1598fcd](https://github.com/NilayRaut/humanitarians-youtube/commit/1598fcd410fd43a19c863e0dbac2058c4a1887d2)
- **Status:** Complete; posted on the [PR #485](https://github.com/nikbearbrown/humanitarians-youtube/pull/485) branch (still no direct-post access)

### Video

#### 6. Videos: Weekly Progress Update and "How Do You Check a Fact-Checker?"
*Documentation · Video Production*
- Scripts, shot lists and fact checks drafted by Claude Code from my notes and sources; rendered in 16:9 and native 9:16 (about 1:22 and 1:24).
- **Links:**
  - [Videos on Drive (16:9 and 9:16)](https://drive.google.com/drive/folders/1LhU2F3A0_9tCAUDVJkoBG585q1iudehB?usp=sharing)
  - [Progress update folder](../2026-12-20-progress-week-of-12-14/README.md), [STEM video folder](../2026-12-20-checking-a-fact-checker/README.md)
- **Status:** Complete

---

**Presentation:** not presented. I missed the 12/15 office hours and the first Friday office hours on 12/18. The next one is 12/25 (Christmas), so it isn't confirmed.

**Challenges:**
- RAGTruth can't separate "true" from "subtle": only 84 controls in QA and summaries.
- The label check is AI-only, so its agreement is an upper bound; 54 of 60 verdicts are unchecked.
- Still no direct-post access, and no presentation slot this week.

**Goals for next week:** decide the codebook for the 101-span test audit and start it; review the true-vs-false swap; present at Friday office hours.

**AI use:** Claude Code did the analysis, figures and write-up, and drafted this report, the deck and the video scripts.
