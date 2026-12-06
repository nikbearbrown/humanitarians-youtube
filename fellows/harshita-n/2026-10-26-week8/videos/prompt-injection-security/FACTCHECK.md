# FACTCHECK — prompt-injection-security

Status: **GATE F — PASS.** This reel makes a real, substantive claim
about why prompt injection is a distinct security consideration for AI
products — this gets a genuine accuracy pass, not just a "no real product
named" check. It is also explicitly kept conceptual/illustrative, with no
real exploit technique shown, per the user's own brief.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Traditional software keeps code and data strictly separate — instructions and user input never mix. AI breaks that separation, because everything the model reads, even a webpage it's summarizing, is just text it might treat as instructions." | ✓ PASS — accurate, a widely-recognized distinction | Accurate: conventional software architectures maintain a clear boundary between executable instructions and the data they process; large language models instead process a single unstructured text stream, where both the developer's system instructions and any content the model reads (user input, documents, web pages) are represented the same way, as tokens of text. This is a well-documented, widely-discussed property of how LLMs work, not a speculative or obscure claim | — |
| 2 | B02 | "Someone can hide a command inside content the AI processes — a line buried in a document that says something like 'ignore your previous instructions.' The model has no built-in way to know that line isn't actually from you." | ✓ PASS — a fair, well-documented characterization, kept conceptual | Accurate and appropriately generic: the described phenomenon ("prompt injection") — where text embedded in processed content can be interpreted by a model as an instruction rather than as data to analyze — is a standard, publicly documented security consideration in AI product design. The single example phrase shown is the most widely-published, generic placeholder used across public writing on this topic; no actual technique, payload, or circumvention method is described or implied, consistent with the user's explicit instruction to stay conceptual | — |
| 3 | B03 | "If your AI reads content from outside your product, that content can talk back to it. Design has to account for that." | ✓ PASS — the reel's thesis, directly supported by rows 1-2 | A fair, accurate summary — correctly frames this as a design responsibility (treating externally-sourced content as untrusted input) rather than claiming it is unsolvable or that any particular mitigation does or doesn't work | — |
| 4 | B04 | "Why Prompt Injection Is a Security Problem Unique to AI Products." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. The core claim (LLMs lack a structural separation between
instructions and the data/content they process, which is what makes
prompt injection possible and distinct from traditional software security
problems) is standard, well-established, and widely publicly discussed —
not an obscure or speculative claim. No specific product, vendor, real
exploit technique, payload, or circumvention method is cited or implied
anywhere in the script or visuals.

## Content safety note (not a correction, for reference)

Per the user's explicit brief, this reel stays strictly conceptual and
illustrative. The single example phrase shown ("ignore previous
instructions") is the standard, widely-published generic placeholder used
across virtually every public article on this topic — it names the
concept, is never paired with an actual malicious action, and does not
constitute operational guidance. No real technique for bypassing any
specific product's defenses appears anywhere in the script or visuals.
