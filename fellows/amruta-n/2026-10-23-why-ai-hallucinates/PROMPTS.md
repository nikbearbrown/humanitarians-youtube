# PROMPTS — why-ai-hallucinates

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
  "topic": "WHY AI HALLUCINATES",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# ask for a citation -> perfect-looking, specific... and invented",
  "runningText": "the model is confidently wrong — and can't tell",
  "output": [
    "Ask for a citation — you get a perfect-looking one",
    "Author, title, year — and sometimes fully invented",
    "The problem isn't just that it's wrong",
    "It's that the model has no idea it is"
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
  "command": "# the model predicts the next likely word — it doesn't look facts up",
  "runningText": "trained to SOUND right, not to BE right",
  "output": [
    "A model predicts the next likely word",
    "It doesn't retrieve facts — it generates plausible text",
    "A fake citation and a real one look identical to it",
    "It was trained to sound right, not to be right"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE IMPROVISER WHO CAN'T STOP",
  "segment": "Illustrate",
  "greeting": "The picture",
  "command": "# an improviser who must keep talking, never allowed to say 'I don't know'",
  "runningText": "where knowledge runs out, it fills the gap — confidently",
  "output": [
    "Picture an improviser who must always keep talking",
    "Never allowed to say 'I don't know'",
    "Past what they learned, they improvise confidently",
    "The model fills knowledge gaps the same way"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "why it can't tell — no internal fact-checker",
  "code": "# the model outputs words. it does NOT output:\n#   'how sure am I this is TRUE?'\n\nnext_word = most_likely(context)   # fluent\nis_true   = None                   # never computed\n\ntone = fluency(text)               # NOT truth(text)\n\n# fluent-and-true and fluent-and-false feel identical\n# inside the model. no alarm rings at the boundary\n# between remembering and inventing."
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · CERTAIN-SOUNDING, STILL WRONG",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# medical, legal, financial — all answered in the same sure voice",
  "runningText": "you can't hear the difference between 'knows' and 'guesses'",
  "output": [
    "Same confident voice for facts and guesses",
    "Medical, legal, financial — where trust matters most",
    "The fluency never wavers, so you can't tell",
    "A wrong answer that sounds certain is a trap"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Why AI Hallucinates",
  "artifactHeading": "Fluent isn't true — verify what matters",
  "artifactLines": [
    "Models predict the next plausible word; they don't look up or retrieve verified facts — so a fake citation and a real one look the same to them.",
    "The confidence you hear in the wording measures fluency, not truth — a fluent false answer sounds exactly as sure as a fluent true one.",
    "There's no internal alarm that rings at the boundary between recalling something real and inventing something that merely fits.",
    "Treat confident AI output as a draft, not a source — verify anything that matters against a real database, document or human."
  ]
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Confidence isn't proof",
  "greeting": "Your turn.",
  "command": "# AI gave you a fact that matters? its confidence proves nothing",
  "runningText": "check the key claim against a real source",
  "output": [
    "1. AI gives you a fact that matters",
    "2. Don't be reassured by how confident it sounds",
    "3. Check the key claim against a real source",
    "4. The surer it sounds, the more that habit matters"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Why AI Hallucinates",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — fluent isn't true. Thank you."
}
```
