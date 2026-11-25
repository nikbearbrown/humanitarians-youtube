# PROMPTS — bias-in-the-data

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by reel-local Remotion
compositions rendered via `runtime/scripts/remotion_scenes.py`; none require a
generated still, an AI video beat, or a pantry asset. Nothing was sourced from
Higgsfield or Smithsonian. Recorded below is the pattern + prop contract each
beat was rendered from, so a re-render is reproducible.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "THE BIAS IN THE DATA IS THE BIAS IN THE MODEL",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello Amruta",
  "command": "# we imagine AI is neutral. it learns from human data.",
  "runningText": "a model doesn't remove bias — it learns and amplifies it",
  "output": [
    "We imagine AI as neutral, objective math",
    "But it learns entirely from human-made data",
    "Human data carries human bias",
    "The model learns it, repeats it, amplifies it"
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
  "command": "# the model copies the patterns in its examples",
  "runningText": "if the examples are biased, the bias IS the pattern",
  "output": [
    "A model has no values — it copies patterns",
    "It learns from past examples (who got hired, a loan...)",
    "Biased history → bias becomes the 'correct' pattern",
    "It's not broken — it's doing exactly what it learned"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE RÉSUMÉ SCREENER",
  "segment": "Illustrate",
  "greeting": "The trap",
  "command": "# train on 10 years of past hiring decisions",
  "runningText": "the model learns who was hired — and copies the pattern",
  "output": [
    "Company trains AI on its past hiring",
    "Past hiring favored one kind of candidate",
    "The model learns that as the 'right' answer",
    "Result: past bias, now automated at scale"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "why bias AMPLIFIES, not just repeats",
  "code": "# 1. the model is rewarded for confident, consistent output\n#    -> it applies the bias uniformly, every time,\n#       with none of a human's occasional hesitation\n#\n# 2. its outputs become tomorrow's training data\n#    biased decisions -> logged -> next model trains on them\n#    -> the bias compounds with each generation\n#\n# a feedback loop: the mirror teaches the next mirror."
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · BIAS HIDING AS OBJECTIVITY",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# 'the algorithm decided' feels neutral — and final",
  "runningText": "real harm: loans, hiring, face ID — hidden behind math",
  "output": [
    "Real cases: biased loans, hiring, face recognition",
    "The cause: data reflecting an unequal world",
    "The danger: bias hides behind 'objective' math",
    "A human can be questioned; 'the model said so' feels final"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "The Bias in the Data Is the Bias in the Model",
  "artifactHeading": "A model is a mirror — fix the data, not just the math",
  "artifactLines": [
    "A model has no values; it reproduces the patterns in its data.",
    "Biased data makes bias the 'correct' pattern to learn.",
    "Models amplify bias — uniformly, and through feedback loops.",
    "Fairness is a data problem addressed from the start, not a switch at the end."
  ]
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Ask what data taught it",
  "greeting": "Your turn.",
  "command": "# next AI decision you see: what data taught it?",
  "runningText": "who made the data — and who's missing from it?",
  "output": [
    "1. See an AI decision — a score, a ranking, a rec",
    "2. Ask: what data taught it that?",
    "3. Who produced it? Who's missing from it?",
    "4. Once you see the mirror, you can't unsee it"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — ClaudeTitleOutro (outro)

```json
{
  "title": "The Bias in the Data Is the Bias in the Model",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — a model mirrors its data."
}
```
