# Week 36 work video: what we did, and the angle

**Status: APPROVED by Tanmay, 2026-12-24: "The Day Moves the Line".** Standing instructions: say what the work gives before what is left; say nothing about other fellows' work; humble, first-person learning register; every company and number is invented sample data, not investment advice.

## 1. The work, as it happened
**Recipe:** `n8n-risk-management-agent` (a recipe with no script, no data and no generated stubs when I started).
**Merged:** [nikbearbrown/mycroft#123](https://github.com/nikbearbrown/mycroft/pull/123) as `33b7d1cfe`, 2026-12-24: one commit (`d199b44`) on a new branch of my fork, **136 files, all added, 0 modified, 0 removed, 0 renamed**; the recipe is unedited, so it is still DRAFT with its open TODOs; no gate cleared; no live call; the repository's `verify` check passed. The PR was described for the week of 2026-12-14 to 2026-12-20.
**What it adds (new files only, sample mode):**
- Twelve frozen sample sets with SHA-256 in a manifest: five derived from my own earlier Portfolio Dashboard and Portfolio Price Fetcher samples, seven invented odd hands, each the clean set changed in one way.
- All six steps: provenance, ingest, data-shape check, quality check, a Python port of the workflow's three code nodes (Calculate Advanced Risk, Prepare for LLM, Format Report), and a human report with an agent log. The sheet read and append, the quote call and the model call are recorded as declined handoffs.
- **The port equals the original:** the workflow's own JavaScript run in Node and the port agree on 824 runs (672 identical, 152 both throwing the same message, 0 different).
- A gate check that evaluates the recipe's six gates as conditions that can fail, a demonstration of what the recipe's own gate tests do on scratch trees, a self-test (56 checks, 34 deliberate breaks), a README and a run-log entry.

## 2. What the measurements found (in the merged files or reproducible from them)
1. **The stop-loss line moves with one day's move.** The workflow's "volatility" is one day's change over the price, times the square root of 252, times 100, and the stop-loss is widened by it. With a position held fixed, a bigger day moves the line under the price. On the clean set's AMD row (60 shares, cost 120, price 102) the verdict is SELL while the day's move is under 5.62 and TRIM 25% from 5.63, in either direction (the code reads the size of the move, not its sign).
2. A price of `N/A` becomes NaN, no rule can fire, and the row reads risk score 0, alert INFO, action HOLD.
3. One bad quote (a rate-limit reply, an empty quote, an unknown symbol) stops the whole run, not one ticker.
4. The five rule groups can add to 150 while the model is told the score is out of 100.
5. A portfolio value of 0, a cost basis of 0 and a repeated ticker each flow through to a specific output.
6. The recipe's own gate tests exit 0 on scratch trees that break them (gates 1 to 5) and exit 1 when everything is present (gate 6).
Only finding 1 is the film. The others are in the PR's README and are not repeated here.

## 3. The angle: "The Day Moves the Line"
**Claim:** a threshold computed from the very measurement it judges can move out of the way exactly when it is needed. Where a bigger input gets a milder verdict, the threshold is chasing the input.
**Teachable move:** hold the case fixed, change the one input the threshold is made from, and look for a place where a bigger input gets a milder answer. It runs on any adaptive rule: a stop built from a recent range, a cut built from a spread, a cutoff built from a percentile.
**Hook (an action and its result):** "I made today's move bigger, and the sell signal went away."
**Shape (its own):** one position held on screen, one line, the stop-loss, retreating as the day's move grows; the verdict changes colour at the flip; the same run on the other side; then the reason in four steps; a test of the rule's prediction at two other prices; the limits; the check handed to the viewer. The Short is its own script on the same card.
**Held back on purpose:** the film does not judge the design (a volatility-scaled stop is a familiar idea), compare it with anyone else's work, or give advice. It says what the code does at a stated input.

## 4. How it differs from the earlier work videos (Weeks 18 to 35)
Eight candidate angles were checked against the narration of all earlier work videos. Seven were set aside because an earlier film already made the claim or used the move:
- silence reading as safe: the earlier gate film's "what does it do with an answer it doesn't recognise";
- one bad quote stopping a whole run: stopping is an observation, not a thesis (earlier films on stopping at the first bad input);
- gate tests that cannot fail: an earlier film's claim, and the earlier "I broke it on purpose" move;
- the port matching the original: earlier port-parity films;
- a declared score range against what the code does: an earlier film's genus;
- the first row winning on a repeated name: earlier films on joins and names;
- 95 of 97 recipes sharing one defect: said in the same week's topic film.
**Nearest earlier work, and the boundary (my own films).** The Week 34 film swept one input across the range a program accepts to see which inputs move the answer, and the Week 27 film looked at how labels flip under small nudges. This film shares that family of procedure (change one input, watch the verdict) and differs in its claim: the threshold itself is built from the input being judged, so a worse input can retreat past it and give a milder verdict. The film therefore uses neither film's wording or visuals: one position, one curve, one verdict band, and a three-step check that ends on "a bigger input that gets a milder answer". Searches for the claim and its key terms across all earlier narrations found no earlier film that says it.
