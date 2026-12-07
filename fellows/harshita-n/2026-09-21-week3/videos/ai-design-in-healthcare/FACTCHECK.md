# FACTCHECK — ai-design-in-healthcare

Status: **GATE F — PASS.** This reel makes REAL regulatory claims (FDA
oversight of AI/ML-based Software as a Medical Device), unlike this
toolkit's usual lightweight "no named claims" pass — every regulatory
claim below was verified via live web search on 2026-10-01 before the
beat sheet was finalized. No specific device, company, or incident is
named; the claims are about the regulatory SYSTEM, not any single
product's clearance history, so there is no risk of misattributing a
real company's story.

Editorial note: per the audience's no-jargon constraint, the SPOKEN
narration never says "510(k)," "De Novo," "PMA," or "GMLP" — it just
says "a real FDA review process" and "FDA's own guidance." Those terms
and the specific sourcing live here instead.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00 | "Most AI product design advice assumes a calm user... Healthcare breaks that assumption. The user might be a clinician mid-shift, mid-emergency..." | ✓ PASS, low risk | General category framing, not a specific factual claim — no company, product, or statistic. Self-evidently true at the category level (clinical environments like EDs are widely documented as high-interruption, high-cognitive-load settings) | None needed |
| 2 | B01 | "Many of these tools are legally considered medical devices... before a clinician ever sees them, they often have to clear a real FDA review process." | ✓ PASS | Accurate at the level of generality spoken. The FDA regulates qualifying AI/ML-based clinical software under its existing medical-device framework (Software as a Medical Device, SaMD); such devices generally require a premarket authorization step — 510(k) clearance, De Novo classification, or Premarket Approval (PMA) — before US marketing. Across the AI/ML SaMD population authorized through 2023, 510(k) accounted for ~96.7%, De Novo ~2.9%, and PMA ~0.4% (2024's cohort alone: ~94.6% via 510(k), ~5.4% via De Novo, 0% PMA) — i.e. "a real FDA review process" is the norm, not the exception, which is the only claim actually spoken on screen | None needed. If ever revised to name a specific pathway (e.g. "510(k)") on screen, that number should be re-checked against FDA's then-current public AI/ML device list, which updates regularly |
| 3 | B02 | "The user isn't always the patient... a clinician mid-shift, or mid-emergency, glancing at a screen between a dozen other things." | N/A — general workplace-reality framing, not a factual claim requiring a citation | Standard, widely-documented characterization of clinical work environments (high interruption rate, competing demands); not a claim about any specific statistic, study, or product | — |
| 4 | B03 | "A doctor can't act on a suggestion they can't justify... the FDA's own guidance on AI in medical devices calls for these systems to be transparent about how they work, not just what they output." | ✓ PASS | The FDA, jointly with Health Canada and the UK's MHRA, published 10 Guiding Principles for Good Machine Learning Practice (GMLP) in 2021, one of which requires that "users are provided clear, essential information" about a device's logic, training data, and performance; the same three agencies later published a dedicated follow-up, "Transparency for Machine Learning-Enabled Medical Devices," defining transparency as how clearly a device's relevant information is communicated to clinicians/patients/caregivers. FDA's more recent (2025) guidance, "Artificial Intelligence-Enabled Device Software Functions," continues this emphasis, recommending device-description and model-card-style documentation. This is real, current regulatory backing for "explainability/transparency is an expectation, not a nice-to-have" — the spoken line doesn't claim every single device must show step-by-step reasoning to a clinician in the UI, which is a reasonable and accurate level of claim | None needed |
| 5 | B04 | "Errors aren't measured in churn... measured in harm... the bar isn't better than before, it's safe enough to bet someone's life on." | N/A — rhetorical/editorial framing, not a new factual claim | Restates the reel's own argument in plainer terms; introduces no specific statistic or study claim | — |
| 6 | B05 | "Healthcare AI design isn't scaled-up consumer design... designing for a regulator, a clinician, and a patient at once." | N/A — rhetorical synthesis | Restates rows 1-4's framing; no new factual content | — |
| 7 | B06 | "Why AI product design is different in healthcare. Because in this field, the rules were never optional." | N/A — tagline / title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every regulatory claim actually spoken on screen (rows 2 and 4) is
backed by current, citable sources below; the editorial/framing rows (1,
3, 5-7) make no checkable factual assertion.

## Sources

- [FDA — Artificial Intelligence-Enabled Medical Devices](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-software-medical-device) — FDA's own official page; source for the regulatory framework and the running count of authorized AI-enabled devices (passed 1,600 as of September 2026)
- [Lancet Digital Health — "FDA-cleared artificial intelligence and machine learning-based medical devices and their 510(k) predicate networks"](https://www.thelancet.com/journals/landig/article/PIIS2589-7500(23)00126-7/fulltext) — peer-reviewed source for the cumulative pathway breakdown (~96.7% 510(k) / ~2.9% De Novo / ~0.4% PMA through 2023)
- [PMC — "Machine Learning-Enabled Medical Devices Authorized by the US FDA in 2024: Regulatory Characteristics, Predicate Lineage, and Transparency Reporting"](https://pmc.ncbi.nlm.nih.gov/articles/PMC12730494/) — peer-reviewed source for the 2024-specific cohort breakdown (~94.6% 510(k) / ~5.4% De Novo / 0% PMA that year) and predicate-lineage/transparency-reporting findings
- [MedTech Dive — "FDA creates transparency principles for AI in medical devices"](https://www.medtechdive.com/news/fda-transparency-principles-machine-learning-enabled-medical-de/718961/) — summary of the joint FDA/Health Canada/MHRA transparency guiding principles
- [Wilson Sonsini — "FDA and Other Agencies Jointly Publish Machine Learning Transparency Guiding Principles for Medical Devices"](https://www.wsgr.com/en/insights/fda-and-other-agencies-jointly-publish-machine-learning-transparency-guiding-principles-for-medical-devices.html) — law-firm summary confirming the 2021 GMLP 10 guiding principles and the transparency-specific follow-up document, including the "users are provided clear, essential information" principle
- [FDA — "Artificial Intelligence-Enabled Device Software Functions" guidance](https://www.fda.gov/media/184856/download) — FDA's own more recent guidance document continuing the transparency/explainability emphasis cited in row 4

## Editorial framing (labeled, no verification needed)

No specific device, manufacturer, or clinical incident is named anywhere
in this script — every regulatory claim is about FDA's process in
general, which is what the sourcing above verifies. No verbatim quotes
are used from any source; all regulatory descriptions are paraphrased.
