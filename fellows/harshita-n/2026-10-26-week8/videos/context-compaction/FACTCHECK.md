# FACTCHECK — context-compaction

Status: **GATE F — PASS.** This reel makes a real, substantive claim
about how conversation history is handled once it outgrows a model's
context window — this gets a genuine accuracy pass, not just a "no real
product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Once a conversation outgrows the context window, older messages don't just vanish. Many products quietly summarize or compress them into a much shorter version, before the model ever sees that part of the conversation again." | ✓ PASS — accurate, standard industry practice | Accurate: long-running AI chat products commonly handle context-window overflow by summarizing or compressing earlier turns into a condensed form (often called "context compaction" or "conversation summarization") rather than simply truncating or deleting them outright, so the conversation can continue beyond the model's fixed context limit. Correctly scoped as "many products," not a universal claim about every implementation | — |
| 2 | B02 | "That compression is invisible by default. A detail from early in the conversation can get smoothed away in the summary, and the user has no real way of knowing what got kept versus what quietly got lost." | ✓ PASS — a fair, well-supported characterization | Accurate: summarization is inherently lossy — a generated summary cannot guarantee preservation of every specific detail from the original text, and when this happens automatically, behind the scenes, without surfacing what was dropped, the end user has no built-in way to verify what survived. Correctly frames this as a property of automatic summarization generally, not a flaw unique to any one product | — |
| 3 | B03 | "If something important got dropped, the user should be able to tell. Silence isn't the same thing as memory." | ✓ PASS — the reel's thesis, directly supported by rows 1-2 | A fair, accurate design argument — correctly frames detectability of loss (not the mere existence of compression) as the real product-design gap, without claiming all compaction is harmful or that it should be eliminated | — |
| 4 | B04 | "What Happens to Old Messages When a Conversation Gets Too Long." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. The core claim (context-window overflow is commonly handled via
summarization/compaction rather than deletion, and that compaction is
lossy and typically invisible to the end user) is standard, well-
documented practice in long-running AI chat products, not an obscure or
speculative claim. No specific product, vendor, or real compaction
transcript is cited anywhere in the script or visuals — the "allergic to
peanuts" / "discussed food preferences" example in B02 is a generic,
illustrative placeholder, never a real product's actual summarization
output.

## Terminology note (not a correction, for reference)

The script uses "compress," "summarize," and "the model only sees the
summary" as plain-language glosses for what is sometimes called "context
compaction," "conversation summarization," or "context window management"
in technical documentation. This keeps the explanation accurate at the
conceptual level a general, AI-curious audience needs, without requiring
familiarity with any single vendor's specific implementation or
terminology.
