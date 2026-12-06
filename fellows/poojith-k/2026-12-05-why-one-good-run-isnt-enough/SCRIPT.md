# Why one good run isn't enough: measuring an agent's reliability

## B00HOOK — One good run

Hi, I am Poojith and this video is about why one good run is not enough to judge an agent. This video uses AI-generated narration. A demo shows what an agent did once. What would happen if you gave it the same job again?

## B01TRIES — Five tries at one task

Imagine an agent copying appointments into a calendar. In five separate tries at the same task, it gets everything right four times and misses the whole batch once. Score each run by the percentage of appointments copied correctly. A complete run gets a hundred points, and the missed batch gets zero. These are invented scores.

## B02SCORES — Same average, different runs

The average is eighty out of a hundred. The worst score is zero. Now imagine a second agent that scores eighty in every run. Same average, much better observed minimum. But if a pass requires copying every appointment, only the first agent passes in these runs. Average, worst run, and pass rate tell you different things.

## B03PASSK — Repeat success

The researchers behind Tau Bench call their repeat reliability measure pass-hat-k. For the same task, ask how likely all k independent tries are to pass. Then average that chance across tasks. If you only need one success out of several attempts, that is a different question, called pass at k.

## B04PAIRS — Count the successful pairs

Back to our invented example. Say k is two. Among the first agent's five runs, there are ten ways to choose two distinct runs. Six pairs have two successful runs, so our estimate of pass-hat-two for this task is sixty percent. That's not simply eighty percent times itself. We count the pairs among the runs we actually saw. The observed single-run pass rate was eighty percent. Requiring both tries to pass gives us the lower estimate.

## B05TAKEAWAY — Report what repeats

Decide what counts as a pass and repeat the task. Report the average and the worst run you saw. If the job needs consistent success, also report how often every try in a group passes. One good run shows what is possible. Repeated runs give you evidence about what you can count on. Thanks for watching.

## B99CREDIT — Silent credit

```text
Poojith K.
Humanitarians AI
@HumanitariansAI
```
