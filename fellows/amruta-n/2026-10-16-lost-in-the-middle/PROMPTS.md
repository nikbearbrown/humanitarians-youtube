# PROMPTS — lost-in-the-middle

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
  "topic": "LOST IN THE MIDDLE",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# paste a huge doc, ask a question — wrong, though the answer was there",
  "runningText": "top or bottom: found. buried in the middle: missed.",
  "output": [
    "Paste a huge document, ask a question",
    "Wrong answer — though it was right there in the text",
    "Fact near the top or bottom? Found.",
    "Buried in the middle? Often missed."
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
  "command": "# attention isn't even — strong at the ends, weak in the middle",
  "runningText": "like remembering the first and last items on a list",
  "output": [
    "Attention isn't spread evenly over a long input",
    "Strongest at the start and the end",
    "Weakest in the middle",
    "A middle fact can become effectively invisible"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE 20-ITEM LIST",
  "segment": "Illustrate",
  "greeting": "The picture",
  "command": "# a 20-item list read once: they recall #1 and #20, lose the middle",
  "runningText": "put 'turn off the stove' at #10 — it gets lost",
  "output": [
    "A 20-item list, read once aloud",
    "They nail item 1 and item 20",
    "Items 9, 10, 11 — fuzzy or gone",
    "The key fact at position 10 gets lost"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "why a bigger window doesn't fix it",
  "code": "# bigger context window = fits MORE text.\n# it does NOT make attention even.\n\nwindow    = 100_pages              # capacity: more\nattention = strong_ends(window)    # still uneven\nmiddle    = window - edges         # grows with length\n\n# capacity != attention.\n# 100 pages held, middle still under-weighted."
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · THE MIDDLE GETS IGNORED",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# long contract -> the middle clause overlooked",
  "runningText": "'read everything' and 'used everything' aren't the same",
  "output": [
    "Long contract: the middle clause gets overlooked",
    "Ten retrieved docs: the answer in slot five ignored",
    "It looks like it read everything — technically true",
    "But 'read' and 'used' aren't the same thing"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Lost in the Middle",
  "artifactHeading": "Position matters — don't bury what counts",
  "artifactLines": [
    "A model's attention over a long input is strongest at the start and the end, and weakest in the middle — like the first and last items on a list.",
    "A bigger context window adds capacity, not even attention — stretch the input longer and the weak middle just gets bigger.",
    "Key facts buried in the middle get under-weighted: the clause mid-contract, the answer sitting in retrieved document five.",
    "Put what matters near the start or the end, keep prompts tight, and don't assume the model weighs every page equally."
  ]
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Move the key fact to an edge",
  "greeting": "Your turn.",
  "command": "# long prompt, weak answer? don't just make it bigger",
  "runningText": "where did you put the thing that matters?",
  "output": [
    "1. Long prompt, disappointing answer",
    "2. Don't just make the prompt bigger",
    "3. Ask: where did I put the key fact?",
    "4. Move it to the top or bottom — try again"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Lost in the Middle",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — position what matters at the edges. Thank you."
}
```
