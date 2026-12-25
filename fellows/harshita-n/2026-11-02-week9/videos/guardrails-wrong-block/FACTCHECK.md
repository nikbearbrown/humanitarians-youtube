# FACTCHECK — guardrails-wrong-block

Status: **GATE F — PASS.** This reel makes a real, substantive claim
about how content-moderation guardrails work and why they occasionally
over-block — this gets a genuine accuracy pass, not just a "no real
product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Every AI product has a safety layer. It scans both what you ask and what the model writes back, checking for harmful content before any of it reaches you — a necessary filter, not an optional extra." | ✓ PASS — accurate, standard industry practice | Accurate: deployed AI products routinely run automated input and output moderation/safety filtering on both the user's prompt and the model's generated response, before the response is surfaced — a standard, widely-documented practice across the industry, not an obscure or speculative claim. Correctly scoped as a general mechanism, not a specific vendor's implementation | — |
| 2 | B02 | "Filters work on patterns, not perfect understanding. So a question about medication dosages, or a violent scene in a story, can occasionally get swept up alongside something actually risky. That's not a glitch — it's the filter choosing caution over precision." | ✓ PASS — a fair, well-documented characterization | Accurate: automated content filters (keyword/pattern/classifier-based) are well known to produce false positives on benign content that shares surface features with genuinely harmful content (a widely-documented phenomenon sometimes called "over-blocking" or "over-triggering" in content-moderation literature). Correctly frames this as an inherent tradeoff of pattern-based detection rather than a malfunction, and avoids claiming it's a universal or constant failure | — |
| 3 | B03 | "A guardrail that never over-blocks probably isn't blocking enough. The real design question isn't how to avoid mistakes — it's which mistake you'd rather make." | ✓ PASS — the reel's thesis, directly supported by rows 1-2 | A fair, accurate summary of the real precision/recall tradeoff inherent to any detection system: tightening a filter to eliminate false positives (over-blocking) necessarily raises the risk of false negatives (under-blocking), and vice versa. This is a standard, well-established property of binary classification/detection systems, not a speculative claim | — |
| 4 | B04 | "Why Guardrails Sometimes Block the Wrong Thing." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. The core claims (safety layers scan both input and output; pattern-
based filters trade precision for caution and can over-block benign
content; this is an inherent tradeoff, not a bug) are standard,
well-established realities of deployed content-moderation systems, not
obscure or speculative claims. No specific product, vendor, or real
flagged query is cited anywhere in the script or visuals — the
"medication dosages," "violent scene," and shared "dosage" keyword
examples in B01/B02 are generic, illustrative phrasing, never a real
moderation log entry.

## Terminology note (not a correction, for reference)

The script avoids technical terms like "classifier," "false positive
rate," or "precision/recall," using plain-language glosses ("safety
layer," "pattern match," "caution over precision") instead. This keeps
the explanation accurate at the conceptual level a general, AI-curious
audience needs, without requiring familiarity with machine-learning
evaluation terminology.
