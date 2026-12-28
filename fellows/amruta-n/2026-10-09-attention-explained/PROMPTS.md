# PROMPTS — attention-explained

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none needs a generated still, an AI video beat or a
pantry asset. Recorded below is the pattern and prop contract each beat is rendered from,
so a re-render is reproducible.

**BOUT pattern change:** the sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown`.
Swapped to `HaiTitleOutro` (@HumanitariansAI), as sibling STEM reels use. Props unchanged.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "ATTENTION ISN'T MAGIC",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# 'attention is all you need' — but what does attention DO?",
  "runningText": "a simple idea about which words the model looks at",
  "output": [
    "'Attention is all you need' — the famous line",
    "Almost nobody can say what it actually does",
    "It sounds mystical — it isn't",
    "It's about which words the model looks at"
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
  "command": "# for the next word, score how much each earlier word matters now",
  "runningText": "attention = a relevance weight on every earlier word",
  "output": [
    "To predict the next word, look back at all earlier words",
    "Score how much each one matters right now",
    "'The' barely matters; the subject matters a lot",
    "Attention is just that relevance weighting"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · WHO WAS TIRED?",
  "segment": "Illustrate",
  "greeting": "The picture",
  "command": "# 'The dog that chased the cat was tired.' — tired refers to...?",
  "runningText": "attention reaches back and weights 'dog', not the closer 'cat'",
  "output": [
    "'The dog that chased the cat was tired.'",
    "'Was tired' refers to the dog — not the closer cat",
    "Attention reaches across and weights 'dog' highly",
    "It tracks who-did-what across distance"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "the engine: query, key, match, blend",
  "code": "# each word asks a QUERY:   'who is my subject?'\n# each word offers a KEY:    'I might be a subject'\n\nweights = match(queries, keys)   # strong -> high\n                                 # weak   -> almost none\noutput  = blend(words, weights)  # mix the high-weight words\n\n# query -> key -> match -> blend. no magic."
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · WHY IT CHANGED EVERYTHING",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# old models read word-by-word and forgot the start",
  "runningText": "attention connects any two words directly, across any distance",
  "output": [
    "Older models read word by word",
    "By a sentence's end, they forgot the start",
    "Attention connects any two words directly",
    "That's why transformers took over"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Attention Isn't Magic",
  "artifactHeading": "It's a relevance weighting — nothing mystical",
  "artifactLines": [
    "To predict the next word, the model gives every earlier word a weight for how much it matters right now — 'the' barely, the subject a lot.",
    "Each word's query asks, every word's key offers; strong matches get high attention, weak ones almost none — then the matches are blended.",
    "Because it connects any two words directly, across any distance, it keeps track of who did what — 'dog', not the closer 'cat'.",
    "Understand that one move — query, key, match, blend — and the transformer stops being a black box and becomes a machine you can reason about."
  ]
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Trace the weights yourself",
  "greeting": "Your turn.",
  "command": "# see 'attention'? don't let it stay a mystery word",
  "runningText": "pick a sentence: which earlier words get weighted, and why?",
  "output": [
    "1. See 'attention' — don't let it stay mysterious",
    "2. Ask: which earlier words get weighted highly?",
    "3. Trace it on a simple sentence yourself",
    "4. See the weights = understand modern AI's core"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Attention Isn't Magic",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — a relevance weighting, not a mystery. Thank you."
}
```
