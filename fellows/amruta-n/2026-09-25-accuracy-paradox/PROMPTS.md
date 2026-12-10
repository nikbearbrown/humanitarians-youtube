# PROMPTS — accuracy-paradox

Beat-prefixed prompts for open slots.

**No open slots.** All beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none requires a generated still, an AI video
beat, or a pantry asset. Nothing was sourced from Higgsfield or Smithsonian — the
free path carries the whole reel. Recorded below is the pattern + prop contract
each beat is rendered from, so a re-render is reproducible.

All four patterns confirmed RENDERABLE via `./art scenes --check` before any render:
`ClaudeComposerAsk`, `ClaudeCodeBeat`, `ClaudeVerdictArtifact`, `HaiTitleOutro`.

**BOUT pattern change:** the sheet as supplied named `ClaudeTitleOutro`, which
hardcodes `@NikBearBrown` and silently drops `handle`/`subline` (OUTRO-LOCK.md).
Swapped to `HaiTitleOutro` — the @HumanitariansAI outro, as used by sibling
`data-leakage` — so the card matches `metadata.channel`. Props unchanged.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "THE ACCURACY PARADOX · 99% AND USELESS",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# fraud detector, 99% accuracy, one line: always say 'not fraud'",
  "runningText": "right 99% of the time — and catches zero fraud",
  "output": [
    "A 99%-accurate fraud detector in one line",
    "Rule: always predict 'not fraud'",
    "If fraud is 1%, that's right 99% of the time",
    "And it catches exactly zero fraud"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 19.18s):_ Hello, this is Amruta. I'm going to build you a fraud detector right now, with ninety-nine percent accuracy, in one line. Here it is: always predict 'not fraud.' Done. If fraud is one percent of transactions, I'm right ninety-nine percent of the time. It's also completely useless — it never catches a single fraud. Today: why ninety-nine percent accuracy can be a terrible model.

## B01 — ClaudeComposerAsk (bluf)

```json
{
  "topic": "THE ONE-BREATH VERSION",
  "segment": "BLUF",
  "greeting": "In short",
  "command": "# accuracy = fraction correct — dominated by the common class",
  "runningText": "on rare events, high accuracy can hide total failure",
  "output": [
    "Accuracy = the fraction you got right",
    "Rare class? Just guess the common one → high accuracy",
    "While failing at the only case that matters",
    "You need metrics aimed at the rare case"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 17.58s):_ Here's the idea in one breath. Accuracy is just 'what fraction did I get right.' When one class is rare — fraud, disease, defects — you can score sky-high just by always guessing the common answer, while completely failing at the only thing that matters. Accuracy hides the failure. You need metrics that look at the rare case specifically.

## B02 — ClaudeCodeBeat (illustrate)

```json
{
  "title": "precision vs. recall — the honest metrics",
  "code": "PRECISION = of what I flagged as fraud, how much WAS fraud?\n            (measures false alarms)\n\nRECALL    = of all real fraud, how much did I CATCH?\n            (measures misses)\n\n# the 'always not fraud' model:\n#   accuracy = 99%   (looks great)\n#   recall   = 0%    (caught nothing — the truth)\n\n# on rare events, recall and precision tell the real story."
}
```
_narration (am_onyx, 17.92s):_ So we use two sharper metrics. Precision asks: of the cases I flagged as fraud, how many really were? That's about false alarms. Recall asks: of all the actual fraud, how much did I catch? That's about misses. My 'always not fraud' model has a recall of zero — it caught nothing. Accuracy said ninety-nine. Recall said zero. Recall told the truth.

## B03 — ClaudeComposerAsk (mechanism)

```json
{
  "topic": "THE TRADE-OFF · NO FREE LUNCH",
  "segment": "Mechanism",
  "greeting": "The tension",
  "command": "# flag more → catch more (recall↑) but more false alarms (precision↓)",
  "runningText": "the right balance depends on what each mistake costs",
  "output": [
    "Precision and recall usually trade off",
    "Flag more → higher recall, lower precision",
    "Flag less → the reverse",
    "Balance depends on the cost of each error type"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 18.90s):_ And here's the tension you can't escape: precision and recall usually trade off. Flag more things as fraud and you catch more real cases — recall goes up — but you also raise more false alarms — precision drops. Flag fewer, and the reverse. There's no free lunch. The right balance depends entirely on what a mistake costs: a missed fraud versus a falsely-blocked customer.

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · THE METRIC IS A DECISION",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# cancer screen → favor recall; spam filter → favor precision",
  "runningText": "picking the metric IS choosing what mistakes you'll tolerate",
  "output": [
    "The metric you pick is a real decision",
    "Cancer screen: favor recall (don't miss cases)",
    "Spam filter: favor precision (don't trash real mail)",
    "Pick accuracy on rare events → great-looking, useless"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 19.69s):_ This is why picking the metric is a decision, not a technicality. A cancer screen should favor recall — missing a real case is far worse than a false alarm you can re-test. A spam filter might favor precision — wrongly trashing a real email is worse than letting one spam through. Choose accuracy on a rare-event problem, and you'll ship something that looks great and does nothing.

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Why 99% Accuracy Can Be a Terrible Model",
  "artifactHeading": "One big number can hide total failure",
  "artifactLines": [
    "Accuracy is dominated by the common class — it hides rare-case failure.",
    "Precision measures false alarms; recall measures misses.",
    "They trade off — the right balance depends on error costs.",
    "Choose the metric deliberately; never trust accuracy alone."
  ]
}
```
_narration (am_onyx, 15.68s):_ So the honest takeaway: accuracy is a trap on imbalanced problems. A high number can hide a model that never does its actual job. Look at precision and recall, decide which matters for your problem based on what a mistake costs, and never let one big number tell you a model is good.

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Ignore accuracy, check recall",
  "greeting": "Your turn.",
  "command": "# great accuracy? find the rare class, then check recall on it",
  "runningText": "low recall = failing the real job, whatever accuracy says",
  "output": [
    "1. Take a model with a proud accuracy score",
    "2. Find how rare the important class is",
    "3. Ignore accuracy — look at recall on that class",
    "4. Low recall = it's not doing its actual job"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 16.47s):_ Your turn. Take any classifier you've built or seen, especially one with a great accuracy score. Ask: what fraction of the data is the rare class? Then ignore accuracy and look at recall on that rare class. If recall is low, the model is failing at its real job — no matter how proud the accuracy number looks.

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Why 99% Accuracy Can Be a Terrible Model",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — one number can hide total failure. Thank you."
}
```
_narration (am_onyx, 7.64s):_ The accuracy paradox: a great score that does nothing. On rare problems, trust precision and recall, not accuracy. Thank you.
