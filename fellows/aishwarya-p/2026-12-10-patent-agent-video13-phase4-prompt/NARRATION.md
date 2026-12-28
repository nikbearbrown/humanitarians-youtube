# Progress Video 13: The Prompt Fix That Didn't Ship — Narration Draft

## B00A — Presenter intro
Hi, I'm Aishwarya from the Mycroft team.
This video covers Phase 4 of our patent claim classifier: one prompt change aimed at the bias we found last time, tested on claims the change never saw, and why the production prompt stayed the same.

## B00 — Cold open
Our prompt change raised accuracy from sixty-five to seventy-five percent on claims it had never seen. We still didn't ship it. On the measure we agreed to trust, it got worse.

## B01 — The fix
Last video, the classifier called ten of my narrow claims broad, mostly because of functional wording like "configured to." So I added one rule to the prompt: in this project, a functional limitation narrows a claim, the same as a structural one. That's my labeling convention, not a rule of patent law, and the prompt says so. Before running anything, I split the fifty claims by patent: thirty to tune on, twenty held out until the very end. Splitting by patent keeps near-duplicate claims from landing on both sides. Each set got two of my four broad labels.

## B02 — Tuning
On the thirty tuning claims, breadth accuracy went from 0.67 to 0.90. That looks like a big win, and part of it isn't real. The grinding patent that refused last time answered this time, which added three correct claims that have nothing to do with the rule. The rule itself fixed five functional-wording errors and broke one. And kappa fell to minus 0.05, because the classifier now found neither broad claim. I tried one more sentence, saying short, general claims are still broad. Breadth came back identical on all thirty, so I dropped it.

## B03 — The held-out result
Then I froze the first version and ran it once on the twenty held-out claims. Accuracy went from 0.65 to 0.75. Kappa went from 0.08 to minus 0.14. A model that always says narrow would score 0.90 on this set, and the new prompt still doesn't beat it. Functional-wording errors dropped from six to three. But across both sets, the classifier found zero of my four broad claims.

## B04 — The decision
So the production prompt stays the same. The rule partly works, but on the measure we agreed on, the classifier got worse, and shipping that would be shipping a worse result with a better headline. The experiment is committed as a record of all three runs. The real limit is the test set: four broad labels can't tell a good prompt from a bad one. Next, I label more broad and offensive claims.

## B05 — Handoff
Your turn. Before you tune a prompt, set aside a slice of your test cases and don't look at them until the prompt is frozen. Then report that number, even when it's worse.

## B06 — Outro
The Prompt Fix That Didn't Ship. Built with Claude, for Humanitarians AI.
