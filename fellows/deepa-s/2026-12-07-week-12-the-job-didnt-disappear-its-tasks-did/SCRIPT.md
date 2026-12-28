# The Job Didn't Disappear. Its Tasks Did.

## A job is not one task

A headline says artificial intelligence will eliminate an entire occupation. But what does that occupation actually contain? Writing a first draft is not the same as checking evidence, negotiating a requirement, or accepting responsibility for a decision. This is Liam, narrating for Deepa at Humanitarians AI. Today we will take a job apart, without pretending that a task score predicts a lost job.

## Open the task inventory

Meet a fictional research coordinator. Our synthetic dataset contains four tasks: drafting summaries, checking sources, interviewing people, and coordinating decisions. We assign illustrative exposure scores of eighty, sixty, twenty, and ten percent. These numbers are teaching assumptions, not measured capabilities or survey findings. Exposure here means the assumed potential for AI assistance with a task. It is not the probability of unemployment.

## One task, one vote?

First, give each task the same weight. Add eighty, sixty, twenty, and ten. Divide the total of one hundred seventy by four. The equal-weight exposure index is forty-two point five percent. That calculation is reproducible, but its interpretation depends on the denominator. We have averaged four task scores. We have not counted workers, hours saved, or positions removed from a payroll.

## Weights change the answer

Now give those same tasks weights of one, two, three, and four. These are synthetic priority weights, not observed hours. The numerator becomes eighty plus one hundred twenty plus sixty plus forty, or three hundred. Divide by ten units of weight. The result is thirty percent. Nothing about the task scores changed. The summary fell because low-exposure coordination now receives more weight.

## Make classifications visible

A task inventory is also a set of judgments. Where does source checking end and decision making begin? Splitting one activity into several rows can change an equal-weight average. A weighted model needs a documented reason for its weights. We preserve task identifiers, definitions, scores, and weights together. Our Python checks reject missing scores and negative weights instead of silently inventing evidence.

## Three different questions

Observed use asks whether people actually used a particular tool for a task in a particular dataset. Estimated exposure asks what a model or assessment suggests could be affected. Employment displacement asks whether jobs were lost because of that change. These questions need different evidence. A usage record does not automatically measure productivity, and a capability estimate does not establish adoption or a causal employment effect.

## Evidence before headlines

The International Labour Organization studies occupational exposure using task-level evidence, while distinguishing exposure from employment outcomes. Our small example reproduces no published occupation estimate. To evaluate a real headline, inspect the source population, task coverage, scoring rules, weighting assumptions, and uncertainty. Then ask what connects the measure to the claimed outcome. Demand, organizational choices, and the remaining work all matter.

## Tasks change. Claims must follow.

The practical lesson is to keep the detailed task table beside the headline number. Show both equal and alternative weights. Label assumptions, preserve limitations, and avoid turning an exposure percentage into a job-loss forecast. Our fictional occupation scored forty-two point five percent or thirty percent under two definitions. The job did not disappear in this dataset. We only changed how its tasks were summarized.
