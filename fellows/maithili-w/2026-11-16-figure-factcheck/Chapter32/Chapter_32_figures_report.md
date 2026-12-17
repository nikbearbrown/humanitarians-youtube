# Chapter 32 — Figures Fact-Check Report

**Inputs:** `Chapter_32_figures_inventory.md` (captions and consistency findings) and `Chapter_32_figures_blind_descriptions.md` (descriptions made without seeing the captions). Neither file was edited.
**Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, and PubMed review articles. Before citing a PubMed article, its PubMed publication type was checked for "Review".
**Date of checks:** 2026-11-19 to 2026-11-22

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| **32.2.1** — PET Scan: Astrocytoma (Grade 1) (`32-1-1.jpg`) | **Needs review** | The caption says glucose PET allows diagnosis "without surgical biopsy". Allowed sources say tissue is required for diagnosis, so this is **Contradicted**. The idea that benign tumors "lack the Warburg Effect" and so look cold is over-general: sources say grade 1 pilocytic astrocytomas often take up a lot of FDG. The patient details (age 17, epilepsy, grade 1) and the "NCI" source line could not be checked because NCI Visuals Online could not be reached. The description also reports visual problems: uneven scale steps, an incomplete unit ("MG / GLU"), no orientation markers, stray pixels, and the image looks like a photo of a screen. | NCI Dictionary: [astrocytoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/astrocytoma), [pet-scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pet-scan), [benign](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/benign), [biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/biopsy); [Adult CNS Tumors Treatment PDQ (HP)](https://www.cancer.gov/types/brain/hp/adult-brain-treatment-pdq); PMID 36809318; PMID 27106405; PMID 27659825; PMID 39436434 |
| **32.2.2** — The Stupp Protocol for Newly Diagnosed Glioblastoma (`32-2-5.png`) | **Needs review** | All caption claims are Supported, but "typically six to twelve cycles" is only Supported (simplified): the standard in the sources is six cycles. The image adds problems the caption doesn't have. It shows concurrent temozolomide as an **IV bag**, but the sources say it is given **orally**, and the IV line doesn't connect to the patient. The survival box ("5-year survival increasing from 1.9% to 9.8%") gives no comparison or source, and the brace makes it look like the result of all three steps, when it actually compares RT + TMZ with RT alone. The caption gives median survival while the figure gives 5-year survival; these differ but don't conflict. The figure has no `Source:` line. | NCI Dictionary: [temozolomide](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/temozolomide), [glioblastoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/glioblastoma), [debulking](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/debulking), [fractionation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/fractionation); [Adult CNS Tumors Treatment PDQ (HP)](https://www.cancer.gov/types/brain/hp/adult-brain-treatment-pdq); PMID 36809318; PMID 24325790; PMID 21892310; PMID 30018514; PMID 39057168 |

---

## Source key

PubMed publication types were checked with NCBI E-utilities `esummary`. Full text was read from PubMed Central.

| Short name | Citation | PubMed type | Full text used |
|---|---|---|---|
| **PDQ-HP** | NCI, *Adult Central Nervous System Tumors Treatment (PDQ®) – Health Professional Version*, cancer.gov, page "Updated: March 28, 2025". https://www.cancer.gov/types/brain/hp/adult-brain-treatment-pdq | (cancer.gov) | Yes |
| **JAMA 2023** | Glioblastoma and Other Primary Brain Malignancies in Adults: A Review. *JAMA* 2023. **PMID 36809318** (PMC11445779) | Journal Article; Review | Yes |
| **CJC 2014** | Radiation and concomitant chemotherapy for patients with glioblastoma multiforme. *Chin J Cancer* 2014. **PMID 24325790** (PMC3905087) | Journal Article; Review | Yes |
| **CMO 2008** | Radiotherapy Plus Concomitant and Adjuvant Temozolomide for Glioblastoma—A Critical Review. *Clin Med Oncol* 2008. **PMID 21892310** (PMC3161656) | Review (PMC article-type "review-article") | Yes |
| **RadOncol 2018** | Radiotherapy of Glioblastoma 15 Years after the Landmark Stupp's Trial. *Radiol Oncol* 2018. **PMID 30018514** (PMC6043880) | Review (PMC article-type "review-article"; text calls itself "This educational review") | Yes |
| **CurrOncol 2024** | Temozolomide (TMZ) in the Treatment of Glioblastoma Multiforme—A Literature Review and Clinical Outcomes. *Curr Oncol* 2024. **PMID 39057168** (PMC11275351) | Journal Article; Review | Yes |
| **RANO 2016** | RANO working group and EANO recommendations for the clinical use of PET imaging in gliomas. *Neuro-Oncology* 2016. **PMID 27106405** (PMC4999003) | Journal Article; Review | Yes, via the PMC web page (the PMC XML had no body) |
| **ChNS 2016** | PET and SPECT studies in children with hemispheric low-grade gliomas. *Child's Nerv Syst* 2016. **PMID 27659825** (PMC5120676) | Journal Article; Review | Yes |
| **DiscOnc 2024** | Metabolism: an important player in glioma survival and development. *Discover Oncology* 2024. **PMID 39436434** (PMC11496451) | Journal Article; Review | Yes |

Excluded although fetched: **PMID 30519867** (Joint EANM/EANO/RANO practice guidelines/SNMMI procedure standards, 2018). PubMed lists it only as "Journal Article", not Review, so it was not used for any verdict. PMID 31068075 had no PMC body text, so it was not used.

---

## Figure 32.2.1 — PET Scan: Astrocytoma (Grade 1)

**File:** `public/images/32-1-1.jpg` · **Location:** `2_Glioblastoma_Multiforme.mdx` lines 9–13, under 32.2.1 Epidemiology and Risk Factors · **Source line:** "Source: NIH National Cancer Institute"

### A. Caption vs. blind description (by claim)

| # | Caption claim | In description? | Notes |
|---|---|---|---|
| 1 | The image is a PET scan | **Shown** | Description: a false-color cross-sectional scan of the head seen from above, with a color scale headed "MG / GLU". The image doesn't say "PET", but a glucose-unit scale fits a glucose PET scan. |
| 2 | Patient is a 17-year-old girl with epilepsy | **Not shown** | The image has no patient data. It has only a date (4/11/85), scan/slice numbers, and "92 MM". |
| 3 | Tumor is a grade 1 astrocytoma | **Not shown** | No diagnosis or label appears in the image. |
| 4 | Tumor appears as a blue/cold spot (low glucose metabolism) | **Shown** | Description: a "large blue/dark-blue region" on image right, "much bigger than any other low-value area", with no matching region on the left. The scale maps blue to low values. Nothing in the image labels this region as the tumor. |
| 5 | Normal brain is bright yellow/orange (high glucose metabolism) | **Shown (approximately)** | Description: the rest of the brain is "mostly yellow and green, with scattered orange and red spots". So the background is more yellow-green than "bright yellow/orange". This is a small difference, not a conflict. |
| 6 | Benign tumors lack the Warburg effect; they stand out more clearly on glucose PET, allowing diagnosis without biopsy | **Not shown** | This is explanation, not something visible. |
| 7 | Higher-grade tumors may blend into the brain's high glucose background; MRI with contrast or amino acid PET needed | **Not shown** | This is explanation, not something visible. |
| 8 | Source: NIH National Cancer Institute | **Not shown** | No credit appears in the image. |

**Classification: Match.** The visual claims (claims 1, 4 and 5) agree with the description. The other claims can't be seen in the image but don't conflict with it.

### B. Fact-check of caption claims

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| 1 | The image is a glucose PET scan that shows glucose metabolism | **Supported** | NCI Dictionary, [/def/pet-scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pet-scan) | "A procedure in which a small amount of radioactive glucose (sugar) is injected into a vein, and a scanner is used to make detailed, computerized pictures of areas inside the body where the glucose is taken up." |
| 2 | Patient is a 17-year-old girl with epilepsy | **Not found** | — | The likely original record, NCI Visuals Online image 1754, could not be reached (DNS failure; see Method limits). No other allowed source has this patient's details. A search-engine summary described the record, but search summaries are not evidence. |
| 3 | The tumor is a grade 1 astrocytoma | **Not found** | — | Same reason as claim 2. The terms themselves are supported: NCI Dictionary [/def/astrocytoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/astrocytoma): "Astrocytomas may be benign (not cancer) or malignant (cancer). They are grouped based on their grade…" |
| 4 | Grade 1 astrocytoma is "benign" (implied by "Because benign tumors…") | **Supported (simplified)** | NCI Dictionary [/def/astrocytoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/astrocytoma); [/def/benign](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/benign) | "Low-grade astrocytomas, such as pilocytic astrocytomas, tend to grow slowly and are more common in children." / "Not cancer. Benign tumors may grow larger but do not spread to other parts of the body." The dictionary says astrocytomas "may be" benign; it does not equate grade 1 with benign. |
| 5 | The tumor appears as a blue/cold spot, meaning low glucose metabolism | **Supported (simplified)** | RANO 2016, PMID 27106405 | WHO grade II gliomas "often appear as a hypometabolic lesion, particularly when compared with the uptake in the cortex" and "are usually negative on 18FDG PET". The source covers grade II gliomas; it says nothing about grade 1. That this particular blue region is the tumor could not be checked (see claims 2–3). |
| 6 | Normal brain shows high glucose metabolism | **Supported** | RANO 2016, PMID 27106405 | FDG grading is hampered by "physiologically increased glucose uptake of cortical and subcortical (basal ganglia, thalamus) structures in brain"; "high uptake in normal brain cortex". |
| 7 | Malignant tumors show the Warburg effect | **Supported (simplified)** | DiscOnc 2024, PMID 39436434; NCI Dictionary [/def/pet-scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pet-scan) | "tumor cells commonly resort to two main metabolic pathways: oxidative phosphorylation and aerobic glycolysis (the Warburg effect)"; "Because cancer cells often take up more glucose than normal cells…" |
| 8 | Benign tumors **lack** the Warburg effect, so they look cold on glucose PET | **Supported (simplified), with an important exception** | DiscOnc 2024, PMID 39436434; ChNS 2016, PMID 27659825 | "Low-grade gliomas (LGGs) show a milder metabolic phenotype compared to high-grade gliomas … relying more on oxidative phosphorylation than on aerobic glycolysis". Against the claim, ChNS 2016 says: "several low-grade tumor types (such as pilocytic astrocytomas) can present with unusually high glucose metabolic rates, thus giving the appearance of a high-grade tumor", and "FDG-PET showed high uptake in 7 of 10 patients" with pilocytic astrocytoma. Low-grade tumors rely *less* on aerobic glycolysis; they do not "lack" it. Many grade 1 astrocytomas are hot, not cold, on FDG PET. |
| 9 | Benign tumors "paradoxically stand out more clearly on glucose PET scans — allowing diagnosis without surgical biopsy" | **Contradicted** | JAMA 2023, PMID 36809318; PDQ-HP; ChNS 2016, PMID 27659825 | JAMA 2023: "Tumor tissue is required to establish the diagnosis." PDQ-HP (Diagnostic Evaluation › Biopsy): "Biopsy confirmation to corroborate the suspected diagnosis of a primary brain tumor is critical… The exception is cases in which the clinical and radiological evidence clearly points to a benign tumor, which could potentially be managed with active surveillance without biopsy or treatment. For other cases, radiological patterns may be misleading, and a definitive biopsy is needed…" ChNS 2016: overlap with "hypermetabolic benign lesions such as pilocytic astrocytoma … remain a significant pitfall of using FDG-PET for brain tumor grading." The PDQ exception allows watching a clearly benign tumor without biopsy; it does not say glucose PET can replace biopsy. |
| 10 | Higher-grade tumors may blend into the brain's high glucose background | **Supported (simplified)** | RANO 2016, PMID 27106405 | Tumor grading with FDG is hampered by "physiologically increased glucose uptake of cortical and subcortical (basal ganglia, thalamus) structures in brain". |
| 11 | MRI with contrast and amino acid PET are alternatives for accurate detection | **Supported** | JAMA 2023, PMID 36809318; RANO 2016, PMID 27106405 | JAMA 2023: "Contrast-enhanced magnetic resonance imaging (MRI) of the brain is the imaging modality of choice when a brain tumor is suspected". RANO 2016: "superiority of amino acid PET over glucose PET"; amino acid PET is "markedly superior to 18F-FDG PET in differentiating between glioma and nonneoplastic tissue". |
| 12 | Source: NIH National Cancer Institute | **Not found** | — | NCI Visuals Online could not be reached, so credit and reuse terms could not be checked. |

### C. Items in the description that the caption doesn't mention

| Item (from blind description) | Verdict | Source / note |
|---|---|---|
| Scale heading "MG / GLU" with values 0.5–10.4 (glucose units) | **Not found** | The full unit (e.g. mg glucose per 100 g per min) could not be checked against an allowed source. The description notes the unit looks incomplete. |
| Header "4/11/85 · SCAN 3 · SLC 6 · 92 MM" (the scan is from 1985) | **Not found** | The date could not be checked (Visuals Online unreachable). If the scan is from 1985, its "grade 1" label predates current WHO CNS grading; this could not be confirmed from an allowed source. |
| Color scale: red = high, blue = low | **Supported (simplified)** | NCI Dictionary [/def/pet-scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pet-scan) supports the idea that the image maps glucose uptake. The specific color mapping comes only from the image's own scale, which can't be used to verify itself. |
| Visual problems: uneven scale steps (0.5 vs 0.6), no left/right or anterior/posterior markers, unexplained abbreviations (SLC, MM), stray blue pixels, unlabeled row of dots, image is a photo of a monitor | **Visual problem** | Not a fact claim, but by the verdict rules any visual problem means the figure can't Pass. |

### D. Figure verdict: **Needs review**

- Claim 9 is **Contradicted**: glucose PET does not allow diagnosis without biopsy.
- Claim 8 holds only with a major exception: grade 1 pilocytic astrocytomas are often FDG-hot.
- Claims 2, 3 and 12 are **Not found** because the original NCI record could not be reached.
- The description reports several visual problems.
- Suggested fix (editorial): remove "allowing diagnosis without surgical biopsy". Soften "benign tumors lack the Warburg Effect" to "low-grade gliomas often show lower glucose uptake than normal cortex", and mention that pilocytic astrocytomas can be FDG-avid. Move the figure to a diagnosis or imaging subsection (see inventory observation 2).

---

## Figure 32.2.2 — The Stupp Protocol for Newly Diagnosed Glioblastoma

**File:** `public/images/32-2-5.png` · **Location:** `2_Glioblastoma_Multiforme.mdx` lines 468–471, under 32.2.5 Treatment Strategies · **Source line:** none

### A. Caption vs. blind description (by claim)

| # | Caption claim | In description? | Notes |
|---|---|---|---|
| 1 | Maximal safe surgical resection is the first step | **Shown** | Panel 1: "1. Maximal Safe Surgical Resection", "Cytoreduction + tissue diagnosis." |
| 2 | Followed by concurrent chemoradiotherapy | **Shown** | Arrow 1→2; Panel 2: "2. Concurrent Chemoradiotherapy (6 weeks)". |
| 3 | Temozolomide 75 mg/m² daily | **Shown** | "Temozolomide: 75 mg/m² daily, 7 days/week." |
| 4 | 60 Gy radiation over six weeks | **Shown** | "Radiation: 60 Gy in 30 fractions", panel title "(6 weeks)". |
| 5 | Followed by maintenance temozolomide | **Shown** | Arrow 2→3; Panel 3: "3. Maintenance Temozolomide". |
| 6 | 150–200 mg/m² for five days every 28 days | **Shown** | "150–200 mg/m² for 5 days every 28 days". |
| 7 | Typically six to twelve cycles | **Shown** | "Typically 6–12 cycles." |
| 8 | Median survival improved from 12.1 to 14.6 months (RT alone vs combined) | **Not shown** | The figure gives a different outcome: "5-year survival increasing from 1.9% to 9.8%." The numbers measure different things and don't contradict each other, but the figure has no median-survival figure. |

**Classification: Match.** Every treatment claim appears in the figure with the same numbers. The survival outcome is a different measure (median vs 5-year), not a conflict.

### B. Fact-check of caption claims

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| 1 | Maximal safe surgical resection comes first, followed by chemoradiotherapy | **Supported** | JAMA 2023, PMID 36809318; PDQ-HP | JAMA: "Preservation of neurologic function, also referred to as 'maximal safe surgical resection', is a priority…"; "Within 3–6 weeks after surgery, patients should receive radiation… with concurrent administration of the oral alkylating agent temozolomide." PDQ-HP: "The standard treatment for patients with newly diagnosed glioblastoma is surgery followed by concurrent radiation therapy and daily temozolomide, and then followed by six cycles of temozolomide." |
| 2 | Concurrent temozolomide 75 mg/m² daily | **Supported** | PDQ-HP | "temozolomide (75 mg/m2 orally per day during radiation therapy for up to 49 days, followed by a 4-week break…" |
| 3 | 60 Gy radiation over six weeks | **Supported** | PDQ-HP; JAMA 2023, PMID 36809318 | PDQ-HP: "(60 Gy, 2 Gy per fraction, over 6 weeks)". JAMA: "radiation (60 Gy, typically given over six weeks in 30 fractions of 2 Gy)". |
| 4 | Maintenance temozolomide 150–200 mg/m² for five days every 28 days | **Supported** | PDQ-HP | "…then up to six cycles of five daily doses every 28 days at a dose of 150 mg/m2, increasing to 200 mg/m2 after the first cycle". |
| 5 | Typically six to twelve cycles | **Supported (simplified)** | PDQ-HP; JAMA 2023, PMID 36809318; CJC 2014, PMID 24325790; CurrOncol 2024, PMID 39057168 | The standard is six: PDQ-HP "followed by six cycles of temozolomide"; JAMA "for a total of six monthly cycles"; CJC 2014 "concurrent and adjuvant treatment with 6 cycles of TMZ was established as a standard". On going up to 12, CurrOncol 2024 says: "The GEINO 14-01 trial … prolonged treatment up to 12 cycles … did not improve the primary endpoint of 6-month PFS but did increase toxicity"; "data on this subject are inconclusive." Twelve cycles is used in practice but is not the standard Stupp protocol. |
| 6 | Median survival improved from 12.1 months (RT alone) to 14.6 months (combined) | **Supported** | JAMA 2023, PMID 36809318; CMO 2008, PMID 21892310; RadOncol 2018, PMID 30018514 | JAMA: "this regimen improved survival compared to radiation alone (14.6 mo vs 12.1 mo, HR 0.63…)". CMO 2008: "median overall survival of 14.6 months (95% CI 13.2–16.8) … compared to 12.1 months (95% CI 11.2–13.0)". |
| 7 | Treatment is for **newly diagnosed** glioblastoma | **Supported** | PDQ-HP; NCI Dictionary [/def/temozolomide](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/temozolomide) | PDQ-HP as in claim 1. Dictionary: "used alone or with radiation therapy to treat adults with glioblastoma… It is used in patients whose cancer is newly diagnosed…" |

### C. Items in the description that the caption doesn't mention

| Item (from blind description) | Verdict | Source | Supporting passage / note |
|---|---|---|---|
| "Cytoreduction + tissue diagnosis." (purpose of surgery) | **Supported** | NCI Dictionary [/def/debulking](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/debulking); JAMA 2023, PMID 36809318 | "Surgical removal of as much of a tumor as possible." / "Tumor tissue is required to establish the diagnosis." |
| "60 Gy in 30 fractions" | **Supported** | JAMA 2023, PMID 36809318; PDQ-HP; NCI Dictionary [/def/fractionation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/fractionation) | "60 Gy, typically given over six weeks in 30 fractions of 2 Gy"; PDQ-HP "60 Gy, 2 Gy per fraction". |
| "75 mg/m² daily, 7 days/week" | **Supported (simplified)** | PDQ-HP | "75 mg/m2 orally per day during radiation therapy for up to 49 days". Daily dosing across radiation means 7 days a week; the source does not use the phrase "7 days/week". |
| "5-year survival increasing from 1.9% to 9.8%." | **Supported (simplified)** | CJC 2014, PMID 24325790; JAMA 2023, PMID 36809318 | CJC 2014: "Long-term results corroborated the benefit, with 9.8% (6.4%–14.0%) of patients still alive if treated with TMZ and 1.9% (0.6%–4.4%) if treated with radiotherapy alone". JAMA: "5-year survival: 9.8% versus 1.9%". The numbers are right, but the box doesn't say what is compared (RT + TMZ vs RT alone, both after surgery). The brace suggests the result comes from "all three steps together", which misstates the comparison. |
| Concurrent temozolomide shown as an **IV bag** (Panel 2) | **Contradicted (illustration)** | PDQ-HP; JAMA 2023, PMID 36809318; CurrOncol 2024, PMID 39057168 | PDQ-HP: "75 mg/m2 **orally** per day during radiation therapy". JAMA: "concurrent administration of the **oral** alkylating agent temozolomide". CurrOncol 2024: "Temozolomide, an oral alkylating agent…". The drawing implies the concurrent phase is given by IV. The IV tubing also doesn't connect to the patient. |
| Maintenance temozolomide shown as capsule/tablets (Panel 3) | **Supported** | CurrOncol 2024, PMID 39057168 | "It is absorbed into the blood very effectively after oral administration…" |
| Radiation shown as an external beam from a gantry machine onto the head | **Supported (simplified)** | PDQ-HP | "standard radiation to the tumor volume with a 2- to 3-cm margin (60 Gy…)". The drawing is generic. |
| Other visual notes: calendar shows 3 checks vs "5 days"; no cerebellum in brain drawing; unlabeled inset, bag and pills; inconsistent end punctuation; large empty margins; no `Source:` line | **Visual problem** | — | Not fact claims, but by the verdict rules these mean the figure can't Pass. |

### D. Figure verdict: **Needs review**

- Every caption claim is Supported, except "typically six to twelve cycles", which is Supported (simplified) because six is the standard.
- The figure itself has problems: the IV bag contradicts oral concurrent temozolomide, the IV line is disconnected, and the 5-year survival box has no comparison and is placed under the brace as if it were the result of all three steps.
- The figure has no `Source:` line.
- Suggested fix (editorial): redraw Panel 2 with oral capsules instead of the IV bag. Change the result box to "Adding temozolomide to radiotherapy: 5-year survival 9.8% vs 1.9% (RT alone)" and add a citation. Consider "standard: 6 cycles; extension to 12 is sometimes used" for the cycle count.

---

## Chapter-level notes (from the inventory)

1. **Total figures: 2**, both in `2_Glioblastoma_Multiforme.mdx`. Sections 32.1, 32.3, 32.4, 32.5 and 32.6 have none.
2. **No numbering gaps, duplicate numbers, missing image files, or references to figures that don't exist.**
3. **Neither figure is referred to in the chapter text.** The captions are the only places their numbers appear.
4. **Near-duplicate text:** the last sentence of the 32.2.2 caption (12.1 → 14.6 months) is nearly the same as body text at line 475.
5. **File names don't match figure numbers:** `32-1-1.jpg` is Figure 32.2.1, and `32-2-5.png` is Figure 32.2.2.
6. **Figure 32.2.1 may be in the wrong place:** it shows a grade 1 astrocytoma PET scan in the GBM *Epidemiology and Risk Factors* subsection. It would fit better under 32.2.4 Diagnostic Approaches.
7. **"Warburg Effect" is capitalized** in the 32.2.1 caption. `content/_audit/book-reference.md:56` recommends lowercase "Warburg effect".
8. **The audit file uses old numbers:** `book-reference.md:56` and `:682` still say "Fig 32.1" and "1 figure".
9. **Figure 32.2.2 has no `Source:` line**, while 32.2.1 has one.
10. **Alt text and caption title differ slightly** for 32.2.1: "PET Scan: Astrocytoma" vs "PET Scan - Astrocytoma".
11. **`32-2-5.png` is about 5.5 MB**, which is large for a web image.
12. **Merge `dba47eb` removed no Chapter 32 figures.** No Chapter 32 image or `<img>` tag has ever been deleted. Figure 32.2.2 was added after the merge (2026-08-09) and renumbered on 2026-08-19.

---

## Method limits

### Rules followed
- Every verdict rests on text fetched from cancer.gov, the NCI Dictionary (definition text from NCI's own glossary API on cancer.gov), or PubMed review articles whose full text was read from PMC. Search-engine summaries were used only to find candidate URLs and were never cited.
- No figure's own text was used to support its own claims.
- NCBI Gene and NCBI Bookshelf were not needed for any verdict. One Bookshelf page was tried and blocked (see below).

### Limits that affect the verdicts
- **NCI Visuals Online (`visualsonline.cancer.gov`) could not be reached.** Both WebFetch and curl failed with DNS errors ("ENOTFOUND" / "Could not resolve host"). This is the likely original source of Figure 32.2.1 (image ID 1754, found by web search), so the patient's age and sex, epilepsy, grade, scan date and NCI credit are all **Not found**. A web-search summary described that record, but it was not used as evidence.
- **NCI Dictionary `/def/` pages showed no definition text through WebFetch** (the content appears to load by script). Definitions were taken from NCI's glossary API (`webapis.cancer.gov/glossary/v1/...`), and each citation in this report links to the matching `/def/` URL. Slugs were confirmed from the API's `prettyUrlName` field. The dictionary pages fetched also showed a site notice about "Super Intelligence" replacing "Artificial Intelligence"; it is unrelated and was ignored.
- **The NCI Dictionary has no entries for "warburg-effect" or "gray"** (the API returned empty results).
- **NCBI Bookshelf StatPearls "Glioblastoma Multiforme" (NBK558954) was blocked** by a reCAPTCHA page and not used.
- **The RANO 2016 (PMID 27106405) PMC XML had no body**, so its full text was read from the PMC web page through WebFetch. The quotes come from that fetch, which reads the page through a summarizing model. The first 100,000 of about 151,780 characters were read.
- **PMID 30519867 (EANM/EANO/RANO/SNMMI guideline)** had useful passages, but PubMed doesn't list it as a Review, so it was excluded under the source rules.
- **The original trial papers (Stupp 2005 NEJM; Stupp 2009 Lancet Oncol 5-year analysis)** are primary research and were not used. Their numbers were checked only through the review articles above.
- The PDQ-HP page was read in full with curl. WebFetch read it in two parts (0–100,000 characters and 100,000 to end).

### Access log

**Web searches run (to find candidates only):**
1. `NCI visuals online PET scan astrocytoma 17-year-old girl epilepsy` — no NCI result.
2. `visualsonline.cancer.gov PET scan astrocytoma grade 1 epilepsy glucose` (limited to visualsonline.cancer.gov, cancer.gov) — found Visuals Online imageid=1754 and 1755.
3. `RANO EANO recommendations clinical use of PET imaging in gliomas FDG high glucose uptake normal brain amino acid` (limited to PMC/PubMed) — found PMC4999003, PMC6351513, PMC12833539, and others.
4. `glioblastoma review Stupp temozolomide median survival 14.6 12.1 months 5-year survival 9.8% 1.9%` (limited to NCBI) — found PMC6606031, PMC11275351, PMC6043880, PMC3161656, and others.
5. `review Warburg effect glioma aerobic glycolysis low-grade glioma FDG hypometabolic` (limited to NCBI) — found PMC11496451, and others.
6. `glioblastoma review "9.8%" "1.9%" five-year survival temozolomide radiotherapy EORTC NCIC` (limited to NCBI) — mostly primary research.
7. `review pilocytic astrocytoma FDG PET hypermetabolic despite benign low grade glioma` (limited to NCBI) — found PMC5120676.

**Sites fetched or queried:**

| # | URL / endpoint | Tool | Result |
|---|---|---|---|
| 1 | https://www.cancer.gov/types/brain/hp/adult-brain-treatment-pdq | WebFetch (two parts) + curl | OK; used |
| 2 | https://visualsonline.cancer.gov/details.cfm?imageid=1754 | WebFetch + curl | **Failed** (DNS: ENOTFOUND / could not resolve host) |
| 3 | https://visualsonline.cancer.gov/details.cfm?imageid=1755 | WebFetch | **Failed** (DNS: ENOTFOUND) |
| 4 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/astrocytoma | WebFetch | Page loaded; no definition text visible |
| 5 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pet-scan | WebFetch | Page loaded; no definition text visible |
| 6 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/temozolomide | WebFetch | Page loaded; no definition text visible |
| 7 | https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/{astrocytoma, pet-scan, temozolomide, glioblastoma, debulking, fractionation, biopsy, benign, malignant, grade} | curl | OK; definitions used |
| 8 | Same API: {warburg-effect, gray} | curl | No entry |
| 9 | https://www.cancer.gov/about-cancer/treatment/drugs/temozolomide | curl | OK; brand name (Temodar) only; not used for a verdict |
| 10 | https://www.ncbi.nlm.nih.gov/books/NBK558954/ (Bookshelf, StatPearls GBM) | WebFetch | **Blocked** (reCAPTCHA page) |
| 11 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4999003/ | WebFetch | OK (first 100,000 characters); used |
| 12 | NCBI E-utilities `efetch` db=pmc: PMC4999003, 9399211, 11496451, 11275351, 6606031, 12833539, 6351513, 6043880, 3161656, 5120676, 13579404, 13512941, 11445779, 3905087 | curl | OK. PMC4999003 and PMC6606031 had no body. PMC9399211, 12833539, 13579404 and 13512941 were read but not used. PMC6351513 was excluded (not a Review). |
| 13 | NCBI E-utilities `efetch` db=pmc batch of 30 IDs from esearch #15 (text-scanned for "9.8"/"1.9") | curl | OK; only review hits used (PMC3905087, PMC11445779) |
| 14 | NCBI E-utilities `esearch` db=pmc: `glioblastoma AND temozolomide AND "9.8%" AND "1.9%" AND "5-year" AND review[pt]` | curl | 15 IDs; recent unrelated articles |
| 15 | NCBI E-utilities `esearch` db=pmc: `glioblastoma[title] AND "9.8%" AND "1.9%" AND temozolomide AND review[pt]` | curl | 30 IDs |
| 16 | NCBI E-utilities `esummary` db=pmc (12 IDs from #14) | curl | Titles checked |
| 17 | NCBI E-utilities `esummary` db=pubmed: 30519867, 27106405, 39057168, 39436434, 31068075, 27659825, 42715820, 42653393, 36809318, 22117160, 24325790, 24265731 | curl | Publication types checked. 30519867 and 24265731 are not Reviews, so they were not used. |

Note: PMIDs 21892310 (CMO 2008) and 30018514 (RadOncol 2018) were not in the `esummary` checks. They count as reviews based on their PMC article-type ("review-article") and their own titles and text ("A Critical Review"; "This educational review"). Each supports a claim that PMID 36809318 also supports, so no verdict depends on them alone.
