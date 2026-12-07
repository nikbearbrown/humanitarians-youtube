# FACTCHECK — system-prompts-invisible-layer

Status: **GATE F — PASS.** Like the channel's other recent technical
reels, this one makes real claims about how system prompts work — this
gets a genuine accuracy pass, not just a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "A system prompt is a set of hidden instructions the product itself sets, running quietly before your message is ever even seen by the model. It's invisible to you entirely." | ✓ PASS — accurate core mechanism | Standard, well-established concept: a system prompt (sometimes called a "system message" or developer-set instruction) is text supplied by the application developer, placed ahead of the user's own message in the context the model processes. In most consumer products this text is not shown to the end user in the interface at all — an accurate, standard description, not an overstatement | — |
| 2 | B02 | "What it actually controls is substantial... Tone. Personality... what the assistant will do, and what it flatly won't... made by an actual person on a team somewhere." | ✓ PASS — accurate, well-documented practice | Accurate: system prompts are the standard mechanism products use to set assistant persona/tone and behavioral guardrails (refusal policies, topic restrictions, etc.) — this is explicitly described as a core use case in every major provider's own documentation on system prompts/instructions, and is real, human-authored product work, not an automated or incidental byproduct | — |
| 3 | B03 | "Writing a good system prompt is a lot closer to writing a style guide and a behavior specification than it is to writing code." | ✓ PASS — a fair, well-supported characterization | Accurate characterization: system prompts are authored in natural language, describing desired tone, boundaries, and behavior patterns — closer in form and authorship skill set to a style guide or policy document than to source code, even though the artifact technically functions as a kind of "input" the same way code does. This is a common, apt analogy used in AI product-design discussion, not a misleading simplification | — |
| 4 | B03 (examples) | 'Friendly but concise.' 'Never give medical advice.' | ✓ PASS — generic illustrative examples, not claimed real quoted text | These are standard, widely-used illustrative examples of the KIND of directive a system prompt might contain — the script never claims these are verbatim text from any specific real product's actual system prompt. Presented and understood as representative examples, which is accurate | — |
| 5 | B04 | "What you type doesn't override the system prompt sitting beneath it. It operates inside it, constrained by it... sometimes those two layers genuinely pull in different directions." | ✓ PASS — accurate core mechanism | Accurate: the system prompt and the user's message are both part of the same context the model processes, but the system prompt is generally positioned and weighted (by both placement and, in many implementations, by training/fine-tuning for instruction-hierarchy adherence) to take precedence when instructions conflict. A user's request doesn't erase or override the system-level instruction — well-documented, intentional behavior in modern model/product design, not a bug | — |
| 6 | B05 | "When a product behaves strangely, or flatly refuses something you asked for in good faith, you have no real way to see why. The actual reason is very often sitting quietly in a hidden instruction." | ✓ PASS — a fair, well-supported design observation | Accurate: since system prompts are typically not exposed to end users, a refusal or unexpected behavior driven by a system-level instruction will appear to the user as unexplained — the underlying cause is real and common, even though it's stated as a general pattern rather than about one specific product's specific behavior | — |
| 7 | B06 | "You didn't just talk to the AI. You talked to the AI, filtered through everything the product already decided it should be, before your very first word ever arrived." | ✓ PASS — the reel's thesis, directly supported by rows 1-6 | A fair, accurate summary metaphor for the preceding technical facts | — |
| 8 | B07 | "System Prompts vs. What You Type: The Invisible Layer Shaping Every Answer." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of system prompts and instruction hierarchy (consistent
across every major model provider's own documentation on this topic). No
specific product, vendor, or actual quoted system-prompt text is named or
claimed anywhere in the script, so there's nothing that could go stale or
require per-vendor verification.

## Terminology note (not a correction, for reference)

The script uses "system prompt" throughout, which is the most common
general term; some providers use "system message," "system instructions,"
or "developer message" for closely related concepts, with some
implementation differences between them (e.g., distinct developer vs.
system roles in a few APIs). The script stays at the level of the shared,
universal concept across these variants rather than naming one specific
provider's terminology, which is the right altitude for a general-audience
explainer and avoids a claim that could date or vary oddly across cases.
