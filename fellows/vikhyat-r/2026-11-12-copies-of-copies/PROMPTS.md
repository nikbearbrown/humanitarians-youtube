# PROMPTS — hai-copies-of-copies

Per-beat record; the cue-by-cue version is `SCRIPT.md`.

## B00

- **Shows:** Composer: “what happens when AI learns from AI-written text?”
- **9:16:** ClaudeComposerAsk916 — same props

## B01

- **Shows:** human data → model 0 → its text → model 1 → … → model n (Figure 1a)
- **Cues:** “Picture a chain” → human text → model 0; “Its output trains” → model 0's text → model 1; “generation after generation” → the chain runs on: 2, 3 … n
- **9:16:** the chain runs down a column

## B02

- **Shows:** a distribution, generation by generation · rare cases in the tails sampled less · tails thin (illustrative)
- **Cues:** “Each copy is” → generation 0: a bell curve; “Rare things get” → the tails marked: rare cases; “fewer of them” → fewer samples land in the tails; “start to disappear” → the tails thin, generation by generation
- **9:16:** curves stack

## B03

- **Shows:** early model collapse: losing the tails · “such events are often relevant to marginalized groups”
- **Cues:** “The researchers call” → label: early model collapse; “rare cases go” → the tails fade out; “marginalized groups” → “often relevant to marginalized groups”
- **9:16:** stacked

## B04

- **Shows:** late model collapse: “little resemblance to the original” · “substantially reduced variance” (illustrative curves)
- **Cues:** “Keep going, and” → more generations stack up; “late model collapse” → label: late model collapse; “little resemblance” → the curve drifts from the original; “far less variety” → it narrows to a spike
- **9:16:** curves stack

## B05

- **Shows:** OPT-125m (Meta) fine-tuned on WikiText-2 · generation n trained on generation n−1's output · 5 runs
- **Cues:** “To test this” → OPT-125m, from Meta; “standard text dataset” → WikiText-2 → generation 0; “Each new generation” → gen 1 ← gen 0's text · gen 2 ← gen 1's text …
- **9:16:** column

## B06

- **Shows:** perplexity on real test text (higher = worse) · generation 0: 34 · generated data only: “losing some performance, from 20 to 28 perplexity points”
- **Cues:** “Their score was” → a perplexity axis · higher = worse; “thirty-four” → generation 0 (real data): 34; “twenty to twenty-eight” → trained on generated text: “from 20 to 28 perplexity points” (the paper’s words)
- **9:16:** bars stacked

## B07

- **Shows:** Example 1 · input: parish church towers · Gen 0: “Revival architecture…” · Gen 9: “black-tailed jackrabbits, white-tailed jackrabbits, blue-tailed jackrabbits…”
- **Cues:** “One example starts” → the input: parish church towers; “Generation zero still” → gen 0: “Revival architecture such as St. John's Cathedral…”; “By generation nine” → gen 9: “…black-tailed jackrabbits, white-tailed jackrabbits, blue-tailed…”
- **9:16:** text cards stack

## B08

- **Shows:** three errors compounding: statistical approximation · functional expressivity · functional approximation
- **Cues:** “Why does it” → three sources of error, stacking up; “too few samples” → statistical: finite samples; “can't represent everything” → expressivity: a limited model; “aren't perfect” → approximation: imperfect learning
- **9:16:** three rows

## B09

- **Shows:** 10% of original data kept each generation → “only minor degradation” · both regimes degrade (Figure 1b, c)
- **Cues:** “Keeping some of” → the chain, with real data feeding back in; “a tenth of” → 10% real data, every round; “only slightly” → a small rise in perplexity; “both setups still” → both lines still rise
- **9:16:** charts stack

## B10

- **Shows:** genuine human data: “increasingly valuable” · provenance · copies of copies lose the tails first
- **Cues:** “So, according to” → genuine human data: more valuable; “where text came” → a provenance tag on each page; “A copy of” → copies of copies: the tails gone
- **9:16:** stacked

## B11

- **Shows:** Copies of Copies. · @HumanitariansAI · Narration: AI voice (Kokoro am_onyx)
- **9:16:** title on two lines
