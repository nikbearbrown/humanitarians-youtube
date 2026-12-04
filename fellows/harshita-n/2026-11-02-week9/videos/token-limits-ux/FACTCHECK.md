# FACTCHECK — token-limits-ux

Status: **GATE F — PASS.** Like `rag-honest-answers`, `temperature-and-ux`,
and `tool-calling-interface`, this reel makes real technical claims about
how tokens and generation length limits work — this gets a genuine accuracy
pass, not just a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Every response a model gives you has a hard length cap under the hood, measured in tokens — small word-pieces, not whole words." | ✓ PASS — accurate core mechanism | Standard, well-established fact: every current transformer-based LLM generates a bounded maximum number of output tokens per response (a real, documented API parameter in every major provider's documentation, often called a max-output-tokens or max-tokens setting). "Tokens" being subword units rather than whole words is the standard, correct description of how tokenizers (BPE and similar schemes) work | — |
| 2 | B01 | "A short common word is usually one token; a longer or unusual word might be split into two or three." | ✓ PASS — accurate, well-established behavior | Correct and standard: common short words are frequently single tokens in typical vocabularies, while longer, rarer, or morphologically complex words are split into multiple subword tokens. This is textbook tokenizer behavior, not a simplification that misleads | — |
| 3 | B01 | "Once the response hits that cap... it simply stops, mid-thought, wherever the count happens to land — the model has no concept of 'almost done.'" | ✓ PASS | Accurate: generation is a token-by-token autoregressive process with no built-in planning toward a target ending; when the token budget for a request is exhausted, generation halts regardless of whether the current sentence or thought is complete | — |
| 4 | B02 | "The user doesn't see a clean message that says 'engineering limit reached.' They just see a broken, confusing answer that stops for no visible reason." | ✓ PASS — a product-design observation, not a claim needing a citation | Accurately describes a common real failure mode: the underlying API response typically does carry a machine-readable stop/finish reason (e.g., indicating the output was truncated due to length), but unless the application surfaces that signal to the user, the user only sees the truncated text itself. Correctly framed as an application/interface choice, not an inherent limitation of the model | — |
| 5 | B03 | "Summarizing a long input before it's even sent... Chunking a long output into a 'continue' pattern... Truncating gracefully, with a clear signal." | ✓ PASS — matches real, documented product patterns | All three are genuine, widely-used mitigation patterns in real AI products: input summarization/compression to preserve output budget, multi-turn continuation patterns for long-form output, and explicit truncation signaling in the UI. Not invented patterns — these are standard practice recommendations across AI product design guides | — |
| 6 | B04 | "Longer responses cost more to generate, and they take longer to arrive... it's a product decision, made on purpose, every single time a limit actually gets set." | ✓ PASS — accurate and well-supported | Accurate: inference cost and latency both scale with the number of tokens generated (compute cost per generated token, and generation is sequential so more tokens means more wall-clock time) — this is a basic, uncontroversial property of autoregressive generation, consistently reflected in usage-based pricing across every major provider. The "it's a product decision" framing is the reel's reasonable interpretive claim, directly supported by the preceding technical fact | — |
| 7 | B05 | "A 'show more' button... A response that streams in... An option to ask for a shorter version, or a longer one." | ✓ PASS — matches real, common, widely-shipped UI patterns | All three are standard, widely-recognized UI patterns for managing generated-text length and latency: progressive disclosure ("show more"), token-by-token streaming display, and user-adjustable output length. No specific product is named; these are described as general patterns, which is accurate — they appear across many real AI products | — |
| 8 | B06 | "A token limit sounds like an engineering detail. Handled badly, it's the exact moment your product looks broken... Handled well, the user never even notices it was there." | ✓ PASS — the reel's thesis, directly supported by rows 1-7 | Fair summary framing; doesn't overstate — acknowledges both a bad and a good outcome rather than claiming the limit can be eliminated entirely | — |
| 9 | B07 | "Why Token Limits Are a UX Constraint, Not Just an Engineering One." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of tokenization and generation length limits (consistent
across every major model provider's documentation and standard NLP/ML
practice). No specific product, vendor, or numeric token limit is named
anywhere in the script, so there's nothing that could go stale or require
per-vendor verification.

## Terminology note (not a correction, for reference)

The script uses "token limit" and "length cap" interchangeably, and avoids
the more technical terms "max_tokens parameter" or "finish_reason: length"
except as a single schematic label inside B02's diagram (`STOP REASON:
max_tokens`), which is presented as a generic, illustrative internal status
rather than a claim about any specific vendor's literal field name. This
keeps the script at the right level for a general audience while staying
accurate about the underlying mechanism.
