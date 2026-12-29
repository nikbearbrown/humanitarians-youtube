Project manager: Shilpa V.

# Fellows weekly report — December 14–20, 2026

**Project** · Relief Dispatch (the RL Environment project)

**Author** · Poojith K.

## Project work

A road can reopen before a shelter’s deadline. What should an agent check before it gives up on the delivery?

- **Evaluation setup.** I added checks to keep reserved simulation schedules out of new experiments and reviewed the setup for training a policy from rewards. [Schedule checks](FRICTIONAL.md#december-14-2026) · [Training preparation](FRICTIONAL.md#december-15-2026)
- **Fresh shifts.** I evaluated an agent on new schedules and compared its decisions with simple dispatch rules. I checked the scores by replaying the saved actions and verifying each shift’s best possible score. [Evaluation record](FRICTIONAL.md#december-16-2026) · [Public example of verification](slides.html#2)
- **Closing requests.** I reviewed what information was available when the agent closed requests. I designed a replay study comparing the original input, an updated status report and a reminder of dates already supplied. [Decision review and scripted checks](FRICTIONAL.md#december-18-2026) · [Input review](FRICTIONAL.md#december-19-2026)

The new evaluation, close analysis and replay study are internal. The examples below use previously published material.

## December 17 team meeting

[Public slides](slides.html) · [Team project evidence · PR #59](https://github.com/Nenyax-AI/team-work/pull/59) · [Public demo](demo.html)

I presented the project update and demonstrated how an earlier action can make a status check outdated. The public demo illustrates the same sequence with hypothetical requests. [Meeting log](FRICTIONAL.md#december-17-2026)

Open either HTML file in a browser and use the arrow keys or buttons. Both work offline.

## Public evidence

- [PR #464 · Simulator, verification, automatic notices, repeated runs and the status-check example](../2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md)
- [PR #523 · Replay and the proposed check before closing](../2026-12-06-relief-dispatch-nov30-dec6/FACTCHECK.md)
- [PR #523 · Why repeated runs matter](../2026-12-05-why-one-good-run-isnt-enough/FACTCHECK.md)
