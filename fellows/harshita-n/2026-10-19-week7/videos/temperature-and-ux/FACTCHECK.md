# FACTCHECK — temperature-and-ux

Status: **GATE F — PASS.** Like `context-windows-design`, this reel makes
real technical claims about how language models generate text — per the
user's explicit request ("keep the explanation of temperature accurate as a
real sampling parameter"), this gets a genuine accuracy pass, not just a
"no real product named" check. One issue was caught (row 8) and corrected
in `beat_sheet.json` before this file was finalized.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00 | "One single number controls that [getting different answers to the same question]." | ✓ PASS — reasonable hook framing | Temperature is the single most commonly-exposed lever for output variability in nearly every major provider's API (OpenAI, Anthropic, Google, etc.). It is not literally the *only* source of variation — top-p/top-k truncation and random seed also affect it — but the script never claims it's the only one; this is a fair simplification for a hook line | — |
| 2 | B01 | "Temperature is a real, technical parameter — not marketing language." | ✓ PASS | Accurate. "Temperature" is standard, well-established terminology across the field, borrowed directly from statistical mechanics (Boltzmann distribution), used in every major LLM provider's API documentation with the same meaning | — |
| 3 | B01 | "Every time a model generates text, it's actually choosing from a list of possible next words, each with its own probability." | ✓ PASS — accurate simplification | Correct mechanism: at each generation step the model outputs a probability distribution (via softmax over logits) across its entire vocabulary (subword tokens, not always whole "words," but "words" is the right level of abstraction for a general audience). "List... with its own probability" is an accurate plain-language description of that distribution | — |
| 4 | B01 | "Temperature controls how strictly it sticks to the top choice. At a low temperature, the model almost always picks the single most likely word... At a high temperature, it will sometimes reach for a less obvious word further down that list." | ✓ PASS — accurate core mechanism, correctly simplified | Technically precise version: temperature rescales the logits before the softmax step. Low temperature sharpens the resulting distribution toward the highest-probability token (as temperature→0 this approaches greedy/deterministic selection); high temperature flattens the distribution, raising the relative probability of lower-ranked tokens being sampled. The script's plain-language description ("picks the top choice" vs. "reaches further down the list") is a faithful, non-misleading translation of that mechanism for a general audience — it doesn't oversimplify into something false | — |
| 5 | B03 | "Factual answers, customer support, anything high-stakes" → low temperature; "you want the same question to get the same correct answer every time" | ✓ PASS — matches standard, documented guidance | This is the consistent, explicit recommendation across provider documentation and prompt-engineering guides: low/near-zero temperature for deterministic, factual, or compliance-sensitive tasks, because it minimizes output variance for a given input | — |
| 6 | B04 | "Brainstorming, creative writing, idea generation" → high temperature; identical output every time "would feel broken — not reliable" | ✓ PASS — matches standard, documented guidance | Equally standard, well-documented guidance in the opposite direction: higher temperature for creative/generative tasks where variety across repeated calls is the desired behavior, not a defect | — |
| 7 | B05 | "Leaving the default temperature... without testing it against the real task" causes either an inconsistent hot support bot or a repetitive cold creative tool | ✓ PASS — sound product-design reasoning, not a claim needing an external source | This is the reel's own design argument, not a technical claim about model internals — and it follows directly and correctly from rows 4–6: if the default wasn't chosen for the task, it will land wrong in one direction or the other | — |
| 8 | B06 | "...letting the user adjust it themselves, in plain language, not as a raw number between zero and two." | ✓ FIXED — vendor-specific range had been stated as if universal | The 0–2 range is specific to some providers (e.g., OpenAI's API) but is NOT universal: Anthropic's own Claude API uses a 0–1 range, and other providers vary. Stating "between zero and two" as if it's the general API convention was a factual overstatement — this script deliberately avoids naming any vendor, so it shouldn't imply a vendor-specific detail either. **Fix applied**: reworded to "in plain language — not an unlabeled number," describing the shape of the problem without committing to any numeric range | Applied to `beat_sheet.json` B06 (`narration_text`, `lines`, `shot.show`) |
| 9 | B07 | "What Temperature Actually Does to Your Product's UX." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Row 8's vendor-specific numeric range was removed from the script
(see beat_sheet.json B06) before this file was finalized.

## Terminology note (not a correction, for reference)

Temperature is the most commonly discussed and exposed sampling parameter,
but it has siblings — top-p (nucleus) and top-k truncation — which also
shape output variety and are sometimes combined with temperature in a
single API call. The script never claims temperature is the *only* lever,
so this isn't an error; noted here only so it isn't mistaken for an
oversight if a technically-literate viewer asks "what about top-p?" in
comments.
