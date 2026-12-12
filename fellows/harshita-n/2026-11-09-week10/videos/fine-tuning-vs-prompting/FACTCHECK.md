# FACTCHECK — fine-tuning-vs-prompting

Status: **GATE F — PASS.** Like the channel's other recent technical
reels, this one makes real claims about how prompting and fine-tuning work
— this gets a genuine accuracy pass, not just a "no real product named"
check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Prompting means giving the model instructions each time you use it — fresh, every single call... The model's underlying behavior never actually changes." | ✓ PASS — accurate core mechanism | Standard, well-established fact: prompting (in-context instruction, including few-shot prompting) does not alter a model's weights at all. Each call is independent; nothing about the model's parameters is modified between calls, regardless of how many times or how similarly it's prompted | — |
| 2 | B02 | "Fine-tuning... training the model further on your own examples, so that the behavior you want gets baked directly into the model itself... The model's actual weights change." | ✓ PASS — accurate core mechanism | Standard, correct definition: fine-tuning is a further training process (full fine-tuning or parameter-efficient variants like LoRA) that updates the model's weights using a custom dataset, producing a model whose behavior differs from the base model going forward, without requiring the instruction to be restated at inference time | — |
| 3 | B03 | "Prompting is fast and cheap to change... Fine-tuning takes real time and real resources upfront... but once it's genuinely done, it can run faster and more consistently than re-explaining the same thing in every single prompt." | ✓ PASS — accurate, well-established tradeoff | Accurate: editing a prompt requires no training step and can be deployed immediately, while fine-tuning requires data preparation, a training run, and evaluation before use — a real upfront cost in time and compute. The "faster and more consistent" benefit after fine-tuning is also accurate: a fine-tuned model doesn't need a long, repeated instruction prefix processed on every call, which can reduce per-request latency and token cost, and behavior tends to be more consistent since it's no longer dependent on getting prompt wording exactly right each time | — |
| 4 | B04 | "A prompt can be rewritten in seconds... A fine-tuned model doesn't work that way... Changing that behavior later... means retraining, start to finish, all over again." | ✓ PASS — accurate, well-established tradeoff | Accurate: there's no way to "patch" a fine-tuned model's learned behavior without another training run (full retraining or additional fine-tuning on new data) — editing a prompt has no equivalent low-cost analog once behavior is baked into weights. This is the standard, well-documented flexibility cost of fine-tuning discussed throughout ML/MLOps practice | — |
| 5 | B05 | "A fast-moving product... should almost always lean on prompting... A stable, high-volume, narrow task... might actually benefit from fine-tuning, for the consistency and the real cost savings once you're running it at serious scale." | ✓ PASS — sound, standard product guidance | This matches widely-given, standard practical guidance in the field (including most major providers' own documentation on when to choose fine-tuning over prompting): prompting is generally recommended as the default and first approach, with fine-tuning reserved for narrow, stable, high-volume tasks where the upfront investment pays off at scale. Correctly hedged with "might" / "almost always" rather than presenting either as a universal rule | — |
| 6 | B06 | "One of these is a conversation you have every single time. The other is a lesson that sticks for good." | ✓ PASS — the reel's thesis, directly supported by rows 1-5 | A fair, accurate metaphor for the preceding technical facts — doesn't overstate either approach as strictly better | — |
| 7 | B07 | "Fine-Tuning vs. Prompting: Why the Choice Changes Your Whole Product." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of prompting and fine-tuning (consistent across the ML
literature and every major model provider's own documentation on model
adaptation methods). No specific product, vendor, numeric cost, or
benchmark figure is named anywhere in the script, so there's nothing that
could go stale or require per-vendor verification.

## Terminology note (not a correction, for reference)

The script doesn't distinguish full fine-tuning from parameter-efficient
fine-tuning methods (e.g., LoRA), nor does it mention other adaptation
approaches like RAG (covered in this channel's own separate
`rag-honest-answers` reel) or few-shot prompting as a hybrid middle ground.
This is a deliberate scope choice for a ~3-minute general-audience
explainer contrasting the two most commonly discussed approaches — not an
omission that makes the core claims inaccurate.
