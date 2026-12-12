# Relief Dispatch: Nov 30–Dec 6

## B00HOOK — This week in Relief Dispatch

Hi, I am Poojith and this video is about what I built for Relief Dispatch this week. This video uses AI-generated narration. This week's work makes the evaluation easier to review and sets up the next test.

## B01REVIEW — Recheck the saved scores

I built a reviewer package that lets anyone with the package recheck every saved score. It replays each run's recorded actions through the simulator and reproduces its score, so a reviewer can check a result without rerunning any model.

## B02HARNESS — Keep the test rules fixed

I also built a new version of the test harness. The harness is the setup that runs the evaluation. The new version gives models a common way to plug in and be evaluated under the same rules. When the model changes, we want the rules to stay fixed. That makes it easier to interpret the comparison.

## B03WALKTHROUGH — Share the walkthrough

I also shared a recorded walkthrough of my presentation and demo with the team, covering the verifier, the results so far and the next test.

## B04PILOT — Next: require a status check

Last week, two runs of the same setup covered eighty-three and one hundred and thirty-seven requests, and the weaker run closed fifty-six requests that could still have been delivered. Next is a small pilot. In the pilot, the agent will have to check a request's status before closing it. The question is whether making that check mandatory helps the agent avoid closing a request too early. The pilot is the first step in testing that idea.

## B05TAKEAWAY — Make the evaluation checkable

My takeaway this week is simple. Make the evaluation easy for someone else to check. A reviewer can verify the saved scores, and the shared rules give the next pilot a clear setup. Then we can see what the required check changes. Thanks for watching.

## B99CREDIT — Silent credit

```text
Poojith K.
Humanitarians AI
@HumanitariansAI
```
