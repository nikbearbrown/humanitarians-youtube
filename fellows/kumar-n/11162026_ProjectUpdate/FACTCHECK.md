# FACTCHECK — week-2026-11-16

**Reel:** Week of Nov 16: The Conclusion (1:40)
**Subject:** weekly update on §6 "Conclusion" in *Machine Learning for Surface-Enhanced Raman Spectroscopy: From Preprocessing to Deployment* (Paper 2 of 3, draft).
**Checked:** 2026-12-10. Every narrated or on-screen factual claim is listed below. No change log was supplied; changes were inferred from the two drafts and approved by the author.

## Sources

| ID | Source | Status |
|----|--------|--------|
| S1 | Original §6 draft (author) | internal |
| S2 | Revised §6 (author) | internal |
| S3 | Revised Paper 2 body: §2.5–2.6, §3.3–3.4, §4.2, §4.5–4.6, §5.1–5.3 (as checked in earlier reels in this series) | internal; underlying sources checked in prior FACTCHECKs |

## Claims

| Beat | Claim (as narrated / shown) | Source | Verdict |
|------|-----------------------------|--------|---------|
| B00 | Old conclusion listed two gaps; new one asks a sharper question and answers it | S1, S2 | ✓ |
| B01 | The obstacle is the evidence, not the choice of algorithm | S2 ¶1 | ✓ as the paper's thesis |
| B02 | §3: classical methods stay competitive at typical sample sizes | S2 ¶1; S3 §3 | ✓ |
| B02 | §4: controlled benchmarks show no general advantage for transformers | S2 ¶1; S3 §4.2 (Sineesh & Kamsali 2026, general Raman, not SERS) | ✓ — the benchmark is on general Raman data, as S2 ¶3 itself notes |
| B02 | §5: monitoring demonstrated only over short timescales, in multi-modal systems | S2 ¶1; S3 §5.1–5.3 (Xi et al. 2025: 72 h lab, 24 h river) | ✓ |
| B02 | Most studies Tier 3; none in this review met Tier 1 | S2 ¶1; S3 §3.4 (scoped to the review's search) | ✓ — "in this review" keeps the scope |
| B02 | High accuracies show promise, not deployment readiness | S2 ¶1 | ✓ |
| B03 | Six practices: preprocessing fit on training data only; split by sample; hold out a substrate batch and instrument; report preprocessing parameters; compare against a tuned classical baseline; state the validation tier | S2 ¶2 | ✓ (paraphrased) |
| B03 | Most need no new methods | S2 ¶2 | ✓ |
| B04 | Independent substrate batches, extended collection, independent reference measurements, documented conditions are routine lab work and what Tier 2/1 require | S2 ¶4; S3 §3.4 tier definitions | ✓ |
| B02–B04 | Balance and pyramids | — | **Schematic** |
| B05 | Six verdict lines | S2 | ✓ |
| B06 | Viewer prompt | — | no factual claim |

## Outstanding — paper, not video

1. §6 ¶1 says deep learning offers advantages "mainly on large datasets and under genuine distribution shift." This conflicts with §4.6, which reports that models repeatedly perform poorly when site, instrument, or substrate change. Suggest removing "and under genuine distribution shift." Not stated in the video.
2. §6 ¶2 cites "Section 2.7"; the draft checked ends §2 at 2.6. Confirm the cross-reference (likely §2.6 and §3.4).
3. Remove the stray "27" (page number) in ¶1, and add the missing final period.

## Disclosure

Narration is synthetic (Kokoro TTS, voice `am_liam`), presented as "Liam, in for Kumar Karthik." Scripts, scenes, and this check were AI-assisted (Claude) and reviewed by the author.
