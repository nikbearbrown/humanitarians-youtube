# PROMPTS — model-drift

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none requires a generated still, an AI video
beat, or a pantry asset. Nothing was sourced from Higgsfield or Smithsonian — the
free path carries the whole reel. Recorded below is the pattern + prop contract
each beat is rendered from, so a re-render is reproducible.

All four patterns confirmed RENDERABLE via `./art scenes --check` before any render:
`ClaudeComposerAsk`, `ClaudeCodeBeat`, `ClaudeVerdictArtifact`, `HaiTitleOutro`.

**BOUT pattern change:** the sheet as supplied named `ClaudeTitleOutro`, which
hardcodes `@NikBearBrown` and silently drops `handle`/`subline` (OUTRO-LOCK.md).
Swapped to `HaiTitleOutro` — the library's @HumanitariansAI outro, as siblings
`data-leakage` and `accuracy-paradox` use — so the card matches `metadata.channel`.
Props unchanged.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "MODEL DRIFT · IT ROTS WHILE YOU DO NOTHING",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# deployed, working — 6 months later, quietly worse. no code changed.",
  "runningText": "nothing broke — the world changed underneath it",
  "output": [
    "Train a model, deploy it, move on",
    "Months later: predictions quietly worse",
    "No code changed, nothing broke",
    "The world shifted underneath it — that's drift"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 16.28s):_ Hello, this is Amruta. You train a model. It works great. You deploy it and move on. Six months later, its predictions are quietly getting worse — and you haven't touched a single line of code. Nothing broke. No bug was introduced. So what happened? The world changed underneath it. Today: drift — why your model rots while you do nothing.

## B01 — ClaudeComposerAsk (bluf)

```json
{
  "topic": "THE ONE-BREATH VERSION",
  "segment": "BLUF",
  "greeting": "In short",
  "command": "# the model is frozen at training time; the world keeps moving",
  "runningText": "the growing gap between 'learned' and 'now' is drift",
  "output": [
    "A model learns the world as it was at training time",
    "But the real world keeps changing",
    "The model is frozen; reality isn't",
    "That growing gap is drift — and it's silent"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 19.78s):_ Here's the idea in one breath. A model learns the world as it was at training time. But the world keeps moving — customers change, prices change, behavior changes, language changes. The model is frozen; reality isn't. The growing gap between the world the model learned and the world it now faces is drift. And it happens silently, because the code is doing exactly what it always did.

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE TWO FLAVORS · DATA & CONCEPT DRIFT",
  "segment": "Illustrate",
  "greeting": "The shapes",
  "command": "# data drift: the INPUTS change (new customer behavior)",
  "runningText": "# concept drift: the RELATIONSHIP changes (what 'fraud' means)",
  "output": [
    "Data drift: the inputs change over time",
    "  (2019 shopping behavior vs. today's)",
    "Concept drift: the input→output rule changes",
    "  ('normal spending' in a boom vs. a recession)"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 20.50s):_ Two flavors. Data drift: the inputs change. A model trained on pre-2020 shopping behavior meets a world that now shops completely differently — same question, new kind of data. Concept drift: the relationship itself changes. 'Normal' spending in a recession isn't 'normal' spending in a boom, so what counts as fraud shifts. The model's rule was right — for a world that no longer exists.

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "why drift slips past monitoring",
  "code": "# typical monitoring watches:\n#   uptime, latency, error rate  ->  all GREEN\n#\n# but none of that measures:\n#   are the predictions still CORRECT?\n#\n# the model answers confidently; the answers drift.\n# to catch it, monitor:\n#   - input distributions (did the data shift?)\n#   - prediction distributions / accuracy over time\n#   - performance vs. fresh ground truth"
}
```
_narration (am_onyx, 19.22s):_ Here's why it's so easy to miss. Your monitoring probably watches whether the service is up — latency, errors, uptime. All green. But none of that measures whether the predictions are still correct. The model keeps answering confidently; the answers just quietly drift from reality. Uptime dashboards can't see it. You need to monitor the data and the predictions, not just the server.

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · EROSION, NOT A CRASH",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# no crash, no alert — just a slow decline you get used to",
  "runningText": "by the time it's noticed, it's been rotting for months",
  "output": [
    "No crash, no alert — a gradual slide",
    "Fraud caught drops a little each month",
    "Recommendations feel slowly staler",
    "Noticed late — it's erosion, not a failure event"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 19.18s):_ And the cost compounds because it's gradual. There's no crash, no alert, no single bad day — just a slow decline everyone gets used to. A fraud model catches a little less each month. A recommender feels a little staler. By the time someone notices the business impact, the model has been quietly underperforming for a long time. Drift isn't a failure event. It's erosion.

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Drift: Why Your Model Gets Worse While You Do Nothing",
  "artifactHeading": "Shipping is the start of a model's life, not the end",
  "artifactLines": [
    "A model is frozen at training time; the world keeps moving.",
    "Data drift: inputs change. Concept drift: the rule changes.",
    "Uptime monitoring can't see it — watch data and predictions.",
    "Plan to retrain on fresh data — a model needs maintenance."
  ]
}
```
_narration (am_onyx, 17.07s):_ So the honest takeaway: shipping a model is the start of its life, not the end. The world it learned will drift away from the world it lives in, guaranteed. Monitor the data and the predictions — not just uptime — and plan to retrain on fresh data. A model isn't a build-once artifact. It's a living thing that needs maintenance.

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Check if it's still right",
  "greeting": "Your turn.",
  "command": "# old production model? don't check uptime — check correctness",
  "runningText": "compare recent predictions to fresh real outcomes",
  "output": [
    "1. Take a long-running production model",
    "2. Don't check uptime — check if it's still correct",
    "3. Compare recent predictions to fresh outcomes",
    "4. Quietly worse? That's drift — retrain on today's world"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 16.68s):_ Your turn. Take any model that's been running in production for a while. Don't check if the service is up — check if it's still right. Compare its recent predictions against fresh, real outcomes. If it's quietly gotten worse, you've caught drift. And now you know the fix isn't debugging the code — it's retraining on the world as it is now.

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Drift: Why Your Model Gets Worse While You Do Nothing",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — a model is a living thing. Thank you."
}
```
_narration (am_onyx, 6.93s):_ Drift: the model that rots while the code stands still. Monitor the world, not just the server, and retrain. Thank you.
