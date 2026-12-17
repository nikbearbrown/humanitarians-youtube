# SCRIPT — Dropout, Training With Missing Pieces

Narration as built. Generated from beat_sheet.json.
Greeting: Hello, Liam. Voice: Kokoro am_onyx.

## B00 · ASK · ClaudeComposerAsk · 24 words

Hello, this is Liam, in for Bear. The ask: how can switching off random neurons make a network better? Show me with real numbers.

*Composer text:* How can switching off random neurons make a network better? Show me with real numbers.

*Result lines:* no dropout: training error 0.0066, test error 0.106 · dropout 0.5: training error 0.017, test error 0.069 · dropout won on 7 of 10 datasets

*On screen:* composer card fades in on cream → greeting 'Hello, Liam' types above the composer → the ask types in → runningText 'training twenty networks…' appears → three result lines cascade in (medians over 10 datasets)

## B01 · BLUF · BrutalistHesitantWriter · 31 words

Switching off random neurons during training helps a network generalize. No neuron can count on its neighbours, so the network learns sturdier features, and fits the pattern instead of the noise.

*On screen:* cream page holds; caret blinks → types 'Switching off neurons / makes a network worse.' → 'makes a network worse' turns terracotta, hesitates, backspaces → types 'helps a network generalize' → final lines settle: 'Switching off neurons / helps a network generalize.'

## B02 · FRAMEWORK · B02_TooBig · 65 words

Start with the problem from the overfitting episode. Twenty noisy points from a smooth curve, and a network far too big for them: two layers of a hundred neurons, over ten thousand weights. Trained to the end, it nearly memorizes the points: training error zero point zero zero six. On a thousand fresh points, the error is zero point five eight. It learned the noise.

*On screen:* left: a network drawn as two columns of 8 neuron circles (standing in for 100 each), with a chip '1 → 100 → 100 → 1 · 10,401 weights' → right: axes; the dashed true curve draws on; 20 ink dots drop off it by their noise → the trained network's curve draws through the dots, swinging between them → counter 'training error 0.0063' → counter 'test error · 1,000 fresh points 0.58', ringed by a terracotta box

## B03 · MECHANISM · B03_CoinFlips · 65 words

Dropout changes one thing in training. At every step, each hidden neuron is switched off with probability one half, its output set to zero for that step. On the next step, fresh coin flips pick a different set. So the network never trains as one fixed machine. Each step is a different thinned network, and no neuron can rely on a particular partner being there.

*On screen:* the network from B02, full size, every neuron solid → step 1: half the hidden neurons go hollow and their connections vanish (mask from the evidence) → step counter ticks 2, 3, 4…; a different hollow set each step → coin-flip chip 'each neuron: on with probability 1 − p = 0.5' → two neurons that were always lit together: one drops out, its partner lights in a terracotta ring 'no fixed partner'

## B04 · MECHANISM · B04_Bookkeeping · 70 words

Here's the bookkeeping. Each neuron's output h is multiplied by a mask, one or zero, and divided by one minus p. Why divide? So the average stays put. With h at zero point eight and p at one half, the neuron sends either one point six or zero. Over two hundred thousand draws, the mean is zero point eight. At test time, every neuron is on: no mask, no division.

*On screen:* MathTex typesets: out = m · h / (1 − p) → box spotlight on m: chip 'mask: 1 (kept) or 0 (dropped)' → box spotlight on (1 − p): chip 'scale up what survives' → worked: h = 0.8, p = 0.5 → kept 1.6, dropped 0; 'average: 0.8, unchanged' → running-mean curve over draws (log scale) settles at 0.8002 → chip 'test time: all neurons on · no mask · no division'; terracotta box on the mean

## B05 · WORKED_EXAMPLE · B05_WithDropout · 69 words

Same twenty points, same network, now trained with dropout at one half. Training error rises to zero point zero one two: it can't memorize as tightly. Test error falls from zero point five eight to zero point zero eight three. Across ten different datasets, the median test error fell from zero point one zero six to zero point zero six nine, and dropout won on seven of the ten.

*On screen:* two panels side by side: 'no dropout' (B02's swinging curve) and 'dropout 0.5' → right panel: the dropout network's curve draws, hugging the dashed truth → counters under each panel: train 0.0063 | 0.0118 → test 0.58 | 0.083 → below the panels, a strip of 10 datasets on a log scale: a pair of dots per dataset (no dropout, dropout), joined by a line → median ticks 0.106 → 0.069; the 7 winning pairs in terracotta

## B06 · MECHANISM · B06_ManyNetworks · 68 words

Why does it work? Two hundred hidden neurons give two to the two hundred possible thinned networks, all sharing one set of weights. Dropout trains a crowd. At test time, the full network stands in for the crowd's average. Check it: average a thousand thinned networks, and the full one lands within zero point zero three three of that average, about a quarter of one thinned network's spread.

*On screen:* chip '2^200 ≈ 10^60 thinned networks · one set of weights' → five thin grey curves draw: five random thinned networks, each a little different → the average of 1000 thinned networks draws in ink → the full network (no mask) draws over it, nearly on top; terracotta outline on the overlap → 'gap from the average' bars: 'full network 0.033' and 'one thinned net 0.14'

## B07 · FALSIFIABILITY · B07_HowMuch · 64 words

Dropout isn't free, and it isn't magic. Training error goes up, by design. The amount matters less than you'd think: from zero point one to zero point seven, test error stayed around zero point zero seven. At zero point nine, the network underfits: test error zero point one four seven, worse than no dropout at all. And on three of ten datasets, dropout lost.

*On screen:* axes: x 'dropout rate p' 0 to 0.9, y 'median error'; dashed noise floor 0.04 → training-error dots land rate by rate, rising → test-error dots land: high at p = 0, flat from 0.1 to 0.7 → the p = 0.9 test dot jumps to 0.147, above the p = 0 dot; terracotta box on it → chip 'dropout lost on 3 of 10 datasets'

## BVDT · VERDICT · ClaudeVerdictArtifact · 81 words

Let's recap with Claude. Dropout switches off a random set of neurons at every training step. Each step trains a different thinned network that shares the same weights. What survives is scaled up, so each neuron's average output stays the same. At test time every neuron is on, with no mask and no scaling at all. It trades higher training error for lower test error, on most datasets. And with too much dropout, the network underfits and test error rises again.

*Card lines:* Dropout switches off a random set of neurons at every training step. / Each step trains a different thinned network that shares the same weights. / What survives is scaled up, so each neuron's average output stays the same. / At test time every neuron is on, with no mask and no scaling at all. / It trades higher training error for lower test error, on most datasets. / With too much dropout, the network underfits and test error rises again.

*On screen:* verdict artifact card in on cream → heading types → lines 1–6 land on their spoken cue

## BHTF · YOUR_TURN · ClaudeComposerAsk · 127 words

Your turn. Paste this into Claude: Using only Python and NumPy, draw twenty points from y equals sine of pi x with noise of standard deviation zero point two. Train a network with two hidden layers of a hundred ReLU neurons, with and without dropout of zero point five, for ten thousand Adam steps. Print the training and test error of both on a thousand fresh points. Repeat for five seeds, and tell me how often dropout helped. Here's what to check. Dropout's training error should be higher. Its test error should be lower on most seeds, but maybe not all. And at test time there should be no mask and no scaling. If Claude's code still drops neurons when it tests, ask it to fix that.

*Composer text:* Using only Python and NumPy, draw 20 points from y = sin(pi x) with noise of standard deviation 0.2. Train a network with two hidden layers of 100 ReLU neurons, with and without dropout of 0.5, for 10000 Adam steps. Print the training and test error of both on 1000 fresh points. Repeat for five seeds, and tell me how often dropout helped.

*Result lines:* check: dropout's training error is higher · check: its test error is lower on most seeds, not all · check: no mask and no scaling at test time

*On screen:* composer card in on cream → greeting 'Your turn.' types → the prompt types into the composer → runningText 'paste this into Claude…' → three check lines cascade in as each is spoken

## BOUT · OUTRO · ClaudeTitleOutro · 9 words

Dropout, Training With Missing Pieces. At Nik Bear Brown.

*On screen:* cream page; polarity seeded from slug → title types → handle @NikBearBrown → slug-seeded mascot animates under the handle

**Total: 673 words · 203.4 s of audio (3:23).**
