# PROMPTS — gradient-descent

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none needs a generated still, an AI video beat or a
pantry asset. Recorded below is the pattern and prop contract each beat is rendered from.

**BOUT pattern change:** `ClaudeTitleOutro` (hardcodes `@NikBearBrown`) → `HaiTitleOutro` (@HumanitariansAI), by author request. Other changes: see FACTCHECK.md.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "HOW A MODEL LEARNS: WALKING DOWNHILL BLINDFOLDED",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# what does 'learning' mean for a model?",
  "runningText": "walking downhill, blindfolded, one step at a time",
  "output": [
    "A model is a big set of numbers",
    "'Learning' = adjusting those numbers",
    "No understanding, no lightbulb",
    "Just small steps downhill"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B01 — ClaudeComposerAsk (bluf)

```json
{
  "topic": "THE ONE-BREATH VERSION",
  "segment": "BLUF",
  "greeting": "In short",
  "command": "# loss = how wrong the model is",
  "runningText": "nudge every setting to make the loss smaller",
  "output": [
    "Predict, then measure the error (loss)",
    "Find the downhill direction",
    "Take a small step",
    "Repeat millions of times"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE FOGGY HILL",
  "segment": "Illustrate",
  "greeting": "The example",
  "command": "# can't see the valley. can feel the slope.",
  "runningText": "step downhill, feel again, repeat",
  "output": [
    "Hill = the model's error",
    "Your position = the model's settings",
    "Feel the slope = compute the gradient",
    "Valley = lowest error"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "gradient_descent.py",
  "code": "import numpy as np\nx = np.array([1., 2., 3., 4.]); y = 3 * x          # data: best weight is 3\ndef train(lr, steps=20, w=0.0):\n    for _ in range(steps):\n        pred = w * x                               # the model's guess\n        grad = np.mean(2 * (pred - y) * x)         # slope of the loss\n        w = w - lr * grad                          # step downhill\n    return w\n\ntrain(0.05)     # -> 3.0      lr right: steady progress downhill\ntrain(0.001)    # -> 0.78     lr too small: painfully slow\ntrain(0.15)     # -> -257.21  lr too big: overshoot, bounce, diverge",
  "language": "python",
  "largeText": true
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE LIMITS · ONLY THE LOCAL SLOPE",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# it only feels the ground under its feet",
  "runningText": "low training error ≠ good real-world model",
  "output": [
    "It only sees the local slope",
    "Can stall in dips or flat areas",
    "Bad step size wastes training",
    "Downhill on training data ≠ good on new data"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "How a Model Learns: Walking Downhill Blindfolded",
  "artifactHeading": "Learning = small steps that reduce error",
  "artifactLines": [
    "The loss measures how wrong the model is; learning means making that number go down.",
    "The gradient points uphill for every setting at once, so each step moves them all a little the other way.",
    "The learning rate sets the step size: too big overshoots and bounces, too small crawls.",
    "Low training loss is not the finish line; only testing on new, unseen data shows whether the valley was worth finding."
  ],
  "textScale": 1.3
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Do five steps by hand",
  "greeting": "Your turn.",
  "command": "# minimise y = x², start at x = 10, slope = 2x",
  "runningText": "try lr = 0.1, then lr = 1.1",
  "output": [
    "1. Start at x = 10",
    "2. Step: x = x - lr * 2x",
    "3. Five steps with lr = 0.1",
    "4. Again with lr = 1.1 — what happens?"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "How a Model Learns: Walking Downhill Blindfolded",
  "slug": "gradient-descent"
}
```
