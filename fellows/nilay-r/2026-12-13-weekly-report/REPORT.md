# Weekly report — week of 2026-12-07

**Project:** Brutalist (source-grounded hallucination verification)  
**PM:** Tanmay Sangam  
**Fellow:** Nilay R. ([@NilayRaut](https://github.com/NilayRaut))  
**Reporting period:** Mon 2026-12-07 to Sun 2026-12-13

- **Deck:** [slides.html](slides.html) (arrow keys or space to move; `f` for fullscreen)
- **Presentation:** to be presented at Prof. Brown's office hours on Tue 12/15. Nothing was presented this week: on Tue 12/08 my microphone failed and Prof. Brown couldn't hear me, and on Thu 12/10 no host joined.
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md); the week's research has its own in [2026-12-07-direction-and-wice-pilot/](../2026-12-07-direction-and-wice-pilot/FRICTIONAL.md).
- **Posting:** I still can't post directly to the repo, so this week's work is on the [PR #485](https://github.com/nikbearbrown/humanitarians-youtube/pull/485) branch. My PM wrote on 12/10 that he has raised the access issue with Prof. Brown.

## Summary

I stress-tested my research direction, shortlisted a controlled alternative (E′), and built its pilot on the WiCE dataset. The sample and the rules were committed before any judging. The first estimate lands right at the bar I set (about 200 clean pairs), so it can't decide the direction on its own yet. A second pilot (a timed audit) is next, and the direction decision goes to Prof. Brown.

## What I did this week

Details, findings and tags for each item: [2026-12-07-direction-and-wice-pilot/](../2026-12-07-direction-and-wice-pilot/README.md).

- **Label mapping decided (12-07).** The strict rule ignores `implicit_true` for every label type; the original RAGTruth fields stay as columns; the hand audit stays at the 101 test spans. Evidence: [decisions log](https://github.com/NilayRaut/humanitarians-fellowship/blob/10191bac8a12c3c8e7da7a2363c271d43766525b/research/decisions.md).
- **Last week's report finished and submitted (12-07).** Evidence: fork commits [a8d5b6c](https://github.com/NilayRaut/humanitarians-youtube/commit/a8d5b6c5e3fe8f023fadf1aad0a5e9b43ab40285) and [74e861f](https://github.com/NilayRaut/humanitarians-youtube/commit/74e861fc76edfcc0f497d1c469923353fca910b8); dated updates to the research question and plan after the 12-06 direction change: [d6101fa](https://github.com/NilayRaut/humanitarians-fellowship/commit/d6101fa3277d0ed00dff403dd85e8ba9b484543d), [06176e8](https://github.com/NilayRaut/humanitarians-youtube/commit/06176e81451d397de20a7e2482a222c114b826c4).
- **Office hours (12-08) and follow-up (12-09).** Attended on Teams; my microphone failed, and Prof. Brown asked me to email my questions. On 12-09 I emailed him (CC my PM) about repo access and the direction question, sent my PM the weekly update, and updated last week's presentation line ([8dfcb45](https://github.com/NilayRaut/humanitarians-youtube/commit/8dfcb45785f60e83ff9af1f8c05af70df0b17383)). The emails themselves aren't public.
- **Direction review (12-10 to 12-11).** Reviewed the current plan against eight alternatives with a written rubric. The detector half of my plan answers itself (detectors trained on RAGTruth learned these spans as hallucinations), and a 2026 preprint (Gómez García) already covers it; the truth audit is still open. E′ was shortlisted. Evidence: [direction review](https://github.com/NilayRaut/humanitarians-fellowship/blob/3be7e0611ea393f63374d8a6406fc702068397c1/research/direction-review-2026-12-11.md).
- **E′ pilot on WiCE (12-12).** Built the pipeline and counted 284 candidate claims (233 under the tight rule). Committed the 25-item sample and the rules before judging ([1e9bd20](https://github.com/NilayRaut/humanitarians-fellowship/commit/1e9bd20db3ce89a3aca6e3c4cccd807462357db3), [b4362a7](https://github.com/NilayRaut/humanitarians-fellowship/commit/b4362a7c87c5f84467b80d25315a7c21d43d7fea)). Merged research PR #1 ([3cde783](https://github.com/NilayRaut/humanitarians-fellowship/commit/3cde78329e452168a08c38cce689d8a85dfd0590)); the pilot is in [research PR #2](https://github.com/NilayRaut/humanitarians-fellowship/pull/2).

## Findings this week

| Finding | Status |
|---|---|
| WiCE: 284 train + test claims survive the filters; 233 under the tight rule | Mine (own script); the tight count AI-assisted, reproduced by the script |
| Strict vs lenient mapping changes only 49 of 2,700 RAGTruth responses (scores move at most 2.7 points) | Mine, AI-assisted |
| Only about 13 of 57 QA and Summary `implicit_true` spans have a swappable fact | Mine, AI-assisted |
| VeriGray's Table 2 calls RAGTruth's annotators "crowd source"; they came from a professional vendor | AI-reported, checked by me |
| Gómez García 2026 reports the `implicit_true` counts and a null detector result, but assumes the labels are correct | Mine, AI-assisted; my own full read is planned |
| E′ clean-pair estimate: about 200 (95% interval 152–221), right at the 200 bar | **In progress:** 9 of 25 judgements are Claude's drafts I haven't reviewed yet |

## Videos

Both in 16:9 (3840×2160) and native 9:16 (2160×3840). AI narration (Kokoro), disclosed on each title card. Source, fact-checks and checksums are in each folder.

- **Progress update:** [2026-12-13-progress-week-of-12-07/](../2026-12-13-progress-week-of-12-07/README.md): [landscape](https://drive.google.com/file/d/1qwRT93vSzsThGhUd_VtaU2rirmS2iJ3K/view), [vertical](https://drive.google.com/file/d/1WdpgKBYk58A7tYghcxJtlAh27sGvkoQr/view), 2 min 38 s. States the WiCE estimate as preliminary.
- **STEM topic, "What are hallucinations, and can one be true?":** [2026-12-13-what-are-hallucinations/](../2026-12-13-what-are-hallucinations/README.md): [landscape](https://drive.google.com/file/d/1RHszVFtzdwon1rL1g6SNOzxIRVgbSxyW/view), [vertical](https://drive.google.com/file/d/1vxnUqVi0cNbeymyjnQXR0jYz5utxAuj6/view), 2 min 14 s.
- **Last week's verticals (missing on 12-06, now done):** [progress](https://drive.google.com/file/d/1z4-W-tpHRMExkjBvjUU-yDGmjUeKCeKC/view), [what is RAG](https://drive.google.com/file/d/1iigW-JB8qLYq-ndR55PgrO0CIfaAen-d/view). See each folder's "Update 2026-12-13".
- **Drive folders:** [2026-12-07](https://drive.google.com/drive/folders/1xC9U18aQ5BHN5kkTEeCksEstVqxsfB0i), [2026-11-30](https://drive.google.com/drive/folders/1hraOqga51qFlZWpR6vhpNmFHAN-BvmAX) (my own Drive, "Anyone with the link: Viewer", until I have the shared folder).
- **Source commits (research repo):** [06d6c6f](https://github.com/NilayRaut/humanitarians-fellowship/commit/06d6c6fb0bfaf0f09a919a5f94677bdc8e615818) (this week's two), [523c3f9](https://github.com/NilayRaut/humanitarians-fellowship/commit/523c3f91dff7efd00f8a8662288987676e8dc483) (last week's verticals).

## Not done this week

- **Audit pilot:** not started.

## Hours

**33.71 h** for 2026-12-07 to 2026-12-13. Every row, with its times and evidence, is in [weekly-hours/2026-12-07-weekly-hours.md](../weekly-hours/2026-12-07-weekly-hours.md).

## Open items and next steps

1. Review the remaining 9 hand-check items; run the timed 10-span audit pilot.
2. Decide the direction from both pilots and take it to Prof. Brown at office hours on Tue 12/15, as my PM suggested on 12/10.
3. Get my PM's review of the four new video files (HR asks for PM pre-approval before videos go into renewal documentation).
4. Still open with my PM: direct-post access (my PM has raised it with Prof. Brown), a shared Drive folder for videos, and that Thursday office hours had no host on 12/10.

## Notes

- **PM feedback (12/10, by email):** my PM called the week-of-11-30 submission excellent and asked me to keep the same cadence: a new dated folder with REPORT.md and FRICTIONAL.md, posted directly once access is granted.
- **AI use:** Claude Code assisted with the literature search, the critique of candidate directions, citation checks, code review, verification runs, and draft hand-check judgements. The decisions at each step were mine. Claude drafted this report from my work log and commits; I reviewed and edited it.
