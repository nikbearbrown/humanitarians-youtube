# PROMPTS — cold-start

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none needs a generated still, an AI video beat or a
pantry asset. Recorded below is the pattern and prop contract each beat is rendered from.

**BOUT pattern change:** `ClaudeTitleOutro` (hardcodes `@NikBearBrown`) → `HaiTitleOutro` (@HumanitariansAI), by author request. Other changes: see FACTCHECK.md.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "THE COLD START PROBLEM",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# day 1: generic recommendations",
  "runningText": "week 1: eerily good. what changed?",
  "output": [
    "New app, generic recommendations",
    "A week later: much better",
    "You didn't change",
    "The system finally had your history"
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
  "command": "# recommenders learn from past behaviour",
  "runningText": "new users and new items have none",
  "output": [
    "'People who liked X also liked Y'",
    "New user: no history",
    "New item: no viewers",
    "No history = no personal signal"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE NEW SONG",
  "segment": "Illustrate",
  "greeting": "The example",
  "command": "# new song, zero plays",
  "runningText": "never recommended → never played → stuck",
  "output": [
    "A great new song, zero plays",
    "Model never recommends it",
    "So nobody plays it",
    "Popular songs get more popular"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "cold_start.py",
  "code": "import numpy as np\ndef sim(a, b):                         # cosine similarity\n    n = np.linalg.norm(a) * np.linalg.norm(b)\n    return round(float(a @ b / n), 2) if n else 0.0\nplays = np.array([[1, 1, 0, 0],        # users x songs: A, B, C, New\n                  [1, 1, 1, 0],\n                  [0, 1, 1, 0]])\nprint(sim(plays[:, 0], plays[:, 1]))   # A vs B, co-plays  -> 0.82\nprint(sim(plays[:, 0], plays[:, 3]))   # A vs New, 0 plays -> 0.0\ngenre = np.array([[1, 0, 1], [1, 0, 1]])  # indie, rock, acoustic\nprint(sim(genre[0], genre[1]))         # A vs New, content -> 1.0\n# also: onboarding questions, popularity fallback, explore slots",
  "language": "python",
  "largeText": true
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · THE RICH GET RICHER",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# cold start hits the most important moments",
  "runningText": "first session, first week, first impression",
  "output": [
    "A new user's first session decides if they stay",
    "A new item's first week decides if it sells",
    "History-only systems favour the popular",
    "New things never get a fair chance"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "The Cold Start Problem",
  "artifactHeading": "Plan for 'no history' from day one",
  "artifactLines": [
    "Recommenders learn from past behaviour: people who watched this also watched that, so history is the signal.",
    "New users and new items have no behaviour yet, so the model has nothing to compare.",
    "Treat 'no data yet' as a normal case: use content features, onboarding, and popularity fallbacks.",
    "Deliberately give new items a small share of exposure, so the system can learn who they suit."
  ],
  "textScale": 1.3
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Find something new",
  "greeting": "Your turn.",
  "command": "# find a new item with no history",
  "runningText": "how would you decide who sees it first?",
  "output": [
    "1. Find a new item in an app you use",
    "2. Does it appear in your recommendations?",
    "3. It has zero clicks — what else do you know?",
    "4. Who should see it first, and why?"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "The Cold Start Problem",
  "slug": "cold-start"
}
```
