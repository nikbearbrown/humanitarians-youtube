# PROMPTS — hai-where-it-looks

Per-beat record; the cue-by-cue version is `SCRIPT.md`.

## B00

- **Shows:** Composer: “how does an AI know what ‘its’ refers to in a sentence?”
- **9:16:** ClaudeComposerAsk916 — same props

## B01

- **Shows:** recurrent model · one word per step · a summary passed along · first to last: n steps
- **Cues:** “Older models read” → words in a row, read left to right; “passing a summary” → a summary carried along; “had to wait” → steps numbered 1, 2, 3 …; “many steps away” → first to last: many steps
- **9:16:** column

## B02

- **Shows:** self-attention · every pair connected · path length O(1)
- **Cues:** “Attention lets every” → the words again; “every other word” → one word linked to all the others; “all at once” → every word linked to every other; “one step apart” → any two words: one step
- **9:16:** column

## B03

- **Shows:** “The Law will never be perfect, but its application should be just” (Vaswani et al., 2017, Figure 4)
- **Cues:** “Take an example” → the sentence; “What does its” → “its” highlighted, with a question mark
- **9:16:** sentence wraps

## B04

- **Shows:** “its” → a score for every word → weights that sum to 1 (illustrative)
- **Cues:** “When the model” → “its” picked out; “scores every other” → a score under every word; “into weights that” → the scores become weights · total 1
- **9:16:** bars narrower

## B05

- **Shows:** “its” attends to Law and application (Figure 4) · output = weighted sum
- **Cues:** “In the paper” → the weights for “its”; “very sharp” → two strong links: Law, application; “builds a new” → a new “its”, built from both
- **9:16:** stacked

## B06

- **Shows:** query · key · value · score = query · key · output = weighted values
- **Cues:** “Inside, each word” → one word, split into three; “A query” → query: what it looks for; “A key” → key: what it offers; “a value” → value: what it passes on
- **9:16:** stacked

## B07

- **Shows:** 8 heads · each its own pattern · heads “learn to perform different tasks”
- **Cues:** “And it does” → one attention pattern; “eight attention heads” → eight patterns side by side; “different heads learn” → each head lights different links
- **9:16:** 2 × 4 grid

## B08

- **Shows:** WMT 2014 EN→DE · BLEU 28.4 · more than 2 points above prior best (incl. ensembles) · 3.5 days on 8 P100 GPUs
- **Cues:** “On English to” → a translation score axis; “twenty-eight point four” → Transformer: 28.4; “more than two” → the best earlier result, more than 2 points lower; “three and a” → 3.5 days · 8 GPUs
- **9:16:** stacked

## B09

- **Shows:** pairs grow as n²: 4 words → 16 pairs · 8 words → 64 pairs
- **Cues:** “There is a” → a grid of word pairs; “doubling the length” → twice the words; “four times as” → four times the pairs
- **9:16:** grids stack

## B10

- **Shows:** each word gathers from the words that matter · “Attention Is All You Need”
- **Cues:** “So attention lets” → the sentence, with its links; “wherever they are” → near and far links; “attention is all” → the paper's title
- **9:16:** stacked

## B11

- **Shows:** Where It Looks. · @HumanitariansAI · Narration: AI voice (Kokoro am_onyx)
- **9:16:** title on two lines
