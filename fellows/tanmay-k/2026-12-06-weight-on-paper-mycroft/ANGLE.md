# ANGLE: "Weight on Paper" (Week 34 work video, long and Short)

**Chosen:** 2026-12-06 (Tanmay picked candidate A). Every company and number is invented sample data; nothing here is investment advice.

## The work
Recipe: `what-if-simulation-agent`. Two merged changes to nikbearbrown/mycroft, both new files only, both sample mode (no live call):
- [#101](https://github.com/nikbearbrown/mycroft/pull/101), merge `dd6f9f9`: steps 2 (ingest), 4 (quality check) and 6 (human report), a run audit (170 comparisons: 113 agree, 0 differ, 57 not available because those outputs were never produced), three invented fixture sets, three self-tests.
- [#102](https://github.com/nikbearbrown/mycroft/pull/102), merge `6de4fc7`: an input sensitivity map, `data/verified/what-if-simulation-agent/sensitivity/input-sensitivity.{md,json}`, with its own self-test.

## The claim
A rule's declared weight does not tell you how often an input moves the answer. Before you trust a score, change one input at a time across the whole range the system accepts, and count the distinct answers.

## What the film shows (measured, in the committed map)
- Ten inputs, ten strips on screen from the first frame to the last, lit one at a time.
- Growth is a ramp that stops: 153 scores and three recommendations, then the same answer (4.11, BUY, 91) from growth 1.0 to 20.
- Price-to-earnings is one step: 40 gives HOLD 2.82, 40.01 gives SELL 2.40.
- Debt-to-equity is worth a fifth of one simulator's fit score and changed the recommendation in 19 of 300 requests; growth changed it in all 300. Two different measures; the film says so and gives the mechanism (the band only changes at fixed cuts) after a held question.
- Company, ticker, price, market value and horizon never changed the verdict (0 of 300).
- Our own step 4 counts all ten fields alike, so it flags a request that leaves out those five and does not flag one that leaves out the four numbers that can matter. Told as the measuring working; the fix is left as a follow-up.

## What the viewer can do afterwards
For any score or rule engine they depend on: sweep each input over its accepted range, count the distinct answers, sort the inputs into dials, steps and never, and compare with what the documentation says each is worth. "Dial, step, never" is the film's own grouping and the rule is said on screen.

## Where it sits among earlier films
Checked against the channel's earlier work videos (Weeks 18 to 33) on five axes: claim, move, shape, evidence, viewer task. Nearest: Week 27 (same recipe, "who had a vote"), which reads weights off the code at one request; this film measures behaviour over ranges. The film avoids that film's vocabulary and shape, uses no predict-then-compare (Week 33), and no empty-request opening. A text lint on the final narration shares only the channel's intro and outro lines and the recipe's name with earlier films.

## Boundaries that stay
Sample mode; invented requests; recipe unedited (it still marks steps 2, 4 and 6 open); no gate cleared. Not judged: whether the simulators' rules suit investing, whether a flat region is wrong, what the AI briefing does with the ignored fields, anything about two inputs changed together.

## Title
"Weight on Paper" (fixed 2026-12-06).
