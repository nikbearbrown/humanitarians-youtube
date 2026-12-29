Project manager: Shilpa V.

# Fellows weekly report — December 7–13, 2026

**Project:** Relief Dispatch (the RL Environment project)  
**Author:** Poojith K.  
**Status:** Updated through December 13, 2026

## Project work

The results of the following work are internal and were shared with my PM in this week's note.

- **Harness v2.1 failure-label fix.** Sol implemented the change I requested to distinguish a simulator rejection from the calls skipped later in the batch. Codex checked the saved records. [Implementation and saved-file tests](FRICTIONAL.md#december-7-2026) · [Review of recorded calls](FRICTIONAL.md#december-8-2026)
- **First learned dispatch policy.** I designed the comparison and asked Codex to train a policy from examples produced by an online solver. The comparison gave the learned policy, the solver, earliest-deadline-first dispatch and random dispatch the same public information and legal actions. [Training and comparison](FRICTIONAL.md#december-10-2026) · [Decision and world checks](FRICTIONAL.md#december-12-2026)
- **Audit of past close decisions.** I asked Codex to audit what status information the agent had seen when it closed a request. We prepared an exploratory comparison of the close tool with and without a required check. [Audit method](FRICTIONAL.md#december-10-2026) · [Protocol review](FRICTIONAL.md#december-11-2026) · [Public example of a close](demo.html)

## Team meeting

I attended the Dec 10 meeting, but no one presented.

- [Public slides](slides.html) — Prepared for the Dec 10 meeting; not presented (no presentations were held).
- [Public demo](demo.html) — Prepared for the Dec 10 meeting; not presented (no presentations were held).

## Usage

Open the slides in a browser and use the arrow keys. In the demo, choose Published scorecards, Coverage and False-alarm closes. Both files work offline. [Preparation and source checks](FRICTIONAL.md#december-9-2026)

## Slide evidence

The [public project fact check from PR #464](../2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md) covers the shift, verified ceilings, notices comparison, two repeats and proposed close check. The [teaching example from PR #523](../2026-12-05-why-one-good-run-isnt-enough/FACTCHECK.md) shows how two agents with the same average can have different weakest runs.

## This week’s videos

- [Drive video folder](https://drive.google.com/drive/folders/1a6qficdkK4hhBwQk3d8hYRQUoLMdi93g) — Open Week 6, then Landscape or Vertical.
- [Video source PR #614](https://github.com/nikbearbrown/humanitarians-youtube/pull/614) — Rent or buy and Relief Dispatch, December 7–13. [Production and review notes](FRICTIONAL.md#december-13-2026)
