Project manager: Shilpa V.

# Fellows weekly report — November 23–29, 2026

**Project:** Relief Dispatch (the RL Environment project)  
**Author:** Poojith K.  
**Status:** Backfill prepared December 4, 2026

## Project work

- Analyzed coverage for automatic updates versus polling. Automatic updates covered an average of 11.67 more requests on the nine primary worlds. The separate nine-world replication gained 0.22 requests on average and was inconclusive. [Comparison fact check, public PR #464](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md#L7-L9)
- Checked the coverage ceiling with a replayable schedule, an equal-capacity cut and an independent linear-programming check on 263 distinct simulated worlds. Verified that cumulative reward, including reset credit, matched scored coverage across 108 replays. [Ceiling and reward verification, public PR #464](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md#L10-L17)
- Examined two runs on the same world under automatic updates. They covered 83 and 137 of 150 requests and recorded 56 and one false-alarm closes, respectively. The comparison illustrates variability under the same setup. Measuring the effect of requiring a fresh status check before closing is proposed follow-up work. [Replay and proposed next experiment, public PR #464](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md#L11-L17)
- Completed the report covering the primary comparison, fresh-world replication and replay checks. The private project submission was later merged through the team repository. [Project report and results, private PR #37](https://github.com/Nenyax-AI/team-work/pull/37)

## Fellows evidence

- Submitted source on November 29 for the Relief Dispatch update and a STEM lesson showing how a feasible flow and a matching cut prove the best possible score. [Public source PR #464](https://github.com/nikbearbrown/humanitarians-youtube/pull/464) · [Video playback folder](https://drive.google.com/drive/folders/1a6qficdkK4hhBwQk3d8hYRQUoLMdi93g) · [Executable solver example](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-28-how-a-solver-proves-the-best-score/example.py#L5-L18)
- The dated process log records how I labeled the two automatic-update repeats to make their comparison clear. [Project update Frictional entry, public PR #464](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-29-relief-dispatch-nov23-29/FRICTIONAL.md#L1-L5)
- I presented live at the November 26 team meeting. [Dated retrospective process note](FRICTIONAL.md).
