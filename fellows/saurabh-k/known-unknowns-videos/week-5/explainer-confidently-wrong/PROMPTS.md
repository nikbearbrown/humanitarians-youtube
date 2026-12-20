# PROMPTS — hai-confidently-wrong

**No open slots.** Every beat renders from a registered composition, so there are no request
cards for supplied media. This file records the two prompts that appear *inside* the film,
which are content rather than production instructions.

## B00 — the opening ask (shown in the Claude composer)

> When a model tells you it is ninety percent sure, what is that number actually measuring?
> I ran fifty eight tasks where I knew the right answer, and checked.

## B05 — the prompt that produced the evidence (shown as `prompt.txt`)

The real response schema put to the model on every one of the 131 calls, recorded verbatim
in `results/run.meta.json`:

> Is the evidence above enough?
>
> `{"sufficient": true | false, "missing": [ ... ], "confidence": 0.0 - 1.0}`

## B09 — Your Turn (the handoff, read aloud)

> Ask it ten things you already know. Five it should get right, five it should not. Then
> check whether the confidence number told those two groups apart.

The handoff is an **audit**, not a build: the viewer tests the number rather than the model,
using questions whose answers they already hold. That is the same move the research uses —
know the answer before you ask the question.
