# FACTCHECK — context-windows-design

Status: **GATE F — PASS.** Unlike this channel's usual lightweight
template, this reel makes real technical claims about how transformer-based
language models work — per the user's explicit request, this gets a
genuine accuracy pass, not just a "no real product named" check. No
specific product, vendor, or numeric token limit is named anywhere in the
script (deliberate — see row 4).

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00 | "An AI assistant can feel like it has perfect memory — or forget what you said two messages ago. Same technology. Different limit." | ✓ PASS | Accurate, general observation. The underlying model is the same technology regardless of the product wrapped around it; the EXPERIENCE of "remembering" or "forgetting" is a product-level behavior (how much history is retained/sent to the model), which is exactly the reel's own point — not an overstatement | — |
| 2 | B01 | "Every model has what's called a context window — a hard cap on how much text it can actually see at once." | ✓ PASS — accurate core technical fact | This is correct and well-established for every current transformer-based LLM: the architecture processes a fixed maximum number of tokens in a single forward pass, commonly called the "context window" or "context length." This isn't a simplification or metaphor — it's the real, standard technical term | — |
| 3 | B01 | "Once a conversation passes that limit, the older parts literally fall off the edge." | ✓ PASS, with a noted simplification | This describes the most common real implementation strategy (a sliding window that drops the oldest turns once the limit is reached), which is genuinely how many chat products handle overflow. **Simplification flagged, not an error**: not every product handles overflow this way — some summarize older turns instead of dropping them outright, some truncate mid-conversation rather than strictly oldest-first. The script doesn't claim this is the ONLY way it's handled; B02 explicitly names summarizing and dropping as separate options, which correctly acknowledges the real variation in approaches | None needed — B02 already covers the nuance this row flags |
| 4 | — | No specific context-window SIZE (e.g., "128,000 tokens") is named anywhere in the script | ✓ PASS — deliberate design choice, not an omission | Any specific number would (a) necessarily be tied to one specific model/vendor at one point in time, and (b) go stale quickly as models evolve — violating this toolkit's own "strip the datable" principle (DOUBLE-CHECK LAW). The script stays at the level of the universal mechanism (every model has SOME cap), which doesn't date | — |
| 5 | B02 | "This isn't a bug you fix with better prompting. It's a real constraint." | ✓ PASS | Accurate and well-supported distinction: no prompt can make a model process more tokens than its architecture allows in a single context — this is a hardware/architecture-level limit, not a model-behavior quirk that prompting techniques can route around | — |
| 6 | B02 | "Good design means deciding what stays in view, what gets summarized, and what gets dropped — before the model ever sees it." | ✓ PASS — accurate framing, this is a real, documented product-design practice | This describes real, standard context-management techniques used across AI products: retrieval/selection of relevant history, summarization of older turns, and truncation. Presented correctly as a design decision made by the application layer, not the model itself | — |
| 7 | B03 | "If your AI forgets something important, the interface decided that. Not the model." | ✓ PASS — the reel's thesis, directly supported by rows 2–6 | This is the episode's own argument, but it's a well-supported one given the technical facts above: the MODEL has a fixed capacity; what specifically gets included, summarized, or dropped within that capacity is a choice made by the surrounding application, not an inherent property of the model's "memory." Correctly scoped — doesn't claim the model has no limit at all (it does; the window itself is the model's constraint), only that WITHIN that constraint, what's shown to it is an interface choice | — |
| 8 | B04 | "Why Context Windows Change What You Can Design." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of how transformer-based language models process context.
No specific product, company, or numeric limit is named, so there's
nothing that could go stale or require per-vendor verification.

## Terminology note (not a correction, for reference)

"Context window" and "context length" are used interchangeably in the
field; the script uses "context window," which is the more common term in
general/product discussion (vs. "context length," more common in technical
model-card documentation). Either would be accurate; no change needed.
