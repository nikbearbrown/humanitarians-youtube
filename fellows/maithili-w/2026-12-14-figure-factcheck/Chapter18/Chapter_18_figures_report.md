# Chapter 18 Figures: Caption vs Blind Description and Fact-Check Report

**Inputs (read only, not edited):** `Chapter_18_figures_inventory.md` (captions and consistency findings) and `Chapter_18_figures_blind_descriptions.md` (descriptions written without the captions).
**Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, and PubMed review articles.
**Date:** 2026-12-16

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 18.2.1 Cancers Associated with Drinking Alcohol (`17-1-1.jpg`) | **Needs review** | No conflict, and the caption is mostly accurate (the source says "strong scientific evidence" where the caption says "consensus"). But the description reports visual problems: the head is drawn in side profile while the body faces front; the THROAT and VOICE BOX leader lines end at almost the same point; one organ (the stomach position) has no label; and the esophagus is drawn over the chest. The specific source of the graphic could not be confirmed. | [NCI alcohol fact sheet](https://www.cancer.gov/about-cancer/causes-prevention/risk/alcohol/alcohol-fact-sheet); [NCI copyright/reuse](https://www.cancer.gov/policies/copyright-reuse); NCI Dictionary [/def/larynx](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/larynx), [/def/pharynx](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pharynx) |
| 18.3.1 Breast Imaging Technology – Mammography vs. MRI (`18-1-2.jpg`) | **Needs review** | No direct conflict. However, "MRI's enhancement ability to confirm diagnosis" overstates what the sources say: NCI says MRI helps *diagnose* and is *more sensitive*, while a biopsy confirms cancer. The white-dot claim and the "NIH National Cancer Institute" credit could not be checked (NCI Visuals Online would not resolve). The description reports a photographed, low-contrast slide, no marker on the MRI, and mismatched panel framing. | NCI Dictionary [/def/mri](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mri), [/def/mammography](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mammography), [/def/biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/biopsy); [NCI Breast Cancer Screening](https://www.cancer.gov/types/breast/screening); [NCI Mammograms fact sheet](https://www.cancer.gov/types/breast/mammograms-fact-sheet); PMID 30659696 (review) |
| 18.3.2 Cervical Cancer Screening (Pap Test) (`18-1-2.png`) | **Needs review** | The caption matches the description and every medical claim is Supported. But the description reports several visual problems: step ③ has no title; many structures have no label; the ovary/tube structure floats detached; the speculum has more prongs than two blades would explain; the Brush and Vagina leader lines point to the instrument shafts; and the two brushes don't match. The "Humanitarians AI" source line could not be checked. | NCI Dictionary [/def/pap-test](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pap-test), [/def/transformation-zone](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/transformation-zone), [/def/liquid-based-pap-test](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/liquid-based-pap-test), [/def/speculum](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/speculum), [/def/dysplasia](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dysplasia), [/def/cervix](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cervix); [NCI Cervical Cancer Screening](https://www.cancer.gov/types/cervical/pap-hpv-testing-fact-sheet); [Cervical Screening PDQ (HP)](https://www.cancer.gov/types/cervical/hp/cervical-screening-pdq) |
| 18.3.3 Low-Dose CT Lung Cancer Screening (`18-3-2.png`) | **Needs review** | No conflict, and all claims are Supported or Supported (simplified). "Improving survival outcomes" simplifies the NLST result, which was a reduction in lung-cancer mortality. The description reports visual problems: the X-ray beams are drawn circling the outer face of the ring and never pass through the patient; the label says "Radiologist reviews" but no radiologist is drawn; the inset isn't linked to anything; the patient's chest is outside the bore; and the lower-left quarter is empty. The caption has no Source line. | NCI Dictionary [/def/low-dose-ct-scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/low-dose-ct-scan), [/def/spiral-ct-scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/spiral-ct-scan), [/def/radiologist](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/radiologist), [/def/nodule](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/nodule); [NCI CT Scans fact sheet](https://www.cancer.gov/about-cancer/diagnosis-staging/ct-scans-fact-sheet); [Lung Screening PDQ (HP)](https://www.cancer.gov/types/lung/hp/lung-screening-pdq); [Lung Screening PDQ (patient)](https://www.cancer.gov/types/lung/patient/lung-screening-pdq); [NCI Progress Report: Lung Cancer Screening](https://progressreport.cancer.gov/detection/lung_cancer) |

**Why every figure is Needs review:** The Pass and Pass (simplified) verdicts require that the description reports no garbled text and no visual problems. Each of the four blind descriptions lists at least one visual problem under "Garbled / misspelled / unreadable / visually wrong". None reports a misspelling. For Figures 18.3.2 and 18.3.3 the visual problems are the **only** reason for Needs review; their claims are otherwise Supported or Supported (simplified).

**How to read the verdicts:** "Not found" means no allowed source that could be fetched addressed the claim. It does not mean the claim is false. Claims about a figure's own layout (for example, "left vs right") can't be checked against an outside source, so they are marked *Not found (layout claim; consistent with description)*.

---

## Image file name check

All four image paths in the inventory match a file in `images/` exactly, including the extension. Each file's magic bytes match its extension (`file` / `sips`):

| Figure | Inventory path | File in `images/` | Type and size (checked) | Match |
|---|---|---|---|---|
| 18.2.1 | `/images/17-1-1.jpg` | `17-1-1.jpg` | JPEG, 907×1490, 76,065 B | ✅ |
| 18.3.1 | `/images/18-1-2.jpg` | `18-1-2.jpg` | JPEG (EXIF), 1350×900, 398,024 B | ✅ |
| 18.3.2 | `/images/18-1-2.png` | `18-1-2.png` | PNG, 1024×1024, 1,365,963 B | ✅ |
| 18.3.3 | `/images/18-3-2.png` | `18-3-2.png` | PNG, 2048×2048, 2,782,146 B | ✅ |

There are no extra files and none missing. The type, dimensions and byte counts match the inventory.

---

## Per-figure details

### Figure 18.2.1: Cancers Associated with Drinking Alcohol (`17-1-1.jpg`)

**Caption:** "There is a strong scientific consensus that alcohol drinking can cause several types of cancer. The evidence indicates that the more alcohol a person drinks regularly over time, the higher the risk of developing an alcohol-associated cancer." *Source: National Cancer Institute (NCI). Public domain.*

#### Caption vs description

| # | Caption claim | Status vs description |
|---|---|---|
| 1 | Alcohol drinking can cause several types of cancer | **Shown**: seven cancer sites are labeled under the title "Cancers Associated with Drinking Alcohol" |
| 2 | There is strong scientific consensus | Not shown |
| 3 | More drinking over time means higher risk (dose–response) | Not shown |
| 4 | Source is NCI | **Shown**: the header reads "NATIONAL CANCER INSTITUTE" and the footer reads "cancer.gov/alcohol-fact-sheet" |
| 5 | Public domain | Not shown |

**Classification: Caption too brief to compare.** The caption doesn't name any of the seven labeled sites, which are the figure's actual content. There's no conflict, but the description is the main thing to check.

#### Fact-check

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Strong scientific consensus that alcohol can cause several types of cancer | **Supported (simplified)** | [NCI alcohol fact sheet](https://www.cancer.gov/about-cancer/causes-prevention/risk/alcohol/alcohol-fact-sheet) | "There is strong scientific evidence that alcohol drinking can cause cancer"; IARC listed alcohol "due to sufficient evidence that it causes cancers of the oral cavity, pharynx, larynx, esophagus, and liver in people". The page says "evidence", not "consensus". |
| More alcohol over time means higher risk | **Supported** | same | "the more someone drinks, the higher the risk of these cancers" |
| Source NCI; public domain | **Supported (simplified)** for NCI reuse policy; **Not found** for this graphic's specific origin | [NCI copyright/reuse](https://www.cancer.gov/policies/copyright-reuse) | "Graphics explicitly credited to NCI are copyright-free and may be used without our permission." The policy also says graphics "are a mix of copyrighted and copyright-free materials." The policy says "copyright-free", not "public domain". No fetched page showed this exact graphic, and the figure's own header can't be used as the source. |
| *(description)* MOUTH | **Supported** | alcohol fact sheet | Table row "Oral cavity (mouth) and throat": "5 times as likely in heavy drinkers" |
| *(description)* THROAT | **Supported** | alcohol fact sheet; [NCI Dictionary /def/pharynx](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pharynx) | "pharynx (throat)"; the dictionary defines the pharynx as "The hollow, muscular tube inside the neck that starts behind the nose and opens into the larynx and esophagus." |
| *(description)* VOICE BOX | **Supported** | alcohol fact sheet; [NCI Dictionary /def/larynx](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/larynx) | Table row "Voice box": "2.6 times as likely in heavy drinkers"; larynx: "The area of the throat containing the vocal cords… Also called voice box." |
| *(description)* ESOPHAGUS | **Supported (simplified)** | alcohol fact sheet | Table row "Esophageal (squamous cell carcinoma)": "5 times as likely in heavy drinkers". The figure doesn't say the risk applies to the squamous cell subtype. |
| *(description)* LIVER | **Supported** | alcohol fact sheet | Table row "Liver": "2 times as likely in heavy drinkers" |
| *(description)* BREAST (IN WOMEN) | **Supported** | alcohol fact sheet | "women who have just one drink per day have a higher risk of breast cancer than those who have less than one drink a week" |
| *(description)* COLON & RECTUM | **Supported** | alcohol fact sheet | Table row "Colorectal": "1.2 to 1.5 times as likely in moderate to heavy drinkers" |
| *(description)* Footer URL `cancer.gov/alcohol-fact-sheet` | **Supported** | https://www.cancer.gov/alcohol-fact-sheet | The URL resolved (HTTP 200) and served the same fact sheet. |

**Visual problems reported in the description:** the head and mouth are drawn in side profile while the body faces front; the THROAT and VOICE BOX lines end almost on the same point; the BREAST line goes to one breast only; the esophagus is drawn on top of the chest; an organ at the stomach position has no label; the rectum is only loosely joined to the colon loop; and the file name uses Ch17 numbering.

**Figure verdict: Needs review.** There are visual problems, and two claims are only Supported (simplified) or Not found.

---

### Figure 18.3.1: Breast Imaging Technology – Mammography vs. MRI (`18-1-2.jpg`)

**Caption:** "A side-by-side comparison of mammography (left) and magnetic resonance imaging (MRI) (right). Breast imaging technology has changed over the years. Note MRI's enhancement ability to confirm diagnosis. The white dot on the mammogram indicates a palpable abnormality." *Source: Mitchell D. Schnall, MD, PhD, University of Pennsylvania / NIH National Cancer Institute*

#### Caption vs description

| # | Caption claim | Status vs description |
|---|---|---|
| 1 | Side-by-side mammography (left) and MRI (right) | **Shown** |
| 2 | Breast imaging technology has changed over the years | Not shown (the title "Breast Imaging Technology" is shown) |
| 3 | MRI's enhancement ability confirms diagnosis | Partly shown: there's a bright white irregular area on the MRI, but it isn't marked, and nothing about diagnosis is shown |
| 4 | White dot on the mammogram indicates a palpable abnormality | **Shown** (dot plus footnote) |
| 5 | Credit: Schnall, University of Pennsylvania | **Shown** (footnote) |
| 6 | Credit: NIH National Cancer Institute | Not shown |

**Classification: Match.** No claim conflicts with the description.

#### Fact-check

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Mammography on the left, MRI on the right | **Not found** (layout claim; consistent with description) | n/a | |
| Breast imaging technology has changed over the years | **Supported (simplified)** | PMID 30659696 (Mann, Kuhl & Moy, *J Magn Reson Imaging* 2019, review); [NCI Mammograms fact sheet](https://www.cancer.gov/types/breast/mammograms-fact-sheet) | "Multiple studies in the first decade of the 21st century have established contrast-enhanced breast MRI as a screening modality…"; "Three-dimensional, or 3D, mammography, also called digital breast tomosynthesis (DBT), creates three-dimensional images of the breast." |
| MRI's enhancement ability "to confirm diagnosis" | **Not found** as worded (overstated) | [NCI Dictionary /def/mri](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mri); [NCI Breast Cancer Screening](https://www.cancer.gov/types/breast/screening); [/def/biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/biopsy); [Mammograms fact sheet](https://www.cancer.gov/types/breast/mammograms-fact-sheet); PMID 30659696 | Contrast enhancement is supported: "A contrast agent, such as gadolinium, may be injected into a vein to help the tissues and organs show up more clearly… MRI may be used to help diagnose disease". Sensitivity is supported: "MRI is more sensitive at detecting cancer than mammography". On confirmation, the review reports "positive predictive values for biopsy", and the fact sheet's BI-RADS table says "Biopsy confirms presence of cancer before treatment begins". No source says MRI confirms a diagnosis. Suggested wording: "MRI's contrast enhancement can reveal lesions not seen on mammography". |
| White dot = palpable abnormality | **Not found** | NCI Visuals Online (unreachable: DNS NXDOMAIN) | The figure's own footnote can't be used as the source. The Mammograms fact sheet says "Macrocalcifications look like small white dots on a mammogram". That describes a different finding, so it neither supports nor contradicts this specific image. |
| Credit: Schnall, University of Pennsylvania | **Not found** | Visuals Online unreachable | A web search snippet pointed to Visuals Online imageid 2705, "Mammogram vs. MRI", credited to Schnall. That's only a search summary, so it isn't used as evidence. |
| Credit: "NIH National Cancer Institute" | **Not found** | Visuals Online unreachable | |
| *(description)* Mammography is an X-ray image of the breast | **Supported** | [NCI Dictionary /def/mammography](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mammography) | "An imaging method that uses low-dose x-rays to create detailed pictures of the breast." |
| *(description)* MRI shows a bright (enhancing) region | **Supported (simplified)** | /def/mri | "A contrast agent… may be injected into a vein to help the tissues and organs show up more clearly in the picture." The bright area isn't labeled, so the description can't confirm that it is an enhancing lesion. |

**Visual problems reported in the description:** the image is a photographed or backlit slide with glow and grain; it is low contrast; there's no marker on the MRI matching the mammogram dot; the bright MRI region isn't explained; the mammogram is cropped abruptly; the panels differ in size and framing; and there are no scale bars or view labels.

**Figure verdict: Needs review.** The diagnosis claim is overstated, the provenance claims are unverified, and there are visual problems.

---

### Figure 18.3.2: Cervical Cancer Screening (Pap Test) (`18-1-2.png`)

**Caption (summary of claims):** The Pap test collects cervical cells, especially from the transformation zone (the most common site of malignant change), with a cervical brush inserted through a speculum. The sample is prepared on a slide or in liquid medium and examined microscopically for dysplasia or early malignancy. Pap testing detects precancer before symptoms and has substantially reduced cervical cancer mortality. *Source: Humanitarians AI / Medhavi Cancer Textbook*

#### Caption vs description

| # | Caption claim | Status vs description |
|---|---|---|
| 1 | Cells are collected from the cervix | **Shown** ("Cells collected from cervix"; brush tip at the cervix) |
| 2 | Particularly from the transformation zone | Not shown (no label) |
| 3 | The transformation zone is the most common site of malignant change | Not shown |
| 4 | Cervical brush inserted through a speculum | **Shown** (Speculum and Brush labeled; the brush runs through the speculum) |
| 5 | Sample prepared on a slide or in liquid medium | **Shown** (step ② shows a slide smear and a vial of liquid, though nothing explains how they relate) |
| 6 | Examined microscopically for abnormal cells, dysplasia or early malignancy | **Shown** (step ③: "Abnormal cells — possible dysplasia or cancer") |
| 7 | Detects precancer before symptoms | Not shown |
| 8 | Has substantially reduced mortality | Not shown |

**Classification: Match.** No conflicts.

#### Fact-check

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| The Pap test screens for cervical cancer by collecting cervical cells | **Supported** | [NCI Dictionary /def/pap-test](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pap-test) | "A procedure in which a small brush is used to gently remove cells from the surface of the cervix and the area around it so they can be checked under a microscope for cervical cancer or cell changes that may lead to cervical cancer." |
| Particularly from the transformation zone | **Supported (simplified)** | /def/pap-test; [/def/transformation-zone](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/transformation-zone) | The Pap test samples "the surface of the cervix and the area around it". The transformation zone is "The area around the opening of the cervix where the endocervix… and ectocervix… come together." No fetched source says the Pap test targets the transformation zone in particular. |
| The transformation zone is the most common site of malignant change | **Supported** | /def/transformation-zone; [/def/cervix](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cervix) | "Most abnormal cell changes and most cervical cancers begin in the squamous cells of the transformation zone." |
| Cervical brush inserted through a speculum | **Supported (simplified)** | [NCI Cervical Cancer Screening](https://www.cancer.gov/types/cervical/pap-hpv-testing-fact-sheet) | "The health care provider uses a speculum to gently open your vagina to see the cervix." "A soft, narrow brush or tiny spatula is used to collect a small sample of cells from your cervix." The caption mentions only the brush, not the spatula. |
| Prepared on a slide or in liquid medium | **Supported** | [/def/liquid-based-pap-test](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/liquid-based-pap-test); [Cervical Screening PDQ (HP)](https://www.cancer.gov/types/cervical/hp/cervical-screening-pdq) | "In a liquid-based Pap test, the cells are rinsed into a small container of liquid. The cells are then placed onto slides by a special machine and examined under a microscope". The PDQ adds that "conventional Pap testing was slightly more sensitive and specific than LBC." |
| Examined microscopically for abnormal cells indicating dysplasia or early malignancy | **Supported** | /def/pap-test; [/def/dysplasia](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dysplasia) | "checked under a microscope for cervical cancer or cell changes that may lead to cervical cancer"; "Dysplasia is not cancer, but it may sometimes become cancer." |
| Detects precancerous changes before symptoms | **Supported** | NCI Cervical Cancer Screening | "Screening means checking for a disease before there are symptoms." "The goal of screening for cervical cancer is to find precancerous cervical cell changes" |
| Has substantially reduced cervical cancer mortality since widespread adoption | **Supported** | Cervical Screening PDQ (HP) | "Regular Pap screening decreases cervix cancer incidence and mortality by at least 80%." The PDQ also says "Both incidence and mortality from cervical cancer have sharply decreased in a number of large populations", and notes that the Pap test "has never been examined in a randomized controlled trial." |
| Source: Humanitarians AI / Medhavi Cancer Textbook | **Not found** | n/a | This is the book's own attribution. The inventory says the file came from `fedc135` "Uploading redrawn images". Any original it was redrawn from isn't identified. |
| *(description)* Uterus, Cervix, Vagina labels | **Supported** | [/def/uterus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/uterus); /def/cervix; [/def/vagina](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/vagina) | "The hollow, pear-shaped organ in a woman's pelvis"; the cervix is "The lower, narrow end of the uterus (womb) that connects the uterus to the vagina"; the vagina is "The muscular canal that goes from the uterus to the outside of the body." |
| *(description)* Rectum label (drawn behind the vagina) | **Supported** (term) / **Not found** (position) | [/def/rectum](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/rectum) | "The last several inches of the large intestine closest to the anus." No fetched source describes where it sits relative to the vagina. |
| *(description)* "Speculum — widens vaginal opening for access" | **Supported** | [/def/speculum](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/speculum); [/def/pelvic-exam](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pelvic-exam) | "An instrument used to widen an opening of the body"; "A speculum is then inserted into the vagina to widen it… Cell samples may be taken for a Pap test" |
| *(description)* Normal vs abnormal cells (abnormal cells have larger, darker nuclei) | **Supported (simplified)** | /def/dysplasia | "Dysplasia can be mild, moderate, or severe, depending on how abnormal the cells look under a microscope". No fetched source describes nuclear features. |
| *(description)* "Abnormal cells… requires follow up" | **Supported** | Cervical Screening PDQ (HP); [/def/colposcopy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/colposcopy) | "Abnormal test results can lead to more frequent testing and invasive diagnostic procedures." Colposcopy "may be used to check for cancers of the cervix… and changes that may lead to cancer." |

**Context, not an error:** The NCI screening page lists "HPV test every 5 years" as a USPSTF option for ages 30–65, and says the ACS recommends "starting screening at age 25 with an HPV test". The caption presents Pap testing alone. An author may want to mention HPV testing.

**Visual problems reported in the description:** step ③ has no title; the spine, ovary/tube, ring structure, the organ in front of the vagina, a blue oval and two red rings have no labels; the ovary/tube structure looks detached; the speculum shows more prongs than two blades would explain and its blades look partly embedded in tissue; the "Vagina" and "Brush" lines end on the instrument shafts; the in-body brush and the step ① brush don't match; and nothing explains how the slide and vial in step ② relate, or how the two cell circles in step ③ relate.

**Figure verdict: Needs review.** All medical claims are Supported or Supported (simplified), but the description reports several visual problems.

---

### Figure 18.3.3: Low-Dose CT Lung Cancer Screening (`18-3-2.png`)

**Caption (summary of claims):** LDCT detects lung cancer in high-risk people using detailed cross-sectional images at lower radiation than standard CT. It is recommended for asymptomatic adults aged 50–80 with a significant smoking history who currently smoke or quit within 15 years. It finds small nodules before symptoms, enabling earlier intervention and improving survival. *(No Source line.)*

#### Caption vs description

| # | Caption claim | Status vs description |
|---|---|---|
| 1 | LDCT detects lung cancer in high-risk individuals | **Shown** in part (LDCT scanner, nodule inset). "High-risk" isn't shown. |
| 2 | Detailed cross-sectional images | **Shown** ("X-ray beams — series of detailed cross-sectional images", plus the monitor image) |
| 3 | Reduced radiation compared with standard CT | Not shown (only the words "Low-Dose") |
| 4 | Eligibility: ages 50–80, smoking history, quit within 15 years | Not shown |
| 5 | People without symptoms | **Shown** ("detected before symptoms") |
| 6 | Finds small nodules before symptoms | **Shown** ("Early lung nodule — detected before symptoms.") |
| 7 | Earlier intervention and improved survival | Not shown |

**Classification: Match.** No conflicts.

#### Fact-check

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| LDCT detects lung cancer in high-risk individuals | **Supported** | [NCI Dictionary /def/low-dose-ct-scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/low-dose-ct-scan) | "Low-dose CT scan is recommended as a screening test for adults who have a high risk of developing lung cancer based on their age and smoking history." |
| Detailed cross-sectional images | **Supported** | /def/low-dose-ct-scan; [NCI CT Scans fact sheet](https://www.cancer.gov/about-cancer/diagnosis-staging/ct-scans-fact-sheet) | "…to make a series of detailed pictures of areas inside the body"; "Each picture created during a CT procedure shows the organs, bones, and other tissues in a thin 'slice' of the body." |
| Reduced radiation compared with standard CT | **Supported** | /def/low-dose-ct-scan; CT Scans fact sheet | "an x-ray machine that gives off a very low dose of radiation"; "the radiation exposure from one low-dose CT scan of the chest (1.5 mSv)" versus "a typical CT scan of the chest (6.1 mSv)" |
| Adults aged 50–80 | **Supported** | CT Scans fact sheet; [NCI Progress Report](https://progressreport.cancer.gov/detection/lung_cancer) | "The U. S. Preventive Services Task Force (USPSTF) recommends annual lung cancer screening with low-dose CT for people ages 50 to 80 years"; "In March 2021, the USPSTF published revised guidelines…" |
| "Significant smoking history" | **Supported (simplified)** | same | "who have a 20 pack-year or more smoking history". The caption leaves out the 20 pack-year threshold. |
| Current smokers or quit within the past 15 years | **Supported** | same | "either currently smoke or quit smoking within the last 15 years" |
| People without symptoms | **Supported** | NCI Progress Report | "…early detection of disease in adults who currently or previously smoked" "who do not have symptoms." |
| Identifies small pulmonary nodules before symptoms | **Supported** | [Lung Screening PDQ (HP)](https://www.cancer.gov/types/lung/hp/lung-screening-pdq); [Lung Screening PDQ (patient)](https://www.cancer.gov/types/lung/patient/lung-screening-pdq); [/def/nodule](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/nodule) | "LDCT detected almost six times as many stage I lung cancers as chest radiography" and "most of these tumors were no larger than 1 cm in diameter"; "Screening is looking for cancer before a person has any symptoms"; a nodule is "A growth or lump that may be malignant (cancer) or benign (not cancer)." |
| Enables earlier intervention and improves survival outcomes | **Supported (simplified)** | CT Scans fact sheet; Lung Screening PDQ (HP) | "three annual low-dose CT screens for lung cancer reduced lung-cancer mortality by 20%"; the PDQ gives "the relative reduction in the rate of death from lung cancer was 20%". The evidence is a *mortality* reduction, not "survival". The PDQ also notes harms: "some lung cancers detected by LDCT screening appear to represent overdiagnosed cancer", and false-positive rates per round of "23.3% and 10.4%". |
| *(description)* X-ray beams produce cross-sectional images | **Supported** (concept) | [/def/spiral-ct-scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/spiral-ct-scan) | "The x-ray machine scans the body in a spiral path." The drawing shows the beams as arcs on the ring's face that never pass through the patient. That's a visual problem, not a supported depiction. |
| *(description)* "sliding table" | **Supported** | CT Scans fact sheet | "the table passes slowly through the center of a large donut-shaped x-ray machine" |
| *(description)* "Radiologist reviews lung images" | **Supported** | [/def/radiologist](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/radiologist); Lung Screening PDQ (HP) | "A doctor who has special training in creating and interpreting pictures of areas inside the body"; "Radiologists, however, had the option of calling a final screen negative…" |
| *(description)* "Early lung nodule — detected before symptoms" | **Supported** | see the nodules row above | |

**Visual problems reported in the description:** the X-ray beam arrows circle the outer face of the gantry and never pass through the bore or the patient; one label has two leader lines; "Radiologist reviews" appears with no radiologist drawn; the inset isn't linked to anything, and the monitor shows no nodule while the inset does; the patient's chest is outside the ring; the lower-left quarter is empty; the CT images are oversimplified; there are unlabeled dots and windows on the gantry; and label punctuation and capitalization are inconsistent.

**Figure verdict: Needs review.** Without the visual problems this figure would be **Pass (simplified)**. The caption also lacks a Source line.

---

## Chapter-level notes (from the inventory)

1. **Three figures were lost in the 2026 restructuring:**
   - **TNM Staging System (breast-specific), `18-5-1.png`**: dropped in merge **`dba47eb`** (2026-07-03). The `audit2026` side deleted `6_Cancer_Staging_and_Grading.mdx`, and the merge kept the deletion.
   - **Tumor Grading System, `18-5-2.png`**: dropped in the same merge, **`dba47eb`**. A byte-identical image survives as Ch2 Fig 2.4.1 (`2-4-2.png`).
   - **Prostate Cancer Histology – Gleason Scoring, `18-5-2.jpg`**: deleted by ordinary commit **`89019ee`** "audit chapter 18". Byte-identical copies survive in Ch17 Fig 17.2.1 (`30-1-3-1.jpg`) and Ch31 Fig 31.5.1 (`31-4-1.jpg`).
   - A fourth figure, CTCs (`18-4-3.jpg`), was **moved** to Ch19 (Fig 19.4.1) in `47dacbd`, not lost.
2. **The breast TNM Staging image (`18-5-1.png`) is now used nowhere in the book.** Ch2 Fig 2.4.2 "TNM Staging System" uses a different image (`2-4-3.png`). An author should decide whether it belongs in Ch19 or Ch30.
3. **`18-5-2.png` has a `.png` extension but holds JPEG data.** It is unreferenced.
4. **The file name for Fig 18.2.1 (`17-1-1.jpg`) still uses Chapter 17 numbering.** `18-1-2.jpg` (Fig 18.3.1) and `18-1-2.png` (Fig 18.3.2) share a base name but are different images, so they're easy to mix up.
5. **None of the four figures is referred to in the body text**, and no text refers to a figure that doesn't exist.
6. **Fig 18.3.3 is the only figure without a `<small>Source: …</small>` line.** Its caption also repeats the eligibility criteria from the prose just above it.
7. **Sub-section numbering:** all three "18.3.x" figures sit in sub-section 18.3.2. Fig 18.3.3 could be confused with the heading "18.3.3 Emerging Technologies" that follows it. This is consistent with the book-wide convention, so it's noted, not an error.
8. **There are no duplicate figure numbers now.** Duplicates that existed before `fac35e8` / `dd05398` were fixed.
9. **Merge `d69fbd8` caused no Chapter 18 figure loss.**
10. **Mojibake on `main`:** examples are `5Î±-Reductase` and `â‰¥2.5`. It is fixed in `ecc0204`, which is on `development` only. This doesn't affect figure lines.

---

## Method limits

### Who ran what
| Step | Model |
|---|---|
| Read the inventory and descriptions; compared claims; checked file names (`file`, `sips`); ran web searches; queried the NCI glossary API, cancer.gov and PubMed E-utilities with `curl`; assigned all verdicts; wrote this report | **Claude Opus 5.5** (`claude-opus-5-5`), main session |
| Fetched cancer.gov pages and returned verbatim quotes (4 parallel `web-fetch` subagents: alcohol, breast imaging, Pap, LDCT) | **Claude Haiku 5.5** (`claude-haiku-5-5`), as each subagent reported |
| The blind descriptions (input) | Claude Opus 5.5, per the footer of that file |

The quotes from cancer.gov fact sheets and PDQ pages were returned by the Haiku subagents. I didn't re-fetch them myself, except the NCI Breast Cancer Screening page (`curl`). I re-fetched every NCI Dictionary definition and the PubMed abstract myself.

### Web searches (all run by Opus 5.5, mode "standard", used only to find candidate sources)
1. `Breast Imaging Technology mammography MRI Schnall visuals online`, restricted to cancer.gov. It found Visuals Online imageids 2705, 2704 and 2703, but none could be fetched, so the result snippets aren't used as evidence.
2. `lung cancer screening low-dose CT aged 50 to 80 20 pack-year quit within 15 years`, restricted to cancer.gov. It pointed to the Progress Report page, which was then fetched.
3. `Pap test transformation zone cervical cancer screening reduced mortality`, restricted to cancer.gov and ncbi.nlm.nih.gov. It pointed to the Cervical Screening PDQ and Bookshelf NBK470165.

### Sites fetched or queried

| URL | By | Result |
|---|---|---|
| https://www.cancer.gov/about-cancer/causes-prevention/risk/alcohol/alcohol-fact-sheet | Haiku | OK (reviewed May 2, 2025) |
| https://www.cancer.gov/alcohol-fact-sheet | Haiku | OK. Serves the same fact sheet. |
| https://www.cancer.gov/policies/copyright-reuse | Haiku | OK |
| https://www.cancer.gov/publications/dictionaries/cancer-terms/def/{larynx, pharynx, mammography, mri, palpable, pap-test, transformation-zone, speculum, dysplasia, cervix, liquid-based-cytology, low-dose-ct-scan, ct-scan, pulmonary-nodule, pack-year} | Haiku | HTTP 200 but **no definition text**: the pages render with JavaScript, so only navigation came back |
| https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/{term}, the NCI Dictionary's data API | Opus (`curl`) | **OK** for: pap-test, transformation-zone, speculum, dysplasia, cervix, larynx, pharynx, low-dose-ct-scan, mammography, mri, biopsy, nodule, pelvic-exam, colposcopy, liquid-based-pap-test, uterus, vagina, rectum, ct-scan, spiral-ct-scan, helical-computed-tomography, radiologist, mammogram. **No match** for: pulmonary-nodule, palpable, liquid-based-cytology, lung-nodule, contrast-agent, breast-mri, esophageal-squamous-cell-carcinoma, gantry. Each definition is cited by its public `/def/<term>` URL. |
| https://visualsonline.cancer.gov/details.cfm?imageid=2705, 2704, 2703 | Haiku, then Opus (`curl`, `nslookup`) | **Unreachable**: DNS NXDOMAIN |
| https://www.cancer.gov/types/breast/mammograms-fact-sheet | Haiku | OK (updated Dec 2, 2025) |
| https://www.cancer.gov/types/breast/patient/breast-screening-pdq | Opus (`curl`) | 301 redirect to https://www.cancer.gov/types/breast/screening, which returned OK (updated Dec 2, 2025) |
| https://www.cancer.gov/types/cervical/pap-hpv-testing-fact-sheet | Haiku | OK. The page is "Cervical Cancer Screening" (updated Feb 13, 2025). |
| https://www.cancer.gov/types/cervical/hp/cervical-screening-pdq | Haiku | OK but **truncated** at about 40k of 100k characters. Only verbatim text before the cut is used; the subagent's summary of the rest is not. |
| https://www.ncbi.nlm.nih.gov/books/NBK470165/ (NCBI Bookshelf) | Haiku | **Unreachable**: reCAPTCHA interstitial, no content |
| https://www.cancer.gov/types/lung/hp/lung-screening-pdq | Haiku | OK but **truncated** at about 40k of 82k characters. Only verbatim text is used. |
| https://www.cancer.gov/types/lung/patient/lung-screening-pdq | Haiku | OK (updated May 24, 2024) |
| https://www.cancer.gov/about-cancer/diagnosis-staging/ct-scans-fact-sheet | Haiku | OK (reviewed Feb 8, 2024) |
| https://progressreport.cancer.gov/detection/lung_cancer | Haiku | OK (reviewed Apr 2025) |
| https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi (PubMed, `breast MRI contrast enhancement biopsy review[pt]`) | Opus (`curl`) | OK. 313 hits; top 5 summarized with esummary. |
| https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?id=30659696 | Opus (`curl`) | OK. Abstract of the review used for Fig 18.3.1. |

### Other limits
- **NCBI Gene** wasn't used: none of the figures makes a gene-level claim.
- **Only one PubMed review** (PMID 30659696) is cited. The PubMed MCP connector was not authenticated and wasn't used.
- The **NCI Visuals Online** records, the only allowed source that could confirm the Fig 18.3.1 white-dot note and the Schnall/NCI credit, could not be reached. Those claims stay **Not found**.
- Claims about a figure's layout and the visual-problem findings rest entirely on the blind descriptions. **No one viewed the images while writing this report.**
- Verdicts reflect page versions fetched on 2026-12-16.
