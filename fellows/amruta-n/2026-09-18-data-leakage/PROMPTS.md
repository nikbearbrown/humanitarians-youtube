# PROMPTS — data-leakage

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions registered in
`runtime/remotion/src/Root.tsx` and rendered via `runtime/scripts/remotion_scenes.py`;
none required a generated still, an AI video beat, or a pantry asset. Nothing was
sourced from Higgsfield or Smithsonian, and nothing in this reel cost money.
Recorded below is the pattern + prop contract each beat was rendered from, as
shipped in the master, so a re-render is reproducible.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "DATA LEAKAGE · THE BUG THAT FAKES BRILLIANCE",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# model scores 99%. you ship. it collapses. why?",
  "runningText": "it didn't get smart — it cheated, silently",
  "output": [
    "Model scores 99% — you celebrate and ship",
    "In the real world, it collapses",
    "The usual culprit: data leakage",
    "It didn't get brilliant — it cheated"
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
  "command": "# training saw something it shouldn't have — the answers",
  "runningText": "great test score because it's still peeking; prod has no peek",
  "output": [
    "Leakage: info the model shouldn't see, sneaks into training",
    "Usually a peek at the answers or the future",
    "Test looks amazing — it's still peeking",
    "Production removes the peek — performance vanishes"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · READING THE ANSWER KEY",
  "segment": "Illustrate",
  "greeting": "The trap",
  "command": "# feature: 'treatment_prescribed' — known only AFTER diagnosis",
  "runningText": "the model learned to read a column that won't exist at predict time",
  "output": [
    "Predict disease; data has 'treatment prescribed'",
    "Model learns: treatment → had the disease",
    "But you only know treatment AFTER diagnosis",
    "At predict time that column is empty — it cheated"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "where leakage hides",
  "code": "# 1. a feature known only AFTER the outcome\n#      (treatment_prescribed, refund_issued, ...)\n# 2. scaling/encoding on the FULL dataset before the split\n#      -> training 'saw' the test set's statistics\n# 3. random split of a TIME SERIES\n#      -> model trains on the future to predict the past\n#\n# the one rule: training must NEVER touch anything the\n# model won't have at prediction time."
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · IT HIDES BEHIND GOOD NUMBERS",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# no error, no warning — just a suspiciously great score",
  "runningText": "good numbers don't get questioned — that's the danger",
  "output": [
    "No error, no warning — just a great-looking score",
    "Good numbers sail through review unquestioned",
    "It only surfaces in production, at the worst time",
    "Confidently, invisibly wrong"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Data Leakage",
  "artifactHeading": "When a model looks too good to be true, suspect leakage first — not last",
  "artifactLines": [
    "Leakage: training touches info it won't have at prediction time.",
    "It produces fake-perfect scores that collapse in production.",
    "Split first — then scale, encode, and engineer only on training data.",
    "For every feature ask: would I really have this at predict time?",
    "If not, it's a leak — catch it before production does.",
    "Watch the classics: after-the-fact features, full-data scaling, random time splits."
  ]
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Interrogate your best feature",
  "greeting": "Your turn.",
  "command": "# suspiciously great score? check your top feature",
  "runningText": "would I have this value at prediction time, for real?",
  "output": [
    "1. Model score looks great — don't celebrate yet",
    "2. Take your most powerful feature",
    "3. Ask: available at predict time, in the real world?",
    "4. 'Only after the outcome' = your leak, caught early"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Data Leakage",
  "handle": "@HumanitariansAI",
  "subline": "AI/STEM Explainers — if it looks too good, suspect leakage. Thank you."
}
```

---

## Note on BOUT

BOUT renders `HaiTitleOutro`, not `ClaudeTitleOutro`. The `handle` and `subline`
props above are real props on `HaiTitleOutro` and do render. They would be
silently dropped by `ClaudeTitleOutro`, which hardcodes `@NikBearBrown`. Do not
"simplify" this beat back to `ClaudeTitleOutro`. See `QC-VERIFY.md` note 2.
