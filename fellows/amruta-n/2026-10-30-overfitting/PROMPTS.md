# PROMPTS — overfitting

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; no generated stills, AI video or pantry assets.
Free path only. Recorded below is the pattern + prop contract per beat so a re-render
is reproducible.

All four patterns confirmed RENDERABLE via `./art scenes --check` (toolkit
`Downloads/brutalist.art-main1/brutalist.art-main`): `ClaudeComposerAsk`,
`ClaudeCodeBeat`, `ClaudeVerdictArtifact`, `HaiTitleOutro`.

**BOUT pattern change:** sheet supplied `ClaudeTitleOutro` (hardcodes `@NikBearBrown`);
swapped to `HaiTitleOutro` so the card reads `@HumanitariansAI`. Props unchanged.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "OVERFITTING",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# 99% on training data -> 55% on real data. what happened?",
  "runningText": "it didn't learn the pattern — it memorized the answers",
  "output": [
    "Model scores 99% on training data — you're thrilled",
    "Real new data? It falls to 55%",
    "It didn't learn the pattern",
    "It memorized the answers"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Hello, this is Amruta. Your model scores ninety-nine percent on your training data. You're thrilled. Then it meets real, new data and falls apart — fifty, sixty percent. What happened? It didn't learn the pattern. It memorized the answers. Today: overfitting — when a model memorizes instead of learning, and why a perfect training score can be a warning sign.

## B01 — ClaudeComposerAsk (bluf)

```json
{
  "topic": "THE ONE-BREATH VERSION",
  "segment": "BLUF",
  "greeting": "In short",
  "command": "# two ways to ace a practice test: understand, or memorize answers",
  "runningText": "both ace the practice; only one survives the real exam",
  "output": [
    "Two ways to ace a practice test",
    "Understand the material, or memorize the answers",
    "Both score perfectly on the practice",
    "Only understanding survives the real exam"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Here's the idea in one breath. There are two ways to ace a practice test: understand the material, or memorize the specific answers. Both score perfectly on the practice. Only one works on the real exam. A model that memorizes its training data looks brilliant on that data and fails on anything new — because it learned the answers, not the lesson.

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE STUDENT WHO MEMORIZED",
  "segment": "Illustrate",
  "greeting": "The picture",
  "command": "# memorize last year's exact answer key -> 100 on last year's test",
  "runningText": "this year's questions, reworded -> lost. never learned the history.",
  "output": [
    "A student memorizes last year's answer key",
    "Gets 100 on last year's exact test",
    "This year's questions, reworded — they're lost",
    "They learned answers, not the subject"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Picture a student cramming for a history test by memorizing last year's exact answer key. They get a hundred on last year's test. But this year's questions are worded differently, and they're lost — because they never learned the history, just the answers. A memorizing model is that student: perfect on the data it saw, helpless on data it didn't.

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "how to catch it: the train-vs-held-out gap",
  "code": "NEVER judge a model on data it trained on.\nhold out data it has never seen; test on THAT.\n\n  high on training, low on held-out  -> OVERFIT\n  (memorized, didn't generalize)\n\n  close on both                      -> it LEARNED\n\n# the gap between seen and unseen IS the story."
}
```
_narration (am_onyx):_ Here's how to catch it, and it's the most important habit in machine learning. You never judge a model on the data it trained on — of course it does well there, it's seen it. You hold out data it has never seen and test on that. If it scores high on training but low on the held-out set, that gap IS overfitting. The gap between 'seen' and 'unseen' is the whole story.

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · IT HIDES BEHIND A GOOD SCORE",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# training score up -> everyone happy -> ships -> fails on new data",
  "runningText": "fits the training data too perfectly, fits reality too poorly",
  "output": [
    "Training score climbs — everyone's happy",
    "Ships — then fails where every input is new",
    "Complex model + small data = easy to memorize",
    "Too perfect on training, too poor on reality"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ And overfitting is sneaky because it hides behind a great-looking number. The training score goes up, everyone's happy, the model ships — and then it quietly fails in the real world, where every input is new. The more complex the model and the smaller the data, the easier it is to memorize instead of learn. A model that fits its training data too perfectly often fits reality too poorly.

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Overfitting",
  "artifactHeading": "A perfect training score can be a red flag",
  "artifactLines": [
    "A perfect training score isn't a trophy — it can be a red flag.",
    "Memorizing aces the training data and fails on new data.",
    "Never judge a model on data it trained on — hold data out.",
    "A big gap between training and held-out scores = overfitting.",
    "What you want: a model that does well on data it has never seen.",
    "Be suspicious of a model that fits its training set too perfectly."
  ]
}
```
_narration (am_onyx):_ So the honest takeaway: a perfect training score isn't a trophy — it can be a red flag. What you actually want is a model that does well on data it has never seen. Always test on held-out data, watch the gap between training and real performance, and be suspicious of any model that fits its training set a little too perfectly.

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Ask for the held-out score",
  "greeting": "Your turn.",
  "command": "# impressive accuracy? ask: on seen data, or UNSEEN data?",
  "runningText": "no held-out score = you don't know if it learned",
  "output": [
    "1. See an impressive accuracy number",
    "2. Ask: measured on seen or unseen data?",
    "3. No held-out score? You don't really know",
    "4. It may just be repeating what it memorized"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Your turn. Any time you see a model with an impressive accuracy number, ask one question: was that measured on data the model trained on, or data it had never seen? If nobody can tell you the held-out score, you don't actually know if the model learned anything — you only know it can repeat what it memorized.

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Overfitting",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — test on data it's never seen. Thank you."
}
```
_narration (am_onyx):_ Overfitting: memorizing instead of learning — so always test on data the model has never seen. Thank you.
