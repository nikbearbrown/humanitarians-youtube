# FACTCHECK — streaming-changed-fast

Status: **GATE F — PASS.** Like the channel's other recent technical
reels, this one makes real claims about how streamed generation works —
this gets a genuine accuracy pass, not just a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Streaming means the model doesn't generate the full answer and send it all at once. It sends each piece the moment it's actually generated." | ✓ PASS — accurate core mechanism | Standard, well-established fact: streaming is a real, widely-documented API/product feature across every major model provider, where generated tokens are delivered incrementally to the client as they're produced, rather than buffering the complete response server-side before sending anything | — |
| 2 | B02 | "This changed perception, not real speed. The total time it takes the model to finish generating doesn't necessarily change at all... watching text appear immediately... feels dramatically faster." | ✓ PASS — accurate, well-established UX principle | Accurate: streaming doesn't inherently reduce total generation time (the model still takes the same compute to produce all tokens) — what it changes is time-to-first-visible-content and continuous progress feedback. This is a well-documented perceived-performance principle in UX/HCI research (progressive disclosure reduces perceived wait time even when total completion time is unchanged or similar) | — |
| 2 | B02 (visual) | The reused `LatencyStateCompare` component's synced elapsed clock and schematic `elapsedLabel: "0:05"`. | ✓ PASS — schematic, not a claimed real benchmark | The component's own documentation states its point explicitly: both states tick to an identical final value to demonstrate real latency is the same while on-screen experience diverges. "0:05" is a generic illustrative duration, not a measured real statistic for any product | — |
| 3 | B03 | "Before streaming existed, a five-second wait was completely normal... Now, a blank loading screen for even two seconds feels broken... users have quietly been trained... to expect visible progress." | ✓ PASS — a fair, well-supported UX observation | This describes a real, well-documented shift in user expectations as streaming became common across chat-style AI products — a widely-discussed pattern in product design circles, though the specific "5 seconds" / "2 seconds" figures are illustrative, not measured statistics, and are presented that way (no citation or specific study implied) | — |
| 4 | B04 | "Streaming means the interface itself has to gracefully handle partial, incomplete data arriving in real time... rendering a half-finished sentence, or a half-built table... in a way that reads clearly as 'still working'." | ✓ PASS — accurate, well-documented implementation challenge | Accurate: this is a real, commonly-discussed implementation concern in streaming UI design — partial-state rendering (incomplete markdown, half-built structured elements) genuinely requires deliberate handling (loading cursors, skeleton states, progressive parsing) to avoid looking broken, as opposed to naively rendering whatever partial text has arrived | — |
| 5 | B05 | "Structured output, like JSON, is much harder to stream safely, because a half-received object isn't valid data yet... Streaming isn't automatically the right call everywhere." | ✓ PASS — accurate, well-established technical limitation | Accurate: a JSON document is only syntactically valid once complete (or validly truncatable by a schema-aware streaming parser) — naively streaming raw JSON character-by-character and trying to parse/use it before the closing brace arrives produces invalid, unusable data. This is why many real implementations either stream only the prose portions of a response, buffer structured sections fully before rendering, or use specialized incremental-JSON-parsing techniques — a genuine, well-known tradeoff, not an invented one | — |
| 6 | B06 | "Fast used to simply mean the answer arrived. Now it means you can actually watch it arriving... A UX shift that streaming itself created — not a hardware one." | ✓ PASS — the reel's thesis, directly supported by rows 1-5 | A fair, accurate summary — correctly attributes the shift to an interface/experience change rather than a claim about underlying model or hardware speed improvements | — |
| 7 | B07 | "Why Streaming Responses Changed What 'Fast' Means." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of streamed/incremental generation (consistent across every
major model provider's documentation) and well-documented UX/perceived-
performance principles. No specific product, vendor, or real benchmark
figure is named or claimed anywhere in the script or its reused visual
component, so there's nothing that could go stale or require per-vendor
verification.

## Terminology note (not a correction, for reference)

The script doesn't distinguish token-level streaming (the raw mechanism)
from higher-level streaming UI patterns (e.g., streaming markdown
rendering, streaming structured output with incremental validation) —
these are related but distinct layers in a real implementation. Staying
at the general "streaming" level is the right altitude for a general-
audience explainer and doesn't misstate how any specific layer works.
