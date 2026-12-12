Project manager: Shilpa V.

# Fellows weekly report — November 30–December 6, 2026

**Project:** Relief Dispatch (the RL Environment project)  
**Author:** Poojith K.  
**Status:** Complete as of December 6, 2026

## Project work

- Reviewed the earlier project submission and prepared a separate December 1 correction for internal review. The original handoff referenced replay evidence that was unavailable from a fresh checkout. [Earlier submission, private team PR #37](https://github.com/Nenyax-AI/team-work/pull/37) · [December process note](FRICTIONAL.md#december-4-2026--weekly-follow-up)
- Prepared presentation slides and a demo using the two documented finish scorecards and a small solver example. The repeat comparison illustrates variability on the same dispatch world. The solver example shows how a feasible schedule and a matching upper bound establish the best possible score. [Repeat comparison, public PR #464](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md#L10-L12) · [Executable solver example](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-28-how-a-solver-proves-the-best-score/example.py#L5-L18)
- I prepared the reviewer package for independent rescoring and harness v2, which lets any model plug in under the same rules, and started the internal exploratory retest. I checked the retest receipts and the report evidence on December 5. [December 5 process note](FRICTIONAL.md#december-5-2026--evidence-review).
- I ran an exploratory comparison of five other local models, investigated why most of them failed, and shared the results internally on the team task board.
- The November 23–29 video-source submission merged on December 4. [Public source PR #464](https://github.com/nikbearbrown/humanitarians-youtube/pull/464) · [Video playback folder](https://drive.google.com/drive/folders/1a6qficdkK4hhBwQk3d8hYRQUoLMdi93g)
- [Dated WORK_PROGRESS entries for the reviewer rescoring package, harness v2 checks and internal exploratory retest start (private team PR)](https://github.com/Nenyax-AI/team-work/pull/43/files)
- I submitted the source for this reporting week's STEM and project-update videos. [Public video source PR](https://github.com/nikbearbrown/humanitarians-youtube/pull/523/files) · [Video playback folder](https://drive.google.com/drive/folders/1a6qficdkK4hhBwQk3d8hYRQUoLMdi93g)

## Team presentation and next step

I missed the December 3 live presentation and shared a recorded walkthrough with the team on December 4. The presentation covered the environment, the verifier, automatic notices vs. polling, the same-world repeat, the audit and the next test. The public slides show the scoring and closing checks. [December 3 slides](slides.html) · [Recorded-walkthrough status](FRICTIONAL.md#december-4-2026--retrospective-review-of-november-30december-6-to-date)

The deck proposes a controlled study of whether the environment should require a fresh status check before a request can be closed. The proposal compares each arm’s worst of three runs per world. [Proposed comparison, public PR #464](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md#L14-L17)

## Slide evidence

- Slides 1 and 3–6 draw on the [public project fact check](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md#L6-L17). The same-world replay and the fresh-status prompt check are exploratory.
- Slide 2 uses a [worked solver example](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-28-how-a-solver-proves-the-best-score/example.py#L5-L18) and the [ceiling verification](https://github.com/nikbearbrown/humanitarians-youtube/blob/cb846dfc52db7bf4c9f542f9068cb58a75d34005/fellows/poojith-k/2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md#L10).
