# Relief Dispatch: Nov 23–29

Episode 2 · Narration script · Written Nov 27, 2026

## B00INTRO · Relief Dispatch: Nov 23–29

Hi, I am Poojith and this video is about the latest results from Relief Dispatch. This video uses AI-generated narration.

## B01SHIFT · A relief shift

The environment gives an AI agent a relief shift with a hundred and fifty supply requests. The agent sends trucks with stock to meet deadlines. Roads close, trucks break down and requests expire. Coverage also counts partner fills. An exact solver gives the best possible coverage, so the model has a clear benchmark.

## B02RESULTS · Primary and held-out

We tested whether sending event updates automatically helped more than making the agent check. In the preregistered comparison, push covered eleven point six seven more requests on average. Across separate fresh worlds, the replication found zero point two two more requests and was inconclusive.

## B03CERT · Verified ceilings

The verifier is now checked across two hundred and sixty-three retained worlds. The delivery schedule replays correctly, a matching cut gives an equal upper bound, and an independent optimization check agrees. Those are verified ceiling certificates.

## B04REPLAY · Same push setup, different repeats

This is the same pushed-update setup on the same world. One repeat covered eighty-three requests; another covered a hundred and thirty-seven. The weaker run made fifty-six false-alarm closes. A false alarm closes a request that could still be delivered, reducing the remaining feasible coverage. Several bad runs lost feasible requests through early closes; silent misses and deadline losses also mattered.

## B05EXPLORE · Exploratory follow-ups

New horizon and consistency analyses are exploratory. Late-deadline gaps to scripted baselines were larger on average, and primary repeats followed different action sequences. The analysis cannot isolate memory, because model and baseline bookkeeping differ. A separate prompt asked for a fresh status check before closing. The agent followed that procedure on just five of twenty-nine close attempts.

## B06RL · Verified RL interface

The reinforcement-learning interface rewards gains in coverage, with no immediate reward for closing a request. Its rewards matched the scored coverage exactly across all one hundred and eight replayed episodes.

## B07NEXT · The next study

The next study compares pushed updates with and without an enforced close check. It will judge each world by its worst gap across three runs. Further fresh-world replication will test how well the result travels.

## B08TAKEAWAY · The takeaway

Information helped in the primary test. Reliable decisions still need repeated evidence. Thanks for watching.

## B99CREDIT · Credits

Silent three-second credit: Poojith K. · Humanitarians AI · @HumanitariansAI

