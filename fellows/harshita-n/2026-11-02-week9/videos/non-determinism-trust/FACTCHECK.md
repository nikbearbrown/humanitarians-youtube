# FACTCHECK — non-determinism-trust

Status: **GATE F — PASS.** This reel makes a real, substantive claim
about inherent non-determinism in LLM output at fixed settings — this
gets a genuine accuracy pass, not just a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Even with temperature and every setting held exactly the same, sending the same prompt twice can come back slightly different. There's small randomness built into how the model samples each token, and sometimes even hardware-level variation in how the math gets computed." | ✓ PASS — accurate, well-documented phenomenon | Accurate: LLM text generation is a sampling process, so run-to-run variation can persist even at identical settings; additionally, floating-point arithmetic on GPUs is not strictly associative under parallel/batched execution, meaning the exact same inputs processed in a different batch or execution order can yield tiny numerical differences that compound into different sampled tokens. Both mechanisms are standard, well-documented realities of how deployed models are served, not a speculative or obscure claim. Correctly scoped as "can," not "always" | — |
| 2 | B02 | "Users expect a calculator: same input, same answer, every single time. AI doesn't work that way by default. That mismatch in expectations is a real trust problem design has to account for — not an occasional glitch you can just shrug off." | ✓ PASS — a fair, well-supported framing | Accurate: calculators and most traditional software are deterministic by design, and that expectation reasonably carries over to new software including AI products; correctly frames the resulting mismatch as a genuine product-trust consideration rather than overstating it as a universal failure | — |
| 3 | B03 | "If consistency matters for your feature, you have to design for it yourself. The model won't guarantee it for free." | ✓ PASS — the reel's thesis, directly supported by rows 1-2 | A fair, accurate summary — correctly implies that achieving consistency (e.g. via deterministic decoding modes, caching, post-processing, or constraining the feature's use of generated text) is a deliberate design choice layered on top of the model, not an automatic property of the model itself | — |
| 4 | B04 | "Why the Same Question Doesn't Always Get the Same Answer." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. The core claims (sampling randomness and hardware-level floating-
point variation can cause output to differ at fixed settings; this is
distinct from temperature; users bring deterministic-software expectations
that AI doesn't meet by default) are standard, well-established realities,
not obscure or speculative claims. No specific product, vendor, or real
model transcript is cited anywhere in the script or visuals — the
"...answer is 42" / "42.0" example outputs in B01 are generic,
illustrative placeholders, never a real model response.

## Scope note (not a correction, for reference)

This reel is explicitly scoped as distinct from `temperature-and-ux`,
which covers the *intentional*, user-controllable variability a
temperature setting introduces. This reel's claim is narrower and
different: that variation can occur even when temperature (and every
other setting) is held fixed, due to sampling randomness and hardware-
level numerical effects. The script keeps this distinction explicit in
B01's narration ("even with temperature... held exactly the same") so
the two reels don't contradict or blur into each other.
