# FACTCHECK — ai-harness-vs-model

Status: **GATE F — NOT SIGNED.** This is an original-topic episode with a
wholly hypothetical illustrative example (no real named products, no real
company/date claims) — the checkable surface is small: one technical claim
about how language models work, one terminology claim, and the standing
"is this presented as real?" question already flagged at PEDAGOGY sign-off.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02–B04, B07 | The whole "App A / App B" food-delivery example — two apps, same model, different confirmation/memory/behavior | ⚠ **ACCEPTED AS-IS (human override, PEDAGOGY.md 2026-09-13)** | Wholly hypothetical/illustrative — no real named product is claimed. Nothing in the current script explicitly tells the viewer this is illustrative rather than a real comparison | Already flagged at PEDAGOGY sign-off as an open item; approved to ship without an explicit "this is illustrative" caption. Recording it here so FACTCHECK doesn't silently re-approve it a second time |
| 2 | B05 | "The model itself never decided any of that... it just generates the most likely next response" | ✓ PASS (as a defensible simplification) | Accurate high-level characterization: a language model's weights implement next-token prediction; policy behaviors like tool-use permissions, persistent memory, confirmation flows, and how much reasoning is surfaced to the user are implemented by the surrounding application/agent code (the "harness" / "scaffold"), not stored as separate user-facing settings in the model itself. This is standard framing in contemporary agent-evaluation and AI-engineering discourse (e.g. "agent harness," "scaffolding" as used in third-party model-evaluation literature) | None needed — flagged as a simplification, not a technical paper; holds at the level of rigor this reel operates at |
| 3 | B06 | "The harness... decides four things: permission, memory, transparency, autonomy" | ✓ PASS (labeled as the episode's own framework) | This four-way split is the episode's own synthesis/teaching framework, not a citation of an established named taxonomy. "Harness" itself is real, common usage (the wrapper/scaffold around a model), but the specific four-lever grouping is this reel's own analytical device | Keep presenting it as the episode's framing (which the current narration already does — "That somewhere else is the harness... it decides four things"), not as a quote from an external source |
| 4 | B08 | "This is true of every AI product you've ever used — the chatbot, the coding assistant, the email drafter" | ✓ PASS (as a general design-principle claim) | Reasonable, non-controversial generalization: any product built on top of a model necessarily has *some* application layer controlling permissions/memory/transparency/autonomy, even if minimal. Not a claim about any specific named product | — |
| 5 | B00, B01, B09, B10, B11 | Framing, BLUF, takeaway, your-turn, outro | N/A — synthesis / argument | No new factual content beyond what's checked above | — |

## Open items blocking Gate F sign-off

None of the above are blocking in the sense of a false or unverifiable claim
— row 1 is a **human-accepted trade-off**, not an error, and rows 2–4 pass.
Gate F remains unsigned only because this checklist itself hadn't been
written until now; there is no outstanding factual correction needed.

## Editorial framing (labeled, no verification needed)

The entire food-delivery example (Acts HOOK through MAPPING) is illustrative
narrative device, not a reported finding — consistent with how the episode
already treats it (present tense, generic "App A / App B" naming, no company
name, no real screenshot). No verbatim quotes are used from any real source.
