# FACTCHECK — week-2026-11-23

**Reel:** Week of Nov 23: Ready for Review (1:56)
**Subject:** whole-paper review of *Machine Learning for Surface-Enhanced Raman Spectroscopy: From Preprocessing to Deployment* and its conversion from Google Docs to a LaTeX/Overleaf submission draft for Prof. Brown.
**Checked:** 2026-12-10. Every narrated or on-screen factual claim is listed below.

## Sources

| ID | Source | Status |
|----|--------|--------|
| S1 | Initial draft PDF (author) — PDF producer: Google Docs renderer; citations as [U-xx] codes | internal; inspected |
| S2 | Final draft PDF (author) — built with pdfTeX + hyperref; 61 numbered references; Tables 1–3; title page; abstract and keywords | internal; inspected |
| S3 | Author's whole-paper change log (accuracy / consistency / readability / completeness) | internal |
| S4 | Russo, S., Disch, A., Blumensaat, F., & Villez, K. (2020). arXiv:2002.03843 | checked in week-2026-11-02 |
| S5 | Collins, G. S., Ogundimu, E. O., & Altman, D. G. (2016). Sample size considerations for the external validation of a multivariable prognostic model. *Stat. Med.* 35, 214–226 | as cited in S2 §3.4 |

## Claims

| Beat | Claim (as narrated / shown) | Source | Verdict |
|------|-----------------------------|--------|---------|
| B00 | Whole paper reviewed; citations checked; tiers applied evenly; moved from Google Docs to Overleaf | S1, S2, S3 | ✓ (S1 producer = Google Docs renderer; S2 = pdfTeX) |
| B01 | Core argument unchanged: validation, not algorithms, is the bottleneck | S2 abstract and §6; S3 | ✓ |
| B02 | Four reasons: accuracy, consistency, readability, completeness | S3 | ✓ |
| B03 | [U-51] cited as Hajikhani et al.; actually Hegde et al. | S3 (author's reference audit) | ✓ per author's audit; not independently re-checked here |
| B03 | [U-23] used as a PCA-LDA example; actually an SVM study | S3 | ✓ per author's audit |
| B03 | Ho et al. used as a SERS example; conventional Raman | S3; Ho et al. 2019 (*Nat. Commun.*) is a Raman study of bacterial isolates | ✓ |
| B03 | Russo et al.: expert-missed anomalies were the authors' hypothesis | S4 ("The hypothesis is that most of these anomalies were not initially identified by the domain expert") | ✓ |
| B04 | Tier 2 ≥ 100, Tier 1 ≥ 200 independent samples per class | S2 §3.4, adapted from S5 (minimum 100, ideally ≥ 200 outcome events) | ✓ — S2 states the adaptation explicitly |
| B04 | 66,000-spectrum study (Huang et al.) → Tier 3; mostly augmented | S2 §3.4 | ✓ |
| B04 | Dong et al. approaches Tier 2 | S2 §3.4 (external cohort only 58 healthy controls; headline on internal test set) | ✓ |
| B04 | Of studies tabulated, one approaches Tier 2, none meets Tier 1 | S2 abstract | ✓ |
| B05 | 61 numbered ACS references, title page, numbered sections, three tables, linked cross-references | S2 (reference list ends at [61]; Tables 1–3; hyperref) | ✓ |
| B05 | This version goes to Prof. Brown | author | ✓ author statement |
| B02–B05 | Cards, pages, pyramid, bars | — | **Schematic** |
| B06 | Six verdict lines | S2, S3 | ✓ |
| B07 | Viewer prompt | — | no factual claim |

## Outstanding — paper, not video

1. §5.1 (Xi et al.) in S2 still reads "over 72 hours of continuous flow-through testing … within commonly accepted field-sensor tolerance … 24-hour field deployments at riverside sites." Suggested: "In a 72-hour laboratory flow-through test, the SERS channel's peak intensities changed by less than 1.6%, within the ISO 15839 standard for online water analysers, and the system operated stably through a 24-hour field deployment on the River Cherwell, UK."

Resolved since earlier reels: §2.7 now exists; the deep-learning "distribution shift" statement is now sourced (Sineesh & Kamsali); Russo et al. now framed as a hypothesis.

## Disclosure

Narration is synthetic (Kokoro TTS, voice `am_liam`), presented as "Liam, in for Kumar Karthik." Scripts, scenes, and this check were AI-assisted (Claude) and reviewed by the author.
