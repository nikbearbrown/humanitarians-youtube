# PEDAGOGY — How Does Token Pricing Work in AI APIs? (hai cli-explainer, STEM/AI concept video)

A concept video on what AI APIs bill for, built around one asymmetry: the model reads a prompt in one parallel pass but writes its answer one token at a time, so output tokens cost more than input tokens. It starts from a surprise (the same sentence can take up to fifteen times as many tokens in one language as another), explains what a token is and what counts as input and output, explains the price gap, and ends with a worked estimate in generic units: output is a fifth of the tokens but more than half the cost.

## Act structure

- B00A presenter intro (Humanitarians AI team) ✓
- B00 cold open — same sentence, different languages, up to 15× the tokens (2023 study); APIs bill tokens, not words ✓
- B01 — what a token is: chunks of text; a fixed vocabulary, usually built by merging frequent pairs; OpenAI's English rule of thumb ✓
- B02 — how models count them: input (system prompt, history, files) and output (reply, plus reasoning); tokenizers differ; count with your model ✓
- B03 — why output costs more: 5× on Anthropic's current Claude models; one parallel pass to read, one pass per written token ✓
- B04 — estimating the cost: generic units (input 1, output 5); 2,000 in + 500 out → 2,000 + 2,500 units; caching and batch discounts ✓
- B05 — HANDOFF: count one prompt's tokens, estimate a thousand runs, see which side dominates ✓
- B06 — OUTRO ✓

## Evidence discipline

| Claim | Source | Verdict |
|---|---|---|
| A 2023 study found the same text can take up to fifteen times as many tokens in one language as in another | Petrov, La Malfa, Torr, Bibi, "Language Model Tokenizers Introduce Unfairness Between Languages", NeurIPS 2023 ("differences up to 15 times in some cases") | OK — "up to" and "can" keep it as the extreme case the paper reports; no language named |
| AI APIs charge for tokens, not words or characters | Anthropic pricing page (per million tokens); OpenAI help, "What are tokens" | OK |
| A token is a chunk of text: a word, part of a word, a space or punctuation | OpenAI help, "What are tokens" | OK |
| Each model has a fixed vocabulary, usually built by merging the most frequent character pairs | Byte pair encoding (Sennrich, Haddow, Birch, 2016), used by GPT-family tokenizers | OK — "usually", since not every provider publishes its tokenizer method |
| In English, a token is about four characters, or three quarters of a word | OpenAI help ("1 token ≈ 4 characters", "≈ three-quarters of a word") | OK — attributed to OpenAI, called a rule of thumb; OpenAI calls them estimates |
| Input tokens: system prompt, conversation so far, files | Anthropic API docs (the API is stateless; full history is sent each request) | OK |
| On models that reason before answering, reasoning is billed as output | Anthropic API docs (thinking is billed whatever the display setting) | OK |
| Anthropic says its newer tokenizer can use up to 35% more tokens for the same text | Anthropic model migration guide (tokenizer introduced with Opus 4.7 uses roughly 1×–1.35× as many tokens) | OK — "up to", attributed |
| Providers offer tokenizer tools and counting endpoints | OpenAI Tokenizer tool / tiktoken; Anthropic `messages.count_tokens` | OK |
| On Anthropic's current Claude models, an output token costs five times an input token | Anthropic pricing page (every current model's output rate is 5× its input rate, as of November 2026) | OK — "current" scopes it; no figure in dollars |
| The model reads the prompt in one parallel pass, then writes one token at a time, each needing another pass | Inference literature: prefill is parallel and compute-bound, decode is sequential and memory-bandwidth-bound (e.g. "Understanding Inference Scaling for LLMs", arXiv 2605.19775; A Survey of LLMs, arXiv 2303.18223) | OK — framed as how inference works |
| Providers don't publish their cost formulas | Absence: no provider pricing page states one | OK — stated as an absence, so the mechanism isn't presented as any company's stated reason |
| Input 1 unit, output 5: 2,000 in + 500 out → 2,000 + 2,500 units; output a fifth of the tokens, more than half the cost | Arithmetic: 500/2,500 = 20%; 2,500/4,500 ≈ 56% | OK — illustrative units, no model or price named |
| Prompt caching bills a repeated prefix at a fraction of the input price | Anthropic pricing page (cache-read multipliers 0.1× or lower, varying by model) | OK — "a fraction" avoids a multiplier that differs by model |
| Batch requests cost half | Anthropic pricing page (Batch API: 50% discount on input and output) | OK |

## Friction protected

- Kept: no dollar prices and no model names in B04. The worked example uses units (input 1, output 5), so it can't date the video or read as a price quote.
- Kept: B03 names the 5× ratio only for "Anthropic's current Claude models". The video doesn't claim every provider uses that ratio, only that output "almost always" costs more.
- Kept: the cause of the price gap is framed as how inference works, and the narration says providers don't publish cost formulas.
- Kept: the 15× figure is "up to", from one 2023 study, with no language singled out.
- Kept: OpenAI's 4-characters rule is attributed and called a rule of thumb. It's for English only.
- Kept: caching is "a fraction", not 10%. Cache-read multipliers differ by model (0.1×, 0.05×, 0.025×).
- Dropped: the daily-spend example ($90 a day). It needed a real price.
- Dropped: fast-mode and long-context price tiers. They're real but would crowd a three-minute video.

VERDICT: PASS (signed by the human reviewer, 2026-12-10)
