# FACTCHECK — multi-model-routing

Status: **GATE F — PASS.** Like the channel's other recent technical
reels, this one makes a real claim about how AI products are built — this
gets a genuine accuracy pass, not just a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Many products silently route each request to a different model behind the scenes. A quick, simple question might hit something fast and cheap. A genuinely complex one might get routed to something slower, but far more capable." | ✓ PASS — accurate, well-established practice | Accurate: routing requests across models of different size/cost/capability tiers based on estimated task complexity is a standard, well-documented architecture pattern in AI product engineering (sometimes called model routing, cascading, or tiered inference) — used specifically to balance response quality against latency and cost. No specific product or vendor is named; described as a general practice, which is accurate — many real products do this, though not universally | — |
| 2 | B02 | "This saves real cost and real speed at scale." | ✓ PASS | Accurate: smaller/cheaper models are faster and less expensive per request than larger/more capable ones, so routing simple requests to them reduces average cost and latency across a large volume of traffic — basic, uncontroversial economics of tiered model serving | — |
| 3 | B02 | "It means the 'same' assistant can behave slightly differently depending on which model actually answered this time — a consistency problem the user never sees the real cause of." | ✓ PASS — a fair, well-supported technical and design observation | Accurate: different models (even from the same family/provider) have different training, capacity, and behavior, so routing the same user-facing feature across multiple underlying models can produce genuinely different response style, accuracy, or tone depending on which model handled a given request. Since routing decisions are typically an internal implementation detail, a user has no direct way to know or control which model answered — correctly framed as invisible to the user, not a claim about any specific product's actual routing logic | — |
| 4 | B03 | "If your AI feels inconsistent from one moment to the next, it might not be one single AI at all." | ✓ PASS — the reel's thesis, directly supported by rows 1-3 | A fair, accurate summary — correctly hedged ("might") rather than claiming this is the cause of every instance of perceived inconsistency (other causes like temperature/sampling randomness, covered in this channel's own separate `temperature-and-ux` reel, or prompt/context differences also contribute) | — |
| 5 | B04 | "Multi-Model Routing: Why Your Product Might Be Talking to Several AIs at Once." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. The core claim (products routing requests across multiple models of
differing cost/capability, and this routing being invisible to users) is
standard, well-established practice in AI product engineering, not an
obscure or speculative claim. No specific product, vendor, or model name
is cited anywhere in the script, so there's nothing that could go stale or
require per-vendor verification.

## Terminology note (not a correction, for reference)

The script says "router" and "routed," which is standard terminology; some
implementations use "model cascading," "tiered inference," or "model
selection" for closely related patterns, with some technical differences
(e.g., a cascade may first try a cheap model and escalate only on
low-confidence output, rather than deciding upfront). The script stays at
the level of the shared, general concept rather than naming one specific
implementation pattern, which is the right altitude for a 50-second
general-audience explainer.
