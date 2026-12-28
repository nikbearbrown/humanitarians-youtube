# Relief Dispatch: Dec 21–27

Dec 21–27 · Poojith K. · Landscape and vertical

## B00INTRO — Weekly update

Hi, I am Poojith and this video is about what I worked on this week in Relief Dispatch. This video uses AI-generated narration. Imagine a shelter needs a delivery. The road is closed right now, but it could reopen before the deadline. Should the agent give up?

## B01CHECK — A required status check

When the agent closes a request, it can’t dispatch to it later. That matters because a delivery that looks impossible now might still be possible later. This week I analyzed a test I ran in the simulator. I compared the usual close tool with one that requires the agent to check the latest status before closing. I counted how often closing a request reduced the number of deliveries still possible, and how many requests were filled on time.

## B02SCREEN — When the calendar can mislead

I also searched existing simulated shifts for harder decisions. Say the road will reopen. Is there a truck free then? Will the depot still have supplies? I looked for cases where checking the road dates alone could lead the agent to the wrong answer.

## B03RESEARCH — When should an agent stop?

I compared my question with recent research on when AI agents should stop trying. I’m interested in the other side too. Can an agent recognize that waiting still leaves a way to finish the job?

## B04REPLAY — The planned replay

The results of the status-check test and the screening are internal for now. I've also prepared a separate replay study, but I haven't run it with the model yet. It would show the agent the same decision with the original history, a fresh status check, or a reminder of dates it already had. I want to see whether either change prevents early closes without keeping impossible requests open. Thanks for watching.

## B99CREDIT — Credits

*Silent credit · 3 seconds.*

Poojith K.
Humanitarians AI
Dec 21–27
