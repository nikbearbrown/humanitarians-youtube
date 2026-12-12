# FACTCHECK.md — hai-step-by-step

Every claim that reaches the screen or the narration. Verified 2026-10-30 against the PDFs of the
sources, fetched that day and read as text (`pdftotext -layout`); quotes below are from them.

Verdicts: **SUPPORTED (primary)** · **ARITHMETIC** · **AUTHOR'S FRAMING / ILLUSTRATION**.

Primary sources:
- **[W]** [Wei et al., *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*,
  arXiv 2201.11903](https://arxiv.org/abs/2201.11903) (v6, 10 Jan 2023; first posted Jan 2022;
  NeurIPS 2022). Google Research, Brain Team.
- **[K]** [Kojima et al., *Large Language Models are Zero-Shot Reasoners*, arXiv
  2205.11916](https://arxiv.org/abs/2205.11916) (v4, 29 Jan 2023; first posted May 2022; NeurIPS
  2022). University of Tokyo and Google Research.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | In 2022, two studies found large models did much better on word problems when they wrote out steps first | SUPPORTED (primary) | [W] and [K], both posted 2022; results below |
| B01 | The cafeteria had 23 apples, used 20 for lunch, bought 6 more | SUPPORTED (primary) | [W] Figure 1, verbatim problem |
| B02 | In the paper's example, a model asked for just the answer said 27; the right answer is 9 | SUPPORTED (primary) / ARITHMETIC | [W] Figure 1, standard prompting output: "The answer is 27." 23 − 20 + 6 = 9 |
| B03 | With a worked example in the prompt, the model writes 23 − 20 = 3, 3 + 6 = 9 | SUPPORTED (primary) | [W] Figure 1, chain-of-thought output: "So they had 23 - 20 = 3 … they have 3 + 6 = 9. The answer is 9." The worked example is the tennis-ball exemplar (5 + 6 = 11) |
| B04 | Chain-of-thought prompting: a few step-by-step examples before the question; the paper used eight | SUPPORTED (primary) | [W] Abstract: "prompting a PaLM 540B with just eight chain-of-thought exemplars" |
| B05 | Grade-school math word problems: Google's largest model went from about 18% to about 57% | SUPPORTED (primary) | [W] Table 2, GSM8K, PaLM 540B: standard 17.9, chain of thought 56.9 |
| B05 | That beat the previous best, a model trained specially for the job | SUPPORTED (primary) | [W] Figure 2: prior best 55 (Cobbe et al., 2021; finetuned GPT-3 175B with a verifier); abstract: "surpassing even finetuned GPT-3 with a verifier" |
| B06 | It only helped large models; below about 10B parameters it usually made answers worse | SUPPORTED (primary) | [W] §3.2: "does not positively impact performance for small models, and only yields performance gains when used with models of ∼100B parameters"; §7: "chain of thought actually hurts performance for most models smaller than 10B parameters" |
| B06 | PaLM 8B 4.9 → 4.1; 62B 9.6 → 29.9; 540B 17.9 → 56.9 (GSM8K) | SUPPORTED (primary) | [W] Table 2 (appendix) |
| B06 | Small models wrote fluent steps that didn't add up | SUPPORTED (primary) | [W] §3.2: "models of smaller scale produced fluent but illogical chains of thought" |
| B07 | A second study: no worked examples, just "Let's think step by step" before the answer | SUPPORTED (primary) | [K] Abstract: "simply adding 'Let's think step by step' before each answer"; §3 template "Q: [X]. A: Let's think step by step." (a second prompt then extracts the answer) |
| B08 | With one OpenAI model, arithmetic problems: about 18% → 79%; the grade-school set: 10% → 41% | SUPPORTED (primary) | [K] Abstract: "MultiArith from 17.7% to 78.7% and GSM8K from 10.4% to 40.7% with large-scale InstructGPT model (text-davinci-002)" |
| B09 | Other phrases asking for reasoning scored lower, some by a lot | SUPPORTED (primary) | [K] Table 4 (MultiArith): "Let's think step by step." 78.7 · "Let's think about this logically." 74.5 · "Let's think" 57.5 · "The answer is after the proof." 45.7 |
| B09 | Unrelated phrases did no better than none | SUPPORTED (primary) | [K] Table 4: "By the way, I found a good restaurant nearby." 17.5 · "Abrakadabra!" 15.5 · "It's a beautiful day." 13.1 · no phrase 17.7 |
| B10 | Writing steps doesn't prove a model is reasoning | SUPPORTED (primary) | [W] §6: "this does not answer whether the neural network is actually 'reasoning,' which we leave as an open question" |
| B10 | The steps can be wrong even when the answer is right | SUPPORTED (primary) | [W] §6: "there is no guarantee of correct reasoning paths, which can lead to both correct and incorrect answers"; of 50 correct LaMDA 137B answers, two "coincidentally arrived at the correct answer" (§3.2) |
| B10 | For multi-step math, asking a large model to show its work can help a lot | AUTHOR'S FRAMING | Summary of B05–B08; scoped to large models and math, where both papers measured it. [K] reports no gain on commonsense tasks |
| — | Problem and answer cards on screen | ILLUSTRATION | Text is from [W] Figure 1; layout is ours |

## Cut, and why

- **Newer "reasoning" models that think before answering.** Related, but the sources here
  are the 2022 prompting papers; claims about later products would need their own sources.
- **The juggler example from [K] Figure 1** (16 balls → 8 golf → 4 blue). Clear, but a second
  worked problem would crowd the reel; the cafeteria problem carries the idea.
- **Exact model names on screen beyond PaLM and text-davinci-002.** LaMDA, GPT-3 and Codex
  results exist in [W] Table 2; one model family keeps B06 readable.
- **"Zero-shot chain of thought doesn't help commonsense questions."** True ([K] §4), kept to
  the FACTCHECK note above rather than the narration.
