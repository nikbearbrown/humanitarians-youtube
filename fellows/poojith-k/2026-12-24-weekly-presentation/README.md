Project manager: Shilpa V.

# Fellows weekly report — December 21–27, 2026

**Project** · Relief Dispatch (the RL Environment project)

**Author** · Poojith K.

## Project work

A shelter needs supplies. The road is closed now, but it could reopen in time. How should an agent decide whether to keep the request open?

- **Checking before closing.** I analyzed a completed simulation test that required the agent to check the latest status before closing a request. I reviewed what happened after a blocked action and how many deliveries each shift covered. [Test design](slides.html#check) · [Weekly record](FRICTIONAL.md#december-23-2026)
- **Harder decisions.** I screened existing shifts for cases where reopening a road would still leave no usable truck or supplies. [Calendar and resource checks](slides.html#resources) · [Screening record](FRICTIONAL.md#december-23-2026)
- **Replay design.** I compared this question with recent work on when agents should stop. I refined a proposed test that asks the same question using the original history, a current status report or a reminder of dates already supplied. I checked how to record missing answers and keep the comparison fair. [Proposed comparison](slides.html#next) · [Offline checks](FRICTIONAL.md#december-26-2026)

The new results are internal. The proposed model replay has not run.

## Review questions answered this week

**How does time work?** The simulator advances in ticks. An accepted delivery uses a truck slot and finishes in the tick when it is dispatched. There is no separate travel time. A truck cannot depart twice in the same tick. A delay can erase the last chance to deliver on the deadline. The solver proves the best possible score with a plan we can replay and a matching upper limit on how many requests can be served.

**What am I studying?** I study how an AI agent decides when to give up on a task. Relief dispatch is my test case.

**What would change my mind?** If a request cannot be served now but can be served by its deadline, does a fresh status check or a reminder of known dates prevent an early close? I would compare the agent with a simple rule that keeps a request open if the dates show a delivery window remains. In each version, the agent and the rule would see exactly the same text. Only the fresh status version would include a new status report. Neither could look up anything else. This tests which information helps. When an agent would choose to ask is a separate question. I would favor a change only if it reduces early closes while preserving correct closes when no delivery is possible. If the rule does just as well, I would question whether the task requires more than reading dates.

[Public slides](slides.html#question) · [Status check](slides.html#check) · [Proposed replay](slides.html#next) · [Team project evidence, private](https://github.com/Nenyax-AI/team-work/pull/63)

## December 24 team meeting

[Public slides](slides.html#question) · [Preparation record](FRICTIONAL.md#december-24-2026)

I presented these slides at the December 24 team meeting. Open the slides in a browser and use the arrow keys to move through them.

## Public evidence

The [published example](slides.html#example) uses the repeat scorecards from project update PR #464. Project update PR #523 describes the proposed status check. The slides describe this week’s research without disclosing internal results.

**Videos** · Lost in the middle and Relief Dispatch, Dec 21–27. [Source files for both videos](https://github.com/nikbearbrown/humanitarians-youtube/pull/694)
