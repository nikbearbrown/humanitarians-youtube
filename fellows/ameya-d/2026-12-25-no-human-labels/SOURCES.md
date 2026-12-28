# SOURCES — Evaluating With No Human Labels (Donor-Assistant Ep. 9)

Primary (repo: donor-assistant):
- DECISIONS.md — D22b (gpt-oss writer / Llama judge / Mistral fallback, 3 families), D24 (decision rule for every A/B), D25 (no human labels; cross-family kappa 0.70/0.80/0.75; 8,369 labels stand), D29 (metric depth, fixed K).
- PANEL_NOTES.md — line 7 (golden set: "it is not human validation"; kappa 0.70 and 0.80), line 8 (nDCG@5 primary, fixed K), line 20 (next: human labels for 100 pairs).
- golden/GOLDEN_SPEC.md — the 7 question types, ground truth and metric per type; 2/1/0 pooled labels.
- reports/step3_agreement.md — the agreement report referenced by D25.
- golden/agreement.py — the kappa computation.

External:
- None. All figures are repo-measured.

No external numbers introduced. No "trained model" claim.
