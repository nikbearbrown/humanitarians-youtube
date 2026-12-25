# FACTCHECK — structured-output-ui

Status: **GATE F — PASS.** Like the channel's other recent technical
reels, this one makes real claims about how structured/JSON model output
works — this gets a genuine accuracy pass, not just a "no real product
named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "When an AI just returns a paragraph, your UI has to guess how to pull anything useful back out of it. Extracting a price, a date, a name, out of ordinary prose, is genuinely fragile." | ✓ PASS — accurate, well-established limitation | Accurate: parsing structured values out of unconstrained natural-language text (via regex, heuristics, or a second parsing model) is a well-known, widely-documented source of brittleness in AI product integrations — small phrasing or ordering changes in the generated prose can break naive extraction logic | — |
| 2 | B02 | "Structured output... Instead of a paragraph, the model returns something predictable — JSON, essentially — a name field, a price field, a date field, always arriving in the same shape." | ✓ PASS — accurate core mechanism | Correct, standard description of structured/JSON output: a real, widely-documented model capability (supported via schema-constrained decoding or JSON-mode style features across every major provider) that produces output conforming to a declared field structure, rather than free-flowing prose | — |
| 3 | B02 | "You're reading a field that's guaranteed to actually be there, labeled, where you expect it, whether this is the first request or the ten-thousandth." | ✓ PASS — accurate, matches how schema-constrained generation works | Accurate: when structured output is properly enforced (schema validation at generation time, not just requested via a prompt and hoped for), the declared fields are present in every valid response. The script doesn't overclaim that structured output is error-proof in general — it accurately describes the shape guarantee specifically | — |
| 4 | B03 | "Once the shape is locked in, you can build real interface components around it with genuine confidence — cards, forms, sortable tables, filters that actually filter." | ✓ PASS — accurate, sound UI-engineering reasoning | A fair, well-supported inference: UI components that depend on specific fields (sorting by a price field, filtering by a date field, rendering a name in a title slot) require that those fields reliably exist in a known location — exactly what structured output provides and free-form prose does not | — |
| 5 | B04 | "A travel assistant that just returns a paragraph... vs. the exact same assistant, returning structured flight objects... real cards, side by side, genuinely comparable." | ✓ PASS — a fair illustrative example, not a specific real product claim | A generic, schematic example (no real airline, price, or product named) illustrating a real, well-understood pattern in travel/booking product design — comparing structured line items as cards rather than reading prose descriptions. Accurately scoped as an illustration, not a claim about a specific real product's internals | — |
| 6 | B05 | "Structured output isn't just a backend convenience... It's what actually decides whether your product can have a real interface at all, or whether it's stuck being a wall of text." | ✓ PASS — the reel's thesis, directly supported by rows 1-4 | A fair, well-supported design argument following from the preceding technical facts — doesn't claim structured output is the ONLY factor in good interface design, just that it's a necessary precondition for certain classes of interface (comparable, sortable, filterable components) | — |
| 7 | B06 | "If you want an actual interface, not just a chat log, you need a shape the model can reliably commit to... That's a design requirement... not an engineering nicety." | ✓ PASS — fair summary framing | Consistent with and directly supported by the preceding rows | — |
| 8 | B07 | "Why Structured Output Changes What a UI Can Actually Build." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of structured/JSON model output (consistent across every
major provider's documentation on schema-constrained generation). No
specific product, vendor, or schema-definition library (e.g., a particular
JSON Schema or function-calling API) is named anywhere in the script, so
there's nothing that could go stale or require per-vendor verification.

## Terminology note (not a correction, for reference)

The script says "JSON, essentially" in B02 as a plain-language gloss for
structured output, without naming a specific encoding, schema standard, or
API feature (e.g., a particular provider's "JSON mode" or tool/function-
calling schema). This keeps the explanation accurate at the conceptual
level the general audience needs, without making a claim tied to one
vendor's specific implementation that could date or need per-provider
verification.
