# SCRIPT — Cross-Entropy Loss, How a Model Gets Graded

Narration as built. Generated from beat_sheet.json.
Greeting: Hello, Liam. Voice: Kokoro am_onyx.

## B00 · ASK · ClaudeComposerAsk · 24 words

Hello, this is Liam, in for Bear. The ask: when a model trains, what number is it actually shrinking? Show me with real numbers.

*Composer text:* When a model trains, what number is it actually shrinking? Show me with real numbers.

*Result lines:* right answer given 0.9: loss 0.105 · right answer given 0.01: loss 4.605 · the loss is minus the log of the right answer's probability

*On screen:* composer card fades in on cream → greeting 'Hello, Liam' types above the composer → the ask types in → runningText 'scoring three answers…' appears → three result lines cascade in

## B01 · BLUF · BrutalistHesitantWriter · 34 words

A model is graded on its bet on the truth: the probability it gave the right answer. Hedging costs a little. Being confidently wrong costs a lot, and that cost is what training shrinks.

*On screen:* cream page holds; caret blinks → types 'A model is graded / on right or wrong.' → 'on right or wrong' turns terracotta, hesitates, backspaces → types 'on its bet on the truth' → final lines settle: 'A model is graded / on its bet on the truth.'

## B02 · FRAMEWORK · B02_OneQuestion · 57 words

Here's one question. The model reads 'The cat sat on the', and spreads its belief over three next words: mat, seventy percent. Sofa, twenty. Moon, ten. The right answer is mat. Cross-entropy ignores how the wrong words split their share. It looks at one bar only, the probability on the truth, and turns it into a cost.

*On screen:* serif line 'The cat sat on the …' sits across the top → three bars grow from a baseline as each word is spoken: mat 0.7, sofa 0.2, moon 0.1, each with its probability above it → tag 'right answer' drops onto the mat bar → sofa and moon bars dim to 45% with a chip 'split ignored' → terracotta box around the mat bar; an ink arrow leads from it to a chip 'p = 0.7 → cost'

## B03 · FRAMEWORK · B03_TheCost · 59 words

Here's the cost. Loss equals minus the natural log of p, where p is the probability the model gave the right answer. Read it as a claim: certainty on the truth costs nothing, and the cost climbs without limit as that probability falls toward zero. For mat, at zero point seven, the loss is zero point three five seven.

*On screen:* MathTex typesets: L = −ln p → box spotlight on p: chip 'p = probability on the right answer' → box spotlight on −ln: chip 'minus the natural log' → small curve draws under the equation: at p = 1 the loss is 0; as p → 0 it climbs off the top → worked line: L = −ln 0.7 = 0.357; a dot lands on the curve at p = 0.7 → terracotta box on the worked result

## B04 · WORKED_EXAMPLE · B04_ThreeAnswers · 58 words

Put three answers on that curve. Confident and right, p of zero point nine: loss zero point one zero five. Pure guessing among three words, a third each: one point zero nine nine. Confident and wrong, giving the truth just zero point zero one: four point six zero five. That last miss costs about forty-four times the first.

*On screen:* full-width axes: x 'probability on the right answer' 0 to 1, y 'loss' 0 to 5; the −ln p curve draws on → right column: three row titles 'confident and right', 'guessing among three', 'confident and wrong' → dot lands on the curve at p = 0.9 with a drop line; row 1 fills 'p = 0.9  0.105' → second dot at p = 1/3; row 2 'p = 1/3  1.099' → third dot at p = 0.01, high on the curve; row 3 'p = 0.01  4.605' → terracotta box on row 3; line '4.605 ÷ 0.105 ≈ 44'

## B05 · MECHANISM · B05_WhyTheLog · 67 words

Why the log, and not squared error? Squared error on the three probabilities can never go above two. The log has no ceiling, and that matters for learning. Take a confidently wrong model. Through softmax, cross-entropy's slope on the right word's score is zero point nine nine. Squared error's is zero point zero three nine, more than twenty-five times smaller, just when the model most needs fixing.

*On screen:* left panel: −ln p curve (ink) and squared-error curve (grey) on one axis; dashed ceiling 'squared error ≤ 2' → the −ln p curve runs past the top; chip 'no ceiling' → right panel: 'a confidently wrong model' — 'mat 0.01 · sofa 0.98 · moon 0.01' → cross-entropy bar for the slope on the right word's score fills to 0.99; chip 'slope = p − y' → squared-error bar below it fills to 0.039, a stub → terracotta box on the cross-entropy bar; chip '× 25.5'

## B06 · WORKED_EXAMPLE · B06_TrainingRun · 68 words

Now a real training run: a hundred and fifty points, three classes, a model that starts knowing nothing. Its first loss is exactly the natural log of three, one point zero nine nine, the score for guessing. Gradient descent lowers it every step. By step twenty-four, accuracy settles near eighty-five percent. The loss keeps falling, zero point three seven to zero point three four, because it grades confidence.

*On screen:* left: 150 points in three clusters (three ink shapes), drawn from the evidence → right: loss axis 0–1.2 over 300 steps; dashed line 'ln 3 = 1.099 · guessing'; the loss curve starts on it → the loss curve draws step by step, falling → accuracy curve draws below on its own axis, 33% up to a flat line → marker at step 24: accuracy flat from here at 85% → loss keeps falling past the marker: 0.37 → 0.34; terracotta box on the falling stretch

## B07 · FALSIFIABILITY · B07_OneWrongLabel · 67 words

Here's where the log bites back. Take the point the model is surest about, and flip its label to the class it rates least likely. The model gives that label about one chance in seventy-six thousand. That single point now costs eleven point two, as much as a hundred and eighty typical points, and eighteen percent of the whole loss. One wrong label can dominate the score.

*On screen:* the B06 clusters return; the surest point gets a box → its label flips to the least likely class: its marker changes shape → line: 'p ≈ 1 in 76,000' → one tall bar grows in its track: 'one point 11.2'; line 'loss = −ln p = 11.2' → a grid of 181 typical-point squares ('at 0.062 each') fills beside it → share ring: 18% of the total loss, in terracotta

## BVDT · VERDICT · ClaudeVerdictArtifact · 78 words

Let's recap with Claude. Training shrinks one number, the loss, not a count of right answers. Cross-entropy reads only the probability given to the right answer. The loss is minus the log of that probability, and it has no upper limit. Hedging costs a little, and being confidently wrong costs a lot more. A model that knows nothing scores the log of the number of choices. And one wrong label can dominate the score, so clean labels matter.

*Card lines:* Training shrinks one number, the loss, not a count of right answers. / Cross-entropy reads only the probability given to the right answer. / The loss is minus the log of that probability, and it has no upper limit. / Hedging costs a little, and being confidently wrong costs a lot more. / A model that knows nothing scores the log of the number of choices. / One wrong label can dominate the score, so clean labels matter.

*On screen:* verdict artifact card in on cream → heading types → lines 1–6 land on their spoken cue

## BHTF · YOUR_TURN · ClaudeComposerAsk · 112 words

Your turn. Paste this into Claude: Using only Python and NumPy, make three clusters of fifty points in 2D and train softmax regression on them with gradient descent. Print the loss and accuracy every twenty-five steps, starting at step zero. Then flip the label of the point the model is most sure about, and print that point's loss and the new average loss. Here's what to check. The step-zero loss should be the natural log of three, about one point one. The loss should keep falling after accuracy stops moving. And the flipped point should cost far more than any other. If the first number isn't one point one, ask Claude why.

*Composer text:* Using only Python and NumPy, make three clusters of 50 points in 2D and train softmax regression on them with gradient descent. Print the loss and accuracy every 25 steps, starting at step 0. Then flip the label of the point the model is most sure about, and print that point's loss and the new average loss.

*Result lines:* check: the step-0 loss is ln 3 ≈ 1.099 · check: loss keeps falling after accuracy stops moving · check: the flipped point costs far more than any other

*On screen:* composer card in on cream → greeting 'Your turn.' types → the prompt types into the composer → runningText 'paste this into Claude…' → three check lines cascade in as each is spoken

## BOUT · OUTRO · ClaudeTitleOutro · 11 words

Cross-Entropy Loss, How a Model Gets Graded. At Nik Bear Brown.

*On screen:* cream page; polarity seeded from slug → title types → handle @NikBearBrown → slug-seeded mascot animates under the handle

**Total: 635 words · 193.5 s of audio (3:13).**
