# FACTCHECK — Evaluating With No Human Labels (Donor-Assistant Ep. 9)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Golden sets are synthetic; one model writes, another grades 2/1/0 | DECISIONS.md D22b; golden/GOLDEN_SPEC.md | "question writer = OpenAI gpt-oss-120b ... judge = Llama 3.3 70B"; GOLDEN_SPEC "pooled labels, 2 / 1 / 0" |
| No human hand-labeled anything | DECISIONS.md D25; PANEL_NOTES.md line 7 | "Ameya does not hand-label"; "it is not human validation" |
| Cross-family agreement stands in for a human | DECISIONS.md D25 | "an independent check by two different families is the best available without a human" |
| Writer gpt-oss-120b, judge Llama 3.3 70B, fallback Mistral | DECISIONS.md D22b | "writer = OpenAI gpt-oss-120b ... judge = Llama 3.3 70B ... fallback judge = Mistral Pixtral Large" |
| 3 different families, no self-preference, no embedding vendor | DECISIONS.md D22b | "writer, judge and fallback are three different families ... none is an embedding vendor" |
| 100 pairs, stratified by the judge's own grade | DECISIONS.md D25 | "The 100-pair sample (stratified by Llama's grade)" |
| Quadratic-weighted kappa Llama vs Claude 0.70 (68% exact) | DECISIONS.md D25; reports/step3_agreement.md | "Llama vs Claude 0.70 (exact agreement 68%)" |
| Llama vs Mistral 0.80 (78% exact) | DECISIONS.md D25 | "Llama vs Mistral 0.80 (78%)" |
| Claude vs Mistral 0.75 | DECISIONS.md D25 | "Claude vs Mistral 0.75" |
| All clear the 0.6 bar; Llama's 8,369 labels stand | DECISIONS.md D25 | "Both pass 0.6, so Llama's 8,369 labels stand" |
| 8,369 judged pairs (judge cost $0.57, 0 unparseable) | DECISIONS.md D22b | "judge $0.57 (927 calls, 8,369 pairs, 0 unparseable)" |
| 7 question types (find-by-meaning, find+filters, name-lookup, fact, compare, explain, trick/refusal) | golden/GOLDEN_SPEC.md | types 1-7 table |
| nDCG@5 primary, fixed K, paired-bootstrap rule, ties to cheaper/faster | DECISIONS.md D24; D29; PANEL_NOTES.md line 8 | "paired-bootstrap 95% CI ... above 0 ... If the CI includes 0, it is a tie and the cheaper or faster arm wins" |
| "Inter-annotator agreement between models, not human validation" | DECISIONS.md D25; PANEL_NOTES.md line 7 | "inter-annotator agreement between models, not human validation" |
| Next step: human labels on the same 100 pairs | DECISIONS.md D25; PANEL_NOTES.md line 20 | "What would change my mind"; "human labels for 100 pairs" |

## Honesty guards applied
- No "trained model" claim (shipped path has none; this is an eval-methodology episode).
- The core caveat is stated on screen and in narration: model agreement is NOT human validation (D25).
- Kappa values quoted verbatim from D25 / reports/step3_agreement.md.

## Could NOT confirm / adjusted
- The source brief described the golden sets as "synthetic-but-hand-checked." The repo does NOT support "hand-checked": D25 states "Ameya does not hand-label," and GOLDEN_SPEC.md line 20 says the paraphrase style is "checked by code." Narration therefore says "synthetic" and "no human hand-labeled anything," not "hand-checked."
