# FACTCHECK — undo-is-harder-for-ai

Status: **GATE F — PASS.** Original design-principle argument. No real
company, product, or incident is named or implied anywhere in the script,
and no statistic is presented as a measured real-world number. The
checkable surface is small: a handful of general claims about how
traditional undo works, how AI actions differ, and how prevention-first
design responds — all well within established HCI/reversibility doctrine.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00 | "Why is undo so much harder to design for AI than for almost anything else in software?" | N/A — framing question | Rhetorical setup; asserts nothing checkable | — |
| 2 | B01 | "Traditional software undo is simple because the action never leaves the system... nothing crosses outside the boundary of the program, so there's always a record a computer can reverse." | ✓ PASS, low risk | A standard, long-established description of how command-pattern/undo-stack implementations work in conventional software (the action and its inverse both live inside the application's own state) — not a claim about any specific product, general computing-science characterization | None needed |
| 3 | B02 | "AI products increasingly take actions that leave the system entirely. Sending an email. Booking a flight. Deleting a real file... posting something publicly... there's no simple ctrl+Z waiting to pull it back." | ✓ PASS, low risk | Restates the well-known agentic-AI distinction between in-system and out-of-system (real-world) actions — a general category claim about what agentic AI products can do, not a claim about a specific product's capabilities or behavior | None needed |
| 4 | B03 | "Some things are fully reversible... some are reversible with cost... and some are fully irreversible... no undo exists at all." | ✓ PASS, low risk | An original three-way taxonomy (the reel's own framing device), not a claim about measured real-world data or a cited external framework — editorial categorization, not a factual assertion requiring a source | None needed |
| 5 | B04 | "Good design has to work earlier than that — before the point of no return... confirmation steps that scale to how irreversible the action is... a cooling-off window... clear visibility into exactly what's about to become permanent." | ✓ PASS, low risk | Restates standard HCI error-prevention doctrine (friction/confirmation scaled to consequence severity, delay-before-commit patterns, visibility of system state before irreversible action) — general design-principle claims, no named product or statistic | None needed |
| 6 | B05 | "One drafts an email and waits quietly for you to hit send... the other decides on its own and sends it immediately... the undo button only ever matters before that line gets crossed." | N/A — hypothetical illustration | Explicitly framed as "picture two AI assistants" — a constructed contrast to illustrate the prior beat's point, not a claim about any real product's existing behavior | — |
| 7 | B06 | "The best undo for an AI action is stopping it before it ever happens, not trying to fix it after the fact." | N/A — editorial takeaway | This is the reel's own synthesized argument/opinion, restating B03–B05 in summary form; no new factual content | — |
| 8 | B07 | "Why 'Undo' Is Harder to Design for AI Than for Everything Else. I'm Harshita Nimbal." | N/A — title restate | No factual content | — |

## Open items blocking Gate F sign-off

None. The four substantive claims (rows 2–5) reflect established
HCI/reversibility doctrine about undo mechanics, agentic out-of-system
actions, and prevention-first design — not novel or risky assertions — and
no real product, company, or incident is named anywhere in the script.

## Editorial framing (labeled, no verification needed)

This reel argues a general design principle about undo and reversibility
in AI products — it is not a report on any named company's or product's
actual undo implementation. The "two AI assistants" contrast in B05 is an
explicit hypothetical, not a claim about a real product. No verbatim
quotes are used from any source.
