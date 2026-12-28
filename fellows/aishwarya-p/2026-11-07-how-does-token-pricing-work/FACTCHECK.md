# FACTCHECK — How Does Token Pricing Work in AI APIs?

Scope: a STEM/AI concept video on what AI APIs bill for. Full evidence table, sources and friction log are in PEDAGOGY.md (GATE P signed 2026-12-10); this file is the per-beat summary.
Method: each claim checked against the source named. The worked example uses generic units, so no price can date it.

| Beat | Claim | Status |
|---|---|---|
| B00A | Presenter intro | OK |
| B00 | A 2023 study: the same text can take up to 15 times as many tokens in one language as another; APIs bill tokens | Petrov et al., NeurIPS 2023; Anthropic pricing page. VERIFIED ("up to", no language named) |
| B01 | A token is a word, part of a word, a space or punctuation; vocabulary usually built by merging frequent pairs | OpenAI help "What are tokens"; Sennrich et al. 2016 (BPE). VERIFIED. On-screen split is labelled illustrative |
| B01 | English: 1 token ≈ 4 characters ≈ ¾ of a word | OpenAI help, attributed and called an estimate. VERIFIED |
| B02 | Input = system prompt, conversation so far, files; output = reply, and reasoning on models that reason | Anthropic API docs. VERIFIED |
| B02 | Anthropic's newer tokenizer can use up to 35% more tokens for the same text | Anthropic model migration guide (~1–1.35x). VERIFIED. On-screen "100 vs up to 135" illustrates the ratio |
| B02 | Providers offer tokenizer tools and counting endpoints | OpenAI Tokenizer / tiktoken; Anthropic count_tokens. VERIFIED |
| B03 | Output costs 5x input on Anthropic's current Claude models | Anthropic pricing page, Nov 2026. VERIFIED, scoped to "current" |
| B03 | Prompt read in one parallel pass; answer written one token at a time, a pass per token; cost formulas unpublished | Inference literature (prefill vs decode). OK, framed as mechanism |
| B04 | Units: 2,000 in + 500 out → 2,000 + 2,500 units; output 20% of tokens, ~56% of cost | Arithmetic. VERIFIED |
| B04 | Caching bills a repeated prefix at a fraction of input; batch is half price | Anthropic pricing page. VERIFIED ("a fraction" because multipliers differ by model) |
| B05 | Handoff: count one prompt, estimate a thousand runs | Author's exercise. OK |
| B06 | Outro | OK |

Corrections applied before audio: B04 rewritten in generic units (no dollar prices, no model name), at review; "usually" added to the vocabulary-building claim.
Limit: author self-check against public sources, not an independent review.
