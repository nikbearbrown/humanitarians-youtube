# FACTCHECK — high-stakes-ai-rules

Status: **GATE F — PASS.** Original opinion/principles piece. No named
products, no companies, no screenshots, no statistic presented as a measured
real-world number. The checkable surface is small: four design-principle
claims (standard UX/safety-design doctrine, not novel factual assertions)
and one illustrative number that needs to read as illustrative, not cited.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00 | "a wrong suggestion in a shopping app is just annoying. A wrong suggestion in a medical app can actually hurt someone." | ✓ PASS, low risk | Generic category comparison, no named apps/companies. Self-evidently true at the category level (a shopping recommendation error has a very different ceiling of harm than a medical dosage/triage error) — not a claim about any specific product's error rate or behavior | None needed |
| 2 | B01 | "Design for the worst case, not the average case." | ✓ PASS (established risk-design doctrine) | Standard safety/risk-engineering and HCI principle: systems with asymmetric failure cost are designed around tail-risk scenarios, not typical-case performance (same logic behind aviation and medical-device design-for-failure practice). A design-principle claim, not a measurement | None needed |
| 3 | B02 | "Confidence must never outpace accuracy... If the model is only seventy percent sure, the interface shouldn't sound like it's certain." | ✓ PASS — "seventy percent" is an illustrative number, not a cited statistic | "Seventy percent" names no real model, study, or product and isn't presented as a measured figure — it's a chosen round number to make the principle concrete, same illustrative-number pattern as "three seconds" in latency-is-design. The underlying principle (stated confidence should track real model confidence/calibration) is established ML-UX doctrine (model calibration, uncertainty communication) | None needed. If ever reworded to cite a *specific* model's real confidence score, that number would need its own verification |
| 4 | B03 | "Always leave a human override. There must be a clear, fast way for a person to stop or correct it." | ✓ PASS (established human-in-the-loop doctrine) | Matches standard human-in-the-loop / human-on-the-loop safety design practice (also this toolkit's own human-in-the-loop reel, which cites real examples of the pattern). A design-principle claim, not a factual assertion about any specific system | None needed |
| 5 | B04 | "A wrong answer that looks confident and clean is worse than one that obviously looks off — because the obvious one actually gets checked." | ✓ PASS (editorial judgment, clearly an opinion) | A design-judgment claim (silent/plausible failures are harder to catch than visible ones), standard framing in error-design and automation-surprise literature. Phrased as the reel's own argument, not attributed to a study or source | None needed |
| 6 | B05 | "In low-stakes AI, a mistake is a bad experience. In high-stakes AI, a mistake is the whole job." | N/A — rhetorical synthesis, not a new claim | Restates the reel's own framing (rows 1-5) in plainer terms; introduces no new factual content | — |
| 7 | B06 | "The rules change when AI getting it wrong can hurt someone." | N/A — tagline / title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every row is either a generic/illustrative example with no real-product
risk, or an established design-principle claim the reel presents as its own
argument rather than as a cited finding. No number in the script is presented
as a measured real-world statistic.

## Editorial framing (labeled, no verification needed)

"Shopping app" / "medical app" (B00) are category-level illustrative
examples — no company, product, or screenshot named or implied. "Seventy
percent" (B02) is a chosen illustrative number, not a cited model-confidence
figure. No verbatim quotes are used from any real source.
