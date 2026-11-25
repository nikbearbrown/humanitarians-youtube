# PROMPTS — temperature-trap

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by reel-local Remotion
compositions rendered via `runtime/scripts/remotion_scenes.py`; none require a
generated still, an AI video beat, or a pantry asset. Nothing was sourced from
Higgsfield or Smithsonian. Recorded below is the pattern + prop contract each
beat was rendered from, so a re-render is reproducible.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "THE TEMPERATURE TRAP",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello Amruta",
  "command": "# temperature: 'turn it up for creativity' — but what IS it?",
  "runningText": "more creative often quietly means more wrong",
  "output": [
    "Every LLM has a 'temperature' knob",
    "Folk wisdom: up = creative, down = accurate",
    "Few know what it actually changes",
    "Spoiler: it trades accuracy for variety"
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
  "command": "# temperature reshapes the next-word probabilities",
  "runningText": "low = sharpen the top choice · high = flatten, let long shots win",
  "output": [
    "Each step: a ranked list of next words + probabilities",
    "Low temp sharpens — the likely word dominates",
    "High temp flattens — unlikely words get a real shot",
    "'Creativity' = permission to pick long shots"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE PICTURE · 'CAPITAL OF FRANCE IS ___'",
  "segment": "Illustrate",
  "greeting": "The trap",
  "command": "# Paris: huge probability. wrong cities: tiny.",
  "runningText": "high temp gives the tiny wrong answers a real chance",
  "output": [
    "Right answer sits at high probability",
    "Wrong answers sit at tiny probabilities",
    "High temp lifts the long shots into contention",
    "You asked for variety — variety includes wrong"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "temperature — the actual operation",
  "code": "# the model produces raw scores (logits) per next word\n# temperature T divides them before softmax:\n#\n#     probability  ~  exp( logit / T )\n#\n#   T -> low   : gaps EXPLODE. top answer dominates.\n#                (confident, repetitive, accurate)\n#   T -> high  : gaps SHRINK. everything ~equal.\n#                (diverse, surprising, more errors)\n#\n# high T doesn't add knowledge. it erases the model's\n# confidence about which answer was right.",
  "sparkLine": "Confidence, erased."
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE TRAP IN PRACTICE",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# raise temp for livelier prose → looser facts too",
  "runningText": "the knob doesn't separate 'style' from 'truth'",
  "output": [
    "Raise temp → output gets livelier. good.",
    "Same knob also loosens the facts. bad.",
    "Invented features, wrong numbers — now likelier",
    "Creativity wasn't free — you paid in accuracy"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "The Temperature Trap",
  "artifactHeading": "Temperature buys diversity by spending accuracy",
  "artifactLines": [
    "Temperature reshapes next-word probabilities — it adds no knowledge.",
    "Low: confident and accurate. High: diverse and error-prone.",
    "Surprise and risk are the same mechanism — you can't split them.",
    "Facts → low temp. Brainstorm → high temp, then verify."
  ]
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Your turn",
  "greeting": "Your turn.",
  "command": "# run the same prompt at low / medium / high temp",
  "runningText": "fact-check each — watch errors rise with variety",
  "output": [
    "1. Pick one prompt, run it at 3 temperatures",
    "2. Don't just note variety — fact-check each",
    "3. Count the errors at each setting",
    "4. Watch accuracy fall as variety rises"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — ClaudeTitleOutro (outro)

```json
{
  "title": "The Temperature Trap",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — diversity is bought with accuracy."
}
```
