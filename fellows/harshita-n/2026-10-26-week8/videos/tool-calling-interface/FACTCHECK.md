# FACTCHECK — tool-calling-interface

Status: **GATE F — PASS.** Like `rag-honest-answers` and `temperature-and-ux`,
this reel makes real technical claims about how tool-calling (function-
calling) works for language models — this gets a genuine accuracy pass, not
just a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Tool-calling means the model doesn't just generate text. It can call a real function — search the web, run a piece of code, check a calendar, query a database — and then use whatever comes back to keep going." | ✓ PASS — accurate core mechanism | This is the standard, well-documented tool-use / function-calling pattern used across every major model provider's API: the model emits a structured request to invoke a named function with arguments; the calling application executes the real function and returns the result to the model's context, which the model then conditions on to continue. Correctly generalized across tool types (search, code execution, calendar, database) rather than naming one specific vendor API | — |
| 2 | B01 | "It isn't guessing what a search result might plausibly say. It's actually making the call, reading the real result, and continuing the task... sometimes for several steps in a row before it ever replies." | ✓ PASS | Accurate. Multi-step tool use (the model calling several tools in sequence before producing a final user-facing response) is the standard behavior of "agentic" usage patterns — well documented in agent-design literature and every major provider's tool-use guides | — |
| 3 | B02 | "A paragraph can't clearly show, 'I searched for this, found that, then calculated something else'... They need a different visual structure than a sentence." | ✓ PASS — a design argument, not an empirical claim needing a citation | Sound reasoning: multiple discrete steps, each with distinct inputs/outputs, are poorly represented by undifferentiated prose — this is a standard interaction/information-design observation, not a technical claim about the model itself | — |
| 4 | B03 | "Which tool got called, what parameters it was called with, what came back from that call, and whether it actually worked or quietly failed." | ✓ PASS — matches real, standard tool-call telemetry | This is exactly the structured data a tool call actually produces in every major implementation: a tool name, an arguments/parameters object, a return value, and a success/error status. Not an invented list — it's the literal shape of a tool-call/tool-result pair in the standard request-response pattern | — |
| 5 | B04 | "Running a search, reading a calendar, checking a file — that's low-stakes... Sending a message, deleting something, making a purchase... needs a real pause before it goes through." | ✓ PASS — matches well-documented agent-safety practice | Distinguishing reversible/low-risk actions (read-only operations) from irreversible/consequential ones (sending, deleting, paying) and gating the latter behind explicit confirmation is a standard, widely-recommended agent product-safety pattern — consistent, for instance, with this channel's own prior `human-in-the-loop` reel's broader thesis, and with general human-in-the-loop design practice for autonomous systems | — |
| 6 | B05 | "It needs an actual action log... status indicators for every single step... sometimes parallel or branching displays... a fundamentally different information architecture than one simple back-and-forth conversation thread." | ✓ PASS — sound design reasoning, consistent with the preceding technical claims | Directly follows from rows 1-4: if a single turn can involve multiple real tool calls with distinct parameters/results/statuses, and sometimes concurrent ones, then a linear chat-log data structure (one text blob per turn) cannot represent that state — a richer, step-addressable structure is required. This is an architectural inference from established facts, not a new unverified claim | — |
| 7 | B06 | "A chatbot has a conversation. An agent has a job to do. And showing how it's actually doing that job... is the real interface design problem." | ✓ PASS — the reel's thesis, directly supported by rows 1-6 | Fair summary framing; doesn't overstate or claim this is the ONLY interface design problem for agents, just that it's the one this reel is about | — |
| 8 | B07 | "Tool-Calling: Why Agents Need a Different Interface Than Chatbots." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of tool-calling / function-calling as implemented across the
field (the structured call → execute → return-result → continue pattern is
consistent across every major provider's documentation). No specific
product, vendor, or API is named anywhere in the script, so there's nothing
that could go stale or require per-vendor verification.

## Terminology note (not a correction, for reference)

"Tool-calling" and "function-calling" are used interchangeably across the
field; this script uses "tool-calling" throughout, which is the more common
term in general agent-design discussion (vs. "function-calling," more
common in API-level documentation for a single call). Either would be
accurate; no change needed.
