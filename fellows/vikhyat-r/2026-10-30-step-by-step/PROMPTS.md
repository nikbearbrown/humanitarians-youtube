# PROMPTS — hai-step-by-step

Per-beat record; the cue-by-cue version is `SCRIPT.md`.

## B00

- **Shows:** Composer: “why does ‘let's think step by step’ help an AI with math?”
- **9:16:** ClaudeComposerAsk916 — same props

## B01

- **Shows:** 23 apples · used 20 · bought 6 · how many? (Wei et al., 2022, Figure 1)
- **Cues:** “Take a simple” → a problem card; “twenty-three apples” → 23; “used twenty” → − 20; “six more” → + 6; “How many apples” → ?
- **9:16:** stacked

## B02

- **Shows:** answer only → 27 ✗ · correct: 9
- **Cues:** “In the paper's” → the prompt: answer only; “said twenty-seven” → 27, crossed; “answer is nine” → the right answer: 9
- **9:16:** stacked

## B03

- **Shows:** worked example (tennis balls) → 23 − 20 = 3 · 3 + 6 = 9 ✓
- **Cues:** “Now put a” → a worked example: 5 + 6 = 11; “writes its own” → a new answer card; “minus twenty is” → 23 − 20 = 3; “plus six is” → 3 + 6 = 9 ✓
- **9:16:** stacked

## B04

- **Shows:** chain-of-thought prompting · 8 worked examples, then the question
- **Cues:** “That's chain-of-thought” → the name; “a few examples” → a row of example cards; “before the question” → the question at the end; “used eight” → 8 examples
- **9:16:** stacked

## B05

- **Shows:** GSM8K · PaLM 540B · answer only 17.9% · with steps 56.9% · prior best 55% (fine-tuned GPT-3 + verifier)
- **Cues:** “On grade-school” → axes, 0–100% solved; “about eighteen percent” → answer only: 17.9%; “about fifty-seven” → with steps: 56.9%; “the previous best” → prior best: 55%
- **9:16:** bars stack

## B06

- **Shows:** GSM8K by PaLM size · 8B 4.9 → 4.1 · 62B 9.6 → 29.9 · 540B 17.9 → 56.9
- **Cues:** “But it only” → three model sizes, answer only; “helped large models” → with steps: 62B and 540B rise; “ten billion parameters” → 8B: lower with steps; “fluent steps” → fluent but illogical
- **9:16:** bars narrower

## B07

- **Shows:** Kojima et al., 2022 · no examples · “Let's think step by step.”
- **Cues:** “A second study” → the second study; “No worked examples” → the example slots, empty; “five words before” → Q: … A: ___; “let's think step” → Let's think step by step.
- **9:16:** stacked

## B08

- **Shows:** text-davinci-002 · MultiArith 17.7 → 78.7% · GSM8K 10.4 → 40.7%
- **Cues:** “With one OpenAI” → two pairs of bars; “about eighteen percent” → MultiArith: 17.7%; “seventy-nine” → with the phrase: 78.7%; “from ten to” → GSM8K: 10.4% → 40.7%
- **9:16:** bars stack

## B09

- **Shows:** MultiArith · step by step 78.7 · logically 74.5 · restaurant 17.5 · Abrakadabra 15.5 · none 17.7
- **Cues:** “The wording mattered” → “Let's think step by step.” 78.7%; “scored lower” → “Let's think about this logically.” 74.5% · “Let's think” 57.5%; “Phrases unrelated to” → unrelated phrases: 17.5%, 15.5%; “none at all” → no phrase: 17.7%
- **9:16:** bars narrower

## B10

- **Shows:** not proof of reasoning · steps can be wrong · for multi-step math: show the work
- **Cues:** “The authors are” → two caveats; “doesn't prove a” → not proof of reasoning; “steps can be” → a wrong step, a right answer; “show its work” → show the work
- **9:16:** stacked

## B11

- **Shows:** Think Step by Step. · @HumanitariansAI · Narration: AI voice (Kokoro am_onyx)
- **9:16:** title on two lines
