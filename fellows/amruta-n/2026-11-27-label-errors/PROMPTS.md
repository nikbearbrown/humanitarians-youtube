# PROMPTS — label-errors

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none needs a generated still, an AI video beat or a
pantry asset. Recorded below is the pattern and prop contract each beat is rendered from.

**BOUT pattern change:** `ClaudeTitleOutro` (hardcodes `@NikBearBrown`) → `HaiTitleOutro` (@HumanitariansAI), by author request. B03/BVDT changes: see FACTCHECK.md.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "WHEN THE ANSWER KEY IS WRONG",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# models are graded against human labels",
  "runningText": "what if the answer key is wrong?",
  "output": [
    "Humans label the data",
    "Tired, rushed, or unsure humans make mistakes",
    "Some labels are simply wrong",
    "Training and testing both inherit them"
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
  "command": "# wrong training labels → wrong lessons",
  "runningText": "wrong test labels → wrong scores",
  "output": [
    "Train on labels, score on labels",
    "Bad training labels teach bad lessons",
    "Bad test labels mis-grade the model",
    "Can change which model looks best"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE BAD ANSWER KEY",
  "segment": "Illustrate",
  "greeting": "The example",
  "command": "# the answer key has a few mistakes",
  "runningText": "the right answer gets marked wrong",
  "output": [
    "Teacher grades with a flawed key",
    "Correct answers marked wrong",
    "Copied mistakes get full marks",
    "The ranking flips — nobody notices"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "label_errors.py",
  "code": "import numpy as np; rng = np.random.default_rng(0)\ny_true = rng.integers(0, 2, 2000)                      # 2,000 items\nX = rng.normal(2.0 * y_true[:, None], 1.0, (2000, 2))  # two classes\ny = y_true.copy(); flip = rng.random(2000) < .05; y[flip] ^= 1\nm0, m1 = X[y == 0].mean(0), X[y == 1].mean(0)          # train on noisy y\np = 1 / (1 + np.exp(-(X - (m0 + m1) / 2) @ (m1 - m0))) # P(label = 1)\nsus = (np.maximum(p, 1 - p) > .95) & ((p > .5) != y)   # confident, disagrees\n\nflip.sum(), sus.sum()   # -> 97 wrong labels planted (5%), 72 flagged\nflip[sus].mean()        # -> 0.92 of the flags really are label errors\n# the model flags. a HUMAN reviews each suspect and decides.",
  "language": "python",
  "largeText": true
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · TUNING TO THE MISTAKES",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# weeks tuning for +1% accuracy",
  "runningText": "while a few % of test labels are wrong",
  "output": [
    "Teams chase tiny accuracy gains",
    "The test labels themselves may be wrong",
    "You end up fitting the key's mistakes",
    "Cleaning labels: often the cheapest win"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "When the Answer Key Is Wrong",
  "artifactHeading": "A score is only as good as its answer key",
  "artifactLines": [
    "Human labels contain errors: tired, rushed or unsure labellers get some of them wrong.",
    "Wrong test labels give wrong scores, so a small gap between two models can flip which one ranks best.",
    "Examples where a confident model disagrees with the label are a good place to look.",
    "The model only flags the suspects; a human reviews each one against clear labelling rules and decides."
  ],
  "textScale": 1.3
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Relabel fifty examples",
  "greeting": "Your turn.",
  "command": "# relabel 50 examples blind",
  "runningText": "compare with the original labels",
  "output": [
    "1. Take 50 labelled examples",
    "2. Relabel them without looking",
    "3. Count the disagreements",
    "4. Inspect each one — whose mistake?"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "When the Answer Key Is Wrong",
  "slug": "label-errors"
}
```
