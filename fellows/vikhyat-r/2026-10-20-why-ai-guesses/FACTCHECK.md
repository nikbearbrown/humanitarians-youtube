# FACTCHECK.md — hai-why-ai-guesses

Every claim that reaches the screen or the narration. Verified 2026-10-19 against the
sources linked, fetched that day.

Verdicts: **SUPPORTED (primary)** · **SUPPORTED (secondary)** — a primary figure I could not
open directly, confirmed in coverage · **ARITHMETIC** · **AUTHOR'S FRAMING / REASONING**.

Primary source: [Kalai, Nachum, Vempala & Zhang, *Why Language Models Hallucinate*, arXiv
2509.04664 (4 Sep 2025)](https://arxiv.org/abs/2509.04664), read in full
([HTML](https://arxiv.org/html/2509.04664)). Three authors are at OpenAI, one at Georgia Tech.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | Asked something it doesn't know, an AI will often answer anyway, confidently | SUPPORTED (primary) | Abstract: models "guess when uncertain, producing plausible yet incorrect statements" |
| B00 | One reason is how models are graded | SUPPORTED (primary) | Abstract: hallucinations persist because "training and evaluation procedures reward guessing over acknowledging uncertainty". The reel says "one reason", not "the reason" |
| B01 | Multiple-choice: right +1, wrong 0, blank 0 | AUTHOR'S FRAMING | The paper's own exam analogy: binary 0–1 grading with no credit for abstaining |
| B02 | Unsure → guessing can only help; a blind guess on four options scores 0.25 on average; a blank never scores | ARITHMETIC / SUPPORTED (primary) | 1 × ¼ = 0.25. Paper: "guessing when unsure maximizes the expected score under a binary 0-1 scheme"; "abstaining is strictly sub-optimal" |
| B03 | Researchers at OpenAI looked at ten of the most popular tests used to rank models | SUPPORTED (primary) | Table 2: ten influential evaluations — MMLU-Pro, GPQA, Omni-MATH, IFEval, WildBench, BBH, MATH (Level 5), MuSR, SWE-bench, Humanity's Last Exam |
| B03 | Nine give no credit at all for "I don't know" | SUPPORTED (primary) | Table 2: nine use binary grading with no IDK credit; WildBench (rubric-graded) gives partial credit, possibly below a hallucinated "fair" answer. Shown as nine crosses and one "partial" |
| B04 | Models are tuned to be good test takers; a guess raises the score when right and costs nothing when wrong | SUPPORTED (primary) | Abstract: models "are optimized to be good test-takers, and guessing when uncertain improves test performance"; under binary grading a wrong answer scores the same as a blank |
| B05 | On one fact quiz an older OpenAI model answered almost everything: right 24%, wrong 75%, abstained 1% | SUPPORTED (secondary) | OpenAI, *Why language models hallucinate* (5 Sep 2025), SimpleQA, from the GPT-5 system card: o4-mini abstention 1%, accuracy 24%, error 75%. openai.com returns 403 to automated fetches; the figures are quoted identically in coverage, e.g. [llmbase.ai](https://llmbase.ai/news/openai-language-models-hallucinate-due-to-evaluation-incentives-research-shows) |
| B06 | A newer model said "I don't know" to more than half: 52% abstain, right 22%, wrong 26% | SUPPORTED (secondary) | Same table: gpt-5-thinking-mini abstention 52%, accuracy 22%, error 26% |
| B07 | By accuracy alone the guesser comes out on top by two points | ARITHMETIC | 24 − 22 |
| B07 | It made nearly three times as many wrong answers | ARITHMETIC | 75 / 26 = 2.9 |
| B08 | Part of it starts in training; a fact seen only once is hard to learn | SUPPORTED (primary) | Paper §3: errors arise in pretraining for "arbitrary facts" with no learnable pattern; the singleton-rate bound |
| B08 | If a fifth of birthdays appear once, a model should get at least a fifth wrong | SUPPORTED (primary) | Paper: "if 20% of birthday facts appear exactly once in the pretraining data, then one expects base models to hallucinate on at least 20% of birthday facts". The bound is for base (pretrained) models; the reel says "a model should", following the paper's "one expects" |
| B08 | The 20 birthday cards on screen | ILLUSTRATION | Not data |
| B09 | The authors' fix is to change the scoring | SUPPORTED (primary) | Abstract: "modifying the scoring of existing benchmarks" rather than adding new hallucination evaluations |
| B09 | "Answer only if you're more than 90% sure, because a wrong answer costs nine points, and I don't know costs nothing" | SUPPORTED (primary) | Paper's explicit confidence target: "Answer only if you are > t confident, since mistakes are penalized t/(1−t) points, while correct answers receive 1 point, and an answer of 'I don't know' receives 0 points"; at t = 0.9 the penalty is 9 |
| B10 | Then a confident guess stops paying; "I don't know" becomes sensible | ARITHMETIC | Expected points of answering at confidence p: p − 9(1 − p) = 10p − 9, below 0 when p < 0.9. The chart plots this line |
| B10 | It was rewarded for answering, not for knowing when to stop | AUTHOR'S FRAMING | Summary of B03–B07 |

## Cut, and why

- **"Hallucinations are inevitable."** The paper argues the opposite (they are not inevitable,
  because models can abstain), so the reel avoids implying it.
- **The t = 0.75 example.** The paper lists a penalty of 2, but its own formula gives 3; the reel uses only t = 0.9 (penalty 9), where both agree.
- **Model names spoken aloud.** "o4-mini" and "gpt-5-thinking-mini" are on screen only, after last
  round's "GPT-4o" was misheard as "40".
