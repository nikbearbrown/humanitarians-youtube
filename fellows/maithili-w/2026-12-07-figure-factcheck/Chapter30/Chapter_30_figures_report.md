# Chapter 30 Figures: Caption vs. Blind Description, and Fact-Check Report

Inputs: `Chapter_30_figures_inventory.md` (captions and consistency findings) and `Chapter_30_figures_blind_descriptions.md` (descriptions written without the captions). Neither file was edited. Checked 2026-12-09.

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 30.2.1 Circulating Breast Tumor Cells (`29-1-1-1.jpg`) | Needs review | Match on colors, but no allowed source confirms the image's origin (patient blood sample) or its credit. The description reports several badly out-of-focus cells and no color key. | NCI Dict: circulating-tumor-cell, white-blood-cell, metastasis, nucleus; PMID 36494603, 36044866, 30799250 |
| 30.2.2 Time Series of Microtentacles (`29-1-1-2.jpg`) | Needs review | Match. The "frame every 10 seconds" and "lipid tether / microfluidic" method claims were not found. The image has no time stamps, labels or scale bar. | PMID 20924109, 26463706; NCI Dict: metastasis, circulating-tumor-cell, microfluidic-device |
| 30.3.1 Leveraging AI to Improve Cancer Detection (`29-2-3-1.jpg`) | Needs review | Match. However, the NCI press release gives 0.91 / 0.69 / 0.71 as **AUC ("accuracy")**, while the infographic labels the same numbers as **sensitivity**, and the caption says "more sensitive". The image also has a label mismatch ("Visual Appearance" vs "VISUAL INSPECTION") and a placeholder citation ("0(0)"). | cancer.gov press release 2019; cancer.gov infographic long description; NCI Dict: sensitivity, pap-test, acetic-acid, hpv, artificial-intelligence |
| 30.4.1 Xenograft Model of Prostate Cancer (`29-3-1-1.jpg`) | Needs review | Caption too brief to compare: it gives provenance only, no visual details. The image's identity ("wild-type cells… controls") was not found. The description shows a flat 2-D layer, not a 3-D organoid. No scale bar or channel key. | NCI Dict: organoid, xenograft, patient-derived-xenograft, fluorescence-microscopy; PMID 29311126, 38450798 |
| 30.4.2 Mesothelioma Microenvironment (`29-3-2-1.jpg`) | Needs review | Match, and the science claims are supported. Visual problems: a cropped-off SEM info/scale bar at the bottom edge, drying cracks in the substrate, and no scale bar. Credit not found. | PMID 33692175, 40422235, 29233763; NCI Dict: electron-microscope, mesothelioma, tumor-microenvironment |
| 30.4.3 Mobile Cancer Factories (`29-3-5-1.jpg`) | Needs review | Match (a compact organoid-like cluster). The central Sox10 claim was not found in any allowed source, and neither was "grown from a single mammary stem cell". No scale bar or key. | NCI Dict: organoid, stem-cell; NCBI Gene SOX10 (6663); PMID 38132479, 40254157, 33210256 |
| 30.5.1 Finding New Ways to Help the Immune System Fight Cancer (`29-4-1-1.jpg`) | Needs review | Match, and every caption claim is supported. Several infographic claims are only simplified (for example, NK "enzymes that form small holes"), and "from birth" was not found. Visual problem: the zoom box sits on the small intestine, but the zoomed panel's text is about colorectal cancer. | cancer.gov infographic long description; NCI Dict: dendritic-cell, macrophage, natural-killer-cell, cytotoxic-t-cell, adaptive-immunity, microbiome, oncolytic-virus; NCBI Gene PRF1; PMID 38326563, 41360986, 41135520, 31907401, 29634945, 40770084, 33766858, 40354071 |
| 30.6.1 Lipogenesis in Prostate Cancer (`29-5-3-1.jpg`) | Needs review | Match (red lipid signal, blue nuclei). The science claims are supported or simplified. The description reports heavy processing and oversaturation, halos, and unnaturally 3-D droplets. Credit not found. | NCBI Gene FASN (2194); PMID 25374912, 16778164, 33074407, 41009695, 35912181; NCI Dict: fatty-acid, nucleus |
| 30.7.1 Anti-Tumor Immune Response (`29-6-3-1.jpg`) | Needs review | Match on "3-D tumor rendering". The key content (cytotoxic T cells, HER2+ mouse model) cannot be seen and was not found. The image is a raw software screenshot with a truncated axis title ("…tion Y [um]") and cut-off tick labels. | PMID 38716075, 37261345, 38771260, 35062949; NCI Dict: pd-l1, her2-positive, radiation-therapy, cytotoxic-t-cell; NCBI Gene CD274, ERBB2 |
| 30.8.1 Treatment-Resistant Breast Cancer Cells (`29-7-1-1.jpg`) | Needs review | Match (red cluster within a blue/green tumor field). The general claim about slow-cycling cells resisting treatment is supported. The specific "AKT-low cells persist after combination chemotherapy" claim was not found in any review. No scale bar or key. | PMID 36835173, 39138145, 36757577; NCI Dict: estrogen-receptor-positive, akt, combination-chemotherapy, cell-cycle; NCBI Gene AKT1 |

**Overall:** 0 Pass, 0 Pass (simplified), 10 Needs review. No figure has an outright caption-vs-image conflict. Every figure fails the Pass bar for at least one of two reasons. First, a caption claim (usually image provenance or credit) is Not found, because the image records on NCI Visuals Online could not be reached (see Method limits). Second, the blind description reports a visual problem. Figure 30.3.1 is the most important item to fix: the same NCI numbers are reported as two different metrics.

Notes on the verdict labels:
- **Caption ↔ description marks:** *Shown* = the description reports it. *Not shown* = it cannot be seen in the image (which is not a conflict). *Conflicting* = the description reports something incompatible with the claim.
- **NCI Dictionary citations:** each one gives the public `/def/` URL. The dictionary pages build their text with JavaScript, so the definition text was fetched from NCI's own glossary API on cancer.gov (`webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>`). That API serves the same entry.
- **Image credits:** "Source: …" lines are listed as claims. None could be confirmed, because the image records (NCI Visuals Online) were unreachable. Search-result summaries named the same creators, but under the rules they cannot support a verdict, so the credits are marked Not found.

---

## Image file check

The inventory's chapter-figure paths were compared with the contents of `images/`.

| Inventory path | File in `images/` | Name + extension match | Size (inventory vs. local) |
|---|---|---|---|
| `/images/29-1-1-1.jpg` | `29-1-1-1.jpg` | Yes | 125,084 = 125,084 B |
| `/images/29-1-1-2.jpg` | `29-1-1-2.jpg` | Yes | 108,844 = 108,844 B |
| `/images/29-2-3-1.jpg` | `29-2-3-1.jpg` | Yes | 432,742 = 432,742 B |
| `/images/29-3-1-1.jpg` | `29-3-1-1.jpg` | Yes | 1,235,688 = 1,235,688 B |
| `/images/29-3-2-1.jpg` | `29-3-2-1.jpg` | Yes | 515,959 = 515,959 B |
| `/images/29-3-5-1.jpg` | `29-3-5-1.jpg` | Yes | 623,185 = 623,185 B |
| `/images/29-4-1-1.jpg` | `29-4-1-1.jpg` | Yes | 245,939 = 245,939 B |
| `/images/29-5-3-1.jpg` | `29-5-3-1.jpg` | Yes | 793,942 = 793,942 B |
| `/images/29-6-3-1.jpg` | `29-6-3-1.jpg` | Yes | 1,477,625 = 1,477,625 B |
| `/images/29-7-1-1.jpg` | `29-7-1-1.jpg` | Yes | 664,692 = 664,692 B |

- All 10 match exactly, including the `.jpg` extension and case. `file` reports every one as real JPEG data. `images/` holds no extra files.
- The blind-descriptions file uses the same 10 file names as its section headings.
- The inventory also names `/images/18-5-2.jpg`, `/images/30-1-2.png` and `/images/30-2-1.png`. These belong to the old classification content (now Chapter 17), not to this chapter. They are correctly absent from `images/`.

---

## Per-figure details

### Figure 30.2.1: Circulating Breast Tumor Cells (`29-1-1-1.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | A cluster of CTCs is shown in red | Shown in part. Five or six red-rimmed cells. The description calls the cells "scattered across the middle" rather than a tight cluster, and there is no key, so the identity can't be confirmed. |
| 2 | White blood cells are shown in green | Shown in part. One or two green-rimmed cells. |
| 3 | From the blood of a breast cancer patient | Not shown (not visible). |
| 4 | CTCs are a research focus and a target for new treatments | Not shown (concept). |
| 5 | Studying the adaptations and mutations that let CTCs metastasize could help block metastasis patient by patient | Not shown (concept). |
| 6 | Source: Min Yu (USC) / NCI | Not shown (no credit line in the image). |

The description also shows something the caption doesn't mention: blue nuclei in every cell.

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| CTCs are tumor cells in the blood | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/circulating-tumor-cell | "A cancer cell that breaks away from the original (primary) tumor and enters the bloodstream… A sample of blood can be used to detect circulating tumor cells" |
| CTCs occur as clusters and alongside immune cells | Supported | PMID 36494603 (Ring et al., Nat Rev Cancer 2023, review) | "Analysis of CTCs has revealed distinct biological phenotypes, including the presence of CTC clusters and the interaction between CTCs and immune or stromal cells, impacting metastasis formation" |
| White blood cells are immune cells found in blood | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/white-blood-cell | "A type of blood cell that is made in the bone marrow and found in the blood and lymph tissue. White blood cells are part of the body's immune system." |
| This specific sample came from a breast cancer patient's blood | Not found | Image record unreachable (Visuals Online) | Not applicable |
| CTCs are a key target for new treatments | Supported (simplified) | PMID 36044866 (Pereira-Veiga et al., Cell Rep 2022, review) | "…discuss the potential clinical relevance of these interactions as biomarkers or as targets for anti-metastatic therapies." |
| Studying CTC adaptations could support patient-by-patient strategies against metastasis | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/circulating-tumor-cell; PMID 36494603 | "Circulating tumor cells are being used as a biomarker in some types of cancer to help plan treatment"; "exploiting these developments to design future clinical tools for improving the diagnosis and treatment of cancer" |
| Metastasis = cancer cells spreading via the blood | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/metastasis | "cancer cells break away from the original (primary) tumor, travel through the blood or lymph system, and form a new tumor" |
| Source: Min Yu, USC / NCI | Not found | Image record unreachable. PMID 30799250 (a Yu commentary/review) confirms only that Min Yu is at USC: "Department of Stem Cell Biology and Regenerative Medicine, and USC Norris Comprehensive Cancer Center". It is not an image credit. | Not applicable |
| (Description) Blue structures are nuclei | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/nucleus | "the structure in a cell that contains the chromosomes" (the stain itself is not named in the caption) |

**Description issues:** several cells are badly out of focus. An unlabeled diagonal green band crosses the background. There is no scale bar or color key.

**Verdict: Needs review.** The image's origin and credit were not found, and the description reports visual problems.

---

### Figure 30.2.2: Time Series of Microtentacles on a Breast Tumor Cell (`29-1-1-2.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | A time-lapse series of one breast tumor cell | Shown. Nine near-identical cells in a 3 × 3 grid with small differences. The description itself says this "suggests a montage, a time series". |
| 2 | Microtentacles on the cell surface | Shown. "Many thin, hair-like filaments radiating outward from the ring." |
| 3 | A confocal frame taken every 10 seconds | Not shown (no time stamps). |
| 4 | Cells held by lipid tethers in microfluidic channels | Not shown. |
| 5 | Metastasis requires tumor cells to travel free-floating; tethering lets researchers study floating cells | Not shown (concept). |
| 6 | Source: Stuart S. Martin / NCI | Not shown. |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Microtentacles form on the surface of detached breast tumor cells | Supported | PMID 20924109 (Matrone, …, Martin SS, Cancer Res 2010, review) | "persistent microtubule stabilization promotes the formation of microtentacles on the surface of detached breast tumor cells and enhances metastatic potential." |
| Microtentacles are imaged by confocal microscopy | Supported | PMID 20924109, figure legend (PMC4232206 full text) | "Confocal microscopy of live GFP-labeled breast tumor cells shows that McTNs stimulate aggregation…" |
| A frame every 10 seconds | Not found | none | Not applicable |
| Lipid tethers on microfluidic channels | Not found | No review found. NCI Dict https://www.cancer.gov/publications/dictionaries/cancer-terms/def/microfluidic-device defines the device only. | Not applicable |
| Tumor cells travel free-floating during metastasis | Supported (simplified) | PMID 26463706 (Chakrabarti, …, Martin SS, Clin Cancer Res 2015, review); NCI Dict https://www.cancer.gov/publications/dictionaries/cancer-terms/def/metastasis | "In free-floating microenvironments, tumor cells form microtentacles…"; cancer cells "travel through the blood or lymph system". ("Require" is stronger than the sources say.) |
| Tethering technology improves the understanding of metastasis | Not found | none | Not applicable |
| Source: Stuart S. Martin / NCI | Not found | Image record unreachable (Martin is an author of PMIDs 20924109 and 26463706, but that is not an image credit) | Not applicable |

**Description issues:** no scale bar, labels, time stamps or channel key. The gold false color is uniform. These are not errors, but the "every 10 s" claim cannot be checked against the image.

**Verdict: Needs review.** The method claims were not found, and nothing in the image confirms the time series.

---

### Figure 30.3.1: Leveraging AI to Improve Cancer Detection (`29-2-3-1.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | The infographic shows AI being used to improve detection of cervical precancer | Shown. Title: "Leveraging AI to Improve Detection of Cervical Precancer". |
| 2 | An NCI study in Costa Rica | Shown. Intro: "an NCI study started 25 years ago in Costa Rica". |
| 3 | AVE was more sensitive than visual evaluation and Pap smear | Shown. "The sensitivity of this approach was 91%" vs 69% and 71%. |
| 4 | Source: NCI | Shown ("cancer.gov"). |

**Fact-check (caption claims and the infographic's own claims)**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| NCI developed an AI approach called automated visual evaluation | Supported | cancer.gov press release, https://www.cancer.gov/news-events/press-releases/2019/deep-learning-cervical-cancer-screening | "This artificial intelligence (AI) approach, called automated visual evaluation…" |
| The images came from a Costa Rica study | Supported | same | "an NCI archive of photos collected during a cervical cancer screening study that was carried out in Costa Rica in the 1990s" |
| AVE was **more sensitive** than the other methods | Not found as worded | same; NCI Dict https://www.cancer.gov/publications/dictionaries/cancer-terms/def/sensitivity | The press release reports **AUC**, not sensitivity: "Automated visual evaluation identified precancer with greater accuracy (AUC=0.91) than a human expert review (AUC=0.69) or conventional cytology (AUC=0.71)". The dictionary defines sensitivity as "how well a test can detect a specific disease… in people who actually have the disease". The cancer.gov long description (https://www.cancer.gov/media/1151721/long-description) does say "more sensitive", but it uses the same wording as the caption, so it is not independent support. |
| (Infographic) "The sensitivity… was 69%" / "71%" / "91%" | Contradicted (metric) | press release above | The same three numbers are given as AUC values (0.69, 0.71, 0.91), and AUC is a different measure from sensitivity. One of the two NCI products mislabels the metric. |
| "Visual evaluation" = expert review of cervical images | Supported (simplified) | press release | "…than a human expert review (AUC=0.69)" |
| Pap smear: cervical cells collected and examined under a microscope | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pap-test | "remove cells from the surface of the cervix… so they can be checked under a microscope… Also called Pap smear" |
| (Infographic) Deep learning was used on >60,000 cervical images | Supported | press release | "the research team used more than 60,000 cervical images"; "train a deep learning algorithm" |
| (Infographic) Study "started 25 years ago" | Supported (simplified) | press release | "carried out in Costa Rica in the 1990s" (≈25 years before 2019) |
| (Infographic) Women "followed for 7 years" | Not found | press release | The press release says "follow up that lasted up to 18 years". The 7-year window may be the analysis window, but it was not found. |
| (Infographic) Goal: an accurate, low-cost method for low- and middle-resource settings | Supported (simplified) | press release | "potential to be of particular value in low-resource settings… performed with minimal training" |
| (Infographic) Vinegar turns HPV-changed tissue white | Supported | press release; NCI Dict https://www.cancer.gov/publications/dictionaries/cancer-terms/def/acetic-acid; https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hpv | "applies dilute acetic acid to the cervix… looking for 'aceto whitening,' which indicates possible disease"; "An acid found in vinegar"; high-risk HPVs "can cause cell changes that become cancer" |
| (Infographic) 0.50 = no better than chance, 1.00 = perfect accuracy | Supported | press release | "An AUC of 0.5 indicates a test that is no better than chance, whereas an AUC of 1.0 represents a test with perfect accuracy" |
| (Infographic) Citation "Hu L, et al. J Natl Cancer Inst 2019 0(0):djy225" | Supported (incomplete) | press release | "Hu L, Schiffman M, et al. … Journal of the National Cancer Institute. Jan. 10, 2019. DOI: 10.1093/jnci/djy225". The "0(0)" is an advance-access placeholder. |
| AI definition | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/artificial-intelligence | "In medicine, the use of artificial intelligence may help improve cancer screening and diagnosis" |

**Description issues:** "Visual Appearance" (text) vs "VISUAL INSPECTION" (icon). Inconsistent bold or colon formatting. Placeholder citation "0(0)". Crowded leader lines. No misspellings.

**Verdict: Needs review.** The press release and the infographic give the same numbers as different metrics, the infographic has a label mismatch, and the citation is a placeholder. Suggested fix: write "more accurate (AUC 0.91 vs 0.69 and 0.71)" in the caption, or confirm sensitivity values from the primary paper.

---

### Figure 30.4.1: Xenograft Model of Prostate Cancer (`29-3-1-1.jpg`)

**Caption vs. description: Caption too brief to compare.** The caption names no colors, structures or layout. Its claims are about provenance and are all Not shown.

| # | Caption claim | vs. description |
|---|---|---|
| 1 | Wild-type human prostate cells from an organoid | Not shown. Cell identity can't be seen. The description shows a "dense layer of flat cultured cells", a 2-D monolayer rather than a 3-D organoid. This is not a conflict, because the cells could have been dissociated and plated. |
| 2 | An organoid is a man-made construct resembling an organ | Not shown (definition). |
| 3 | The cells came from a xenograft and serve as controls | Not shown. |
| 4 | Primary prostate tumor cells are injected into mice and extracted | Not shown. |
| 5 | Source: NIH | Not shown. |

**Fact-check (with the description as the main thing checked)**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| An organoid is a lab-made, organ-like construct | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/organoid | "A 3-dimensional, mini-organ-like structure made by growing a person's tumor cells or stem cells… in the laboratory" |
| A xenograft is a cross-species transplant | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/xenograft | "The transplant of an organ, tissue, or cells to an individual of another species." |
| Patient tumor cells are implanted in mice for study | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/patient-derived-xenograft; PMID 29311126 (Risbridger et al., CSH Perspect Med 2018, review) | "Tumor tissue that has been taken from a patient and implanted into mice for research purposes"; "recent advances in human patient-derived xenograft, organoid, and other explant models" for prostate cancer |
| These specific cells are wild-type xenograft-derived controls | Not found | Image record unreachable | Not applicable |
| Source: NIH | Not found | Image record unreachable | Not applicable |
| (Description) A fluorescence micrograph of stained cells | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/fluorescence-microscopy | "cells or tissue can be treated with a substance that contains a fluorescent dye" (the stains are not identified) |

**Description issues:** no scale bar or channel key. An unlabeled, very large, irregular blue nuclear mass at lower left. Edge cells cut off. The inventory also notes that the figure sits in text about glioblastoma PDX, so it fits the text loosely.

**Verdict: Needs review.** The caption is too brief to compare, and the image's identity was not found.

---

### Figure 30.4.2: Mesothelioma Microenvironment (`29-3-2-1.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | A human mesothelioma spheroid | Shown in part. "One large, roughly spherical or ovoid multicellular clump" (whether it is human mesothelioma can't be seen). |
| 2 | Formed ex vivo in 3-D tissue culture | Shown in part. The clump sits on a flat substrate. |
| 3 | Visualized by scanning electron microscopy | Shown. "A grayscale scanning-electron-microscope-style image". |
| 4 | Spheroids let researchers study the TME and drug penetration | Not shown (concept). |
| 5 | Source: Mitchell Ho, Kunio Nagashima / NCI | Not shown. |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Mesothelioma is studied with 3-D spheroids | Supported | PMID 33692175 (Shamseddin et al., Thorax 2021, review) | "spheroids and microfluidic chips have more recently been used to investigate the role of the three-dimensional environment in MPM" |
| Mesothelioma definition | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mesothelioma | "A benign (not cancer) or malignant (cancer) tumor affecting the lining of the chest or abdomen." |
| Spheroids model the TME and drug penetration | Supported | PMID 40422235 (Shah & D'Souza, Cells 2025, review); PMID 29233763 (Huang & Gao, J Control Release 2018, review) | "Three-dimensional multicellular tumor spheroids… capture essential features of tumor architecture, stromal interactions, and microenvironmental resistance… detailed evaluation of drug penetration"; "MCTS have also been widely exploited… for comprehensive study of drug efficacy, drug penetration" |
| …and how the TME affects drug killing of tumor cells | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tumor-microenvironment; PMID 40422235 | "the microenvironment can affect how a tumor grows and spreads"; "…cytotoxic response" |
| SEM imaging | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/electron-microscope | "uses electrons (instead of light) to produce an enlarged image" (no dictionary entry for *scanning* EM) |
| Source: Ho, Nagashima / NCI | Not found | Image record unreachable | Not applicable |

**Description issues:** a cropped-off SEM info/scale bar along the bottom edge (unreadable remnants). Drying-crack artifacts in the substrate. No scale bar. The inventory also notes that this is a spheroid image placed under "Advantages of PDX Models".

**Verdict: Needs review.** The description reports visual problems (cropped info bar, artifacts), and the credit was not found. The scientific claims themselves hold up.

---

### Figure 30.4.3: Mobile Cancer Factories (`29-3-5-1.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | Organoids are miniature, lab-grown organs | Not shown (definition). |
| 2 | An organoid grown from a single mammary stem cell | Shown in part. "A compact, roughly round cluster of cells" with an outer red layer and an inner green layer. Its single-cell origin can't be seen. |
| 3 | Sox10 controls whether cells become "factories" making copies and variants of themselves | Not shown (concept). |
| 4 | These features lead to metastasis and drug resistance in cancer cells | Not shown (concept). |
| 5 | Source: Geoffrey Wahl, Christopher Dravis / NCI | Not shown. |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Organoids are miniature organs grown in the lab | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/organoid | "A 3-dimensional, mini-organ-like structure made by growing… stem cells… in the laboratory" |
| Organoids can be grown from mammary stem cells | Supported (simplified) | PMID 40254157 (Zhang et al., J Genet Genomics 2025, review); PMID 33210256 (Sumbal et al., J Mammary Gland Biol Neoplasia 2020, review); NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/stem-cell | MaSCs are "endowed with self-renewal and multilineage differentiation capabilities… Emerging tools like… organoids"; "overview of the 3D cell culture and organoid techniques used in mammary gland biology". Growth from a *single* cell was not found. |
| A single gene, Sox10, controls the "factory" (stem-like, self-copying) state | Not found | NCBI Gene SOX10 (Gene ID 6663), https://www.ncbi.nlm.nih.gov/gene/6663; PMID 38132479 (Bahmad et al., 2023, review) | Only general support: "involved in the regulation of embryonic development and in the determination of the cell fate"; SOX10 "identified in various epithelial neoplasms, including breast… further research is imperative to elucidate its precise role". No review ties Sox10 to this mammary-cell switch. |
| Those features lead to metastasis and drug resistance | Supported (simplified) | PMID 40254157 | "the roles of breast cancer stem cells (BCSCs) in tumorigenesis and therapeutic resistance" |
| Source: Wahl, Dravis / NCI | Not found | Image record unreachable | Not applicable |

**Description issues:** many cells have dark interiors with no visible nucleus (possibly out of the focal plane). No scale bar or channel key.

**Verdict: Needs review.** The caption's central Sox10 claim was not found in any allowed source.

---

### Figure 30.5.1: Finding New Ways to Help the Immune System Fight Cancer (`29-4-1-1.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | Harnessing dendritic cells to activate T-cell immunity | Shown ("HARNESSING DENDRITIC CELLS TO ACTIVATE T-CELL IMMUNITY"). |
| 2 | Helping macrophages engulf cancer cells | Shown (heading, plus a drawing of a green cell wrapping a yellow one). |
| 3 | Engineering NK cells to target cancer | Shown. |
| 4 | Investigating the gut microbiome's role in immunity | Shown (panel "The Gut Microbiome's Important Role in Immunity"). |
| 5 | Targeting the microbiome for cancer therapy | Shown (banner and three columns). |
| 6 | Source: NCI | Shown ("cancer.gov"). |

**Fact-check (caption claims, then the infographic's own text)**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| The infographic covers these five themes | Supported | cancer.gov long description, https://www.cancer.gov/media/1151671/long-description | "Researchers are: tapping into the innate immune system by harnessing dendritic cells…, helping macrophages engulf cancer cells, and engineering natural killer cells…" (provenance only; same wording as the caption) |
| Dendritic cells activate T-cell immunity | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dendritic-cell; PMID 38326563 (Heras-Murillo et al., Nat Rev Clin Oncol 2024, review) | "boosts immune responses by showing antigens on its surface to other cells of the immune system"; "DCs can promote the activation of potent antitumour T cells" |
| Macrophages engulf cancer cells, and some cancer cells display proteins that block this | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/macrophage; PMID 41360986 (Veillette et al., Nat Rev Cancer 2026, review) | "surrounds and kills microorganisms, removes dead cells"; "blocking of inhibitory phagocytic checkpoints, most prominently… SIRPα and its ligand CD47, is a promising therapeutic approach… However, concerns about limited efficacy and toxicities… diminished enthusiasm" |
| Engineering NK cells to kill cancer better | Supported | PMID 41135520 (Biederstädt & Rezvani, Cancer Cell 2025, review); PMID 31907401 (Shimasaki et al., Nat Rev Drug Discov 2020, review) | "leveraging precision gene editing to enhance effector function"; "genetic modification of NK cells can greatly increase their antitumour activity" |
| (Infographic) NK cells "kill… by releasing enzymes that form small holes" | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/natural-killer-cell; NCBI Gene PRF1 (Gene ID 5551), https://www.ncbi.nlm.nih.gov/gene/5551 | "has granules… with enzymes that can kill tumor cells"; perforin "forms membrane pores that allow the release of granzymes". The pore-former, perforin, is not itself the enzyme. |
| (Infographic) Most immunotherapies focus on cytotoxic T cells of the adaptive system | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cytotoxic-t-cell; https://www.cancer.gov/publications/dictionaries/cancer-terms/def/adaptive-immunity | "can kill certain cells, including… cancer cells… a type of lymphocyte"; adaptive immunity "involves specialized immune cells". "Most" was not found. |
| (Infographic) Innate immunity is nonspecific | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/innate-immunity | "the first response of the body's immune system to a harmful foreign substance" |
| Gut microbiome's role in immunity | Supported | PMID 29634945 (Gopalakrishnan et al., Cancer Cell 2018, review); NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/microbiome | "an understanding of the microbiome's influence on immune responses and cancer is key" |
| (Infographic) Microbes educate the immune system "from birth" | Not found | none | No fetched source covers early-life immune education. |
| (Infographic) Gut bacteria implicated in some cancers (for example colorectal) via inflammation or immune suppression | Supported (simplified) | PMID 40770084 (Xie et al., Cell Mol Immunol 2025, review); PMID 33766858 (Sepich-Poore et al., Science 2021, review) | "an altered gut microbiota enriched with pathogenic bacteria can actively promote immune evasion and disrupt antitumor immunity"; "the number of microbes known to directly cause carcinogenesis remains small". The colorectal example itself was not found in the fetched text. |
| (Infographic) Microbes influence responses to immunotherapy and chemotherapy, and toxicity | Supported | PMID 40354071 (Fernandez et al., JAMA 2025, review); PMID 29634945 | "may affect… cancer treatment response, and cancer treatment-related adverse effects"; "modulating the gut microbiome may affect responses to numerous forms of cancer therapy" |
| Targeting the microbiome: adding bacteria, antibiotics, diet, metabolites | Supported | PMID 40770084 | "antimicrobial intervention, probiotics, prebiotics/dietary modifications, microbial metabolites, phage therapy, and fecal microbiota transplantation" (PMID 40354071 adds that broad-spectrum antibiotics *before* immunotherapy are associated with poorer survival) |
| (Infographic) "Bugs as drugs": engineered bacteria and viruses | Supported (simplified) | PMID 33766858; NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/oncolytic-virus | microbes are "engineerable to treat metastases"; "infects and lyses (breaks down) cancer cells… made in the laboratory by changing other viruses" |

**Description issues:** the zoom box highlights the **small intestine**, but the zoomed panel's text is about **colorectal** cancer. The gut-panel cells and bacteria are unlabeled, and the multicolored dot spray is unexplained. Text wraps raggedly around the drawings. No misspellings. The inventory also notes that the figure fits its text loosely ("Carcinogenic Mechanisms").

**Verdict: Needs review.** There is a visual-location problem, one infographic claim was not found, and several claims are only simplified.

---

### Figure 30.6.1: Lipogenesis in Prostate Cancer (`29-5-3-1.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | Increased lipogenesis (fatty acids) shown in red | Shown. "Dense, dark red-brown granules and blobs" in the cytoplasm, plus round red droplets. |
| 2 | In prostate cancer cells | Not shown (cell type can't be seen). |
| 3 | The nucleus is stained blue | Shown. "Pale lavender/light blue oval nucleus". |
| 4 | Lipids store energy during the spread of cancer | Not shown (concept). |
| 5 | Disrupting lipogenesis or lipogenic oncoproteins could block metastasis | Not shown (concept). |
| 6 | Source: Subhamoy Dasgupta / NCI | Not shown. |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Lipogenesis = formation of fatty acids | Supported | NCBI Gene FASN (Gene ID 2194), https://www.ncbi.nlm.nih.gov/gene/2194; PMID 25374912 (Wu et al., Am J Clin Exp Urol 2014, review) | "catalyze the synthesis of palmitate… into long-chain saturated fatty acids"; "With respect to lipogenesis… the de novo fatty acid synthesis enzyme, fatty acid synthase (FASN)". (There is no NCI Dictionary entry for "lipogenesis".) |
| Lipogenesis is increased in prostate cancer | Supported | PMID 25374912 | "Alterations in prostate lipid metabolism include upregulation of several lipogenic enzymes" |
| Lipids act as energy stores during cancer spread | Supported (simplified) | PMID 33074407 (Petan, Rev Physiol Biochem Pharmacol 2023, review); NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/fatty-acid | "Cancer cells employ lipid droplets to ensure energy production… to match lipid supply with the requirements for cancer cell survival, growth, and metastasis"; "used by the body for energy" |
| Disrupting lipogenesis or lipogenic oncoproteins could block metastasis | Supported (simplified) | PMID 16778164 (Kuhajda, Cancer Res 2006, review); PMID 41009695 (Parupathi et al., IJMS 2025, review); PMID 35912181 (Zhao et al., Front Oncol 2022, review) | "its inhibition is selectively cytotoxic to human cancer cells"; "Crosstalk between lipid metabolism and the tumor microenvironment further promotes… metastasis… preclinical and clinical advances in inhibiting FASN, SREBP1"; "potential therapies targeting the SREBP-1-regulated pathway… against tumor progression". (Blocking *metastasis* specifically is a hypothesis, which the caption's "could potentially" acknowledges.) |
| Nucleus stained blue | Supported (simplified) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/nucleus | definition of the nucleus (the stain itself is not named) |
| Source: Dasgupta / NCI | Not found | Image record unreachable | Not applicable |

**Description issues:** the image looks heavily processed or oversaturated, with pale halos around the red granules and glowing nuclear edges. Some droplets look shaded and 3-D, unlike the rest of the image. There are blurry background spots and no scale bar.

**Verdict: Needs review.** The description reports processing artifacts, and the credit was not found.

---

### Figure 30.7.1: Anti-Tumor Immune Response (`29-6-3-1.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | Transparent tumor tomography: 3-D imaging of the TME at single-cell resolution | Shown in part. "A 3D volume rendering of a large tissue specimen" with µm axes. The resolution and method can't be confirmed. |
| 2 | From a mouse model of HER2-positive breast cancer | Not shown. |
| 3 | Cytotoxic T cells attacking the tumor | Not shown. The description sees a pink core, blue vessel-like networks and orange fibers, with no key and no identifiable T cells. This is not a conflict, but the key claim can't be seen. |
| 4 | After radiation plus PD-L1 blockade | Not shown. |
| 5 | Source: Steve Seung-Young Lee / NCI | Not shown. |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Tissue-clearing 3-D imaging shows tumors at single-cell resolution | Supported (simplified) | PMID 38716075 (Takahashi-Yamashiro & Miyazono, Ups J Med Sci 2024, review); PMID 37261345 (Almagro & Messal, Front Immunol 2023, review) | "This method enables us to detect cancer metastatic foci with single-cell resolution at whole mouse body/organ level"; "Tissue clearing enables high-resolution imaging of large samples… stromal and immune infiltration, vascularization" |
| The technique name "transparent tumor tomography" | Not found | No review found | Not applicable |
| A HER2-positive breast cancer mouse model | Not found (specific); general terms Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/her2-positive; https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mouse-model; NCBI Gene ERBB2 (2064) | "Cancers that may be HER2 positive include breast…"; "Amplification and/or overexpression of this gene has been reported in numerous cancers, including breast" |
| Cytotoxic T cells attack tumors | Supported | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cytotoxic-t-cell | "can kill certain cells, including… cancer cells" |
| Radiation plus PD-L1 blockade drives an antitumor T-cell response | Supported (simplified) | PMID 38771260 (Wang et al., J Exp Med 2024, review); PMID 35062949 (Yi et al., Mol Cancer 2022, review); NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pd-l1; NCBI Gene CD274 (29126) | "Radiotherapy reprograms the tumor microenvironment… ultimately enhance adaptive immunity… Blockade of the PD-1/PD-L1 axis… extensively investigated in combination with radiotherapy"; "α-PD-1/PD-L1 plus… radiotherapy… have superior antitumor efficacies"; "keeps T cells from killing the PD-L1-containing cells" |
| Source: Lee / NCI | Not found | Image record unreachable | Not applicable |

**Description issues:** a truncated axis title ("…tion Y [um]"). Cut-off tick labels ("0", "000", a clipped bottom label). No left-axis title. "um" instead of "µm". It is a raw 3-D-software screenshot with no color key.

**Verdict: Needs review.** There is garbled or truncated text in the image, the key content can't be seen, and the technique name and model were not found.

---

### Figure 30.8.1: Treatment-Resistant Breast Cancer Cells (`29-7-1-1.jpg`)

**Caption vs. description:** Match

| # | Caption claim | vs. description |
|---|---|---|
| 1 | A cluster of slow-cycling breast cancer cells in red | Shown. "One round patch of red signal… a cluster of about 8–12 cells". |
| 2 | Within a human ER+ primary breast tumor | Shown in part. A dense tissue section with a stromal band. ER status can't be seen. |
| 3 | Cell nuclei in blue | Shown. |
| 4 | Rapidly cycling cancer cells in green | Shown in part. Green is a network across most of the field plus speckles inside nuclei. This is consistent with most cells cycling, but there is no key. |
| 5 | Slowly proliferating cells resist treatment | Not shown (concept). |
| 6 | AKT-low cells persist after combination chemotherapy and drive progression | Not shown. |
| 7 | Source: Kabraji, Ramaswamy / NCI | Not shown. |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Tumors contain slowly proliferating cells that resist treatment | Supported | PMID 36835173 (Lindell et al., IJMS 2023, review); PMID 39138145 (He et al., STTT 2024, review) | "QCCs avoid most chemotherapies… QCCs lead to drug resistance and tumor recurrence"; "a quiescent or slow-cell-cycle reversible state… ultimately leading to treatment resistance and cancer recurrence" |
| These cells contribute to progression or relapse | Supported (simplified) | PMID 36757577 (Francescangeli et al., Cancer Metastasis Rev 2023, review) | "Cancer cell dormancy (or quiescence) is… tightly linked to the tumor's ability to survive cytotoxic challenges, metastasize" |
| **AKT-low** cells persist after combination chemotherapy | Not found | PubMed review searches for AKT with slow-cycling or quiescent cells returned no relevant review. Background only: NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/akt; NCBI Gene AKT1 (207); NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/combination-chemotherapy | "A group of enzymes involved in several processes related to cell growth and survival"; "The PI3K/AKT signalling pathway is crucial for tumor cell survival"; "Treatment using more than one anticancer drug." |
| ER+ tumor | Supported (definition) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/estrogen-receptor-positive | "Describes cells that have a protein that binds to the hormone estrogen." |
| Slow vs. rapid cycling | Supported (definition) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cell-cycle | "The process a cell goes through each time it divides." |
| "Invasive breast cancer" | Supported (definition) | NCI Dict, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/invasive-breast-cancer | "Cancer that has spread from where it began in the breast to surrounding normal tissue." |
| Source: Kabraji, Ramaswamy / NCI | Not found | Image record unreachable | Not applicable |

**Description issues:** no scale bar or channel key, and the red patch is unlabeled. Otherwise "no visual errors, duplications or impossible shapes".

**Verdict: Needs review.** The caption's central AKT-low claim and the credit were not found.

---

## Chapter-level notes (from the inventory)

1. **Leftover `29-` file prefix.** This chapter was Chapter 29 until commit `47dacbd` ("audit restructuring", 2026-06-29). The filenames are a leftover, not broken links.
2. **Numbering scheme.** Figures are numbered `30.<page>.<n>` (commit `dd05398`). The middle number is the page, not the `##` subsection, so numbers and headings often look alike but don't line up. For example, Figure 30.4.3 sits in §30.4.5 and Figure 30.3.1 in §30.3.3. This follows the scheme but may confuse readers. There are no numbering gaps or duplicates. Pages 30.1 and 30.9 have no figures.
3. **No in-text figure references.** None of the 10 figures is cited in the body text, which matches the book's style. There are no dangling references now. The old "Figure 2 illustrates… PubMed publications 1990–2022" reference (later "Figure 29.3" and "Figure 30.3") was removed in `224ef65`. That publication-growth chart was never imported, and no image exists for it.
4. **Loose fit between figures and text** (flagged in the inventory):
   - 30.4.1 sits in text about glioblastoma PDX, and its caption is about organoid-derived control cells.
   - 30.4.2 is a mesothelioma *spheroid* placed under "Advantages of PDX Models".
   - 30.5.1 is mostly about innate immunotherapy, placed under "Carcinogenic Mechanisms".
5. **Caption text has not changed** since it was first added in March 2026 (`6f7c9b6`…`599a172`), apart from renumbering. No captions are duplicated or near-duplicated.
6. **No figures lost for this chapter.** The current Chapter 30 has never lost a figure in any merge (including `dba47eb` and `d69fbd8`) or ordinary commit. All 24 branch tips carry the same 10 references.
7. **Two figures dropped from the old classification pages, which now belong to Chapter 17.** Merge `dba47eb` took the audit2026 copy of the pages, which predated these two figures, so both were lost:
   - **"Figure 30.1: Tumor Grading System"**: `/images/30-1-2.png`, added in `0ab63c8` to the old `Chapter30/2_Histopathological_Classification.mdx`.
   - **"Figure 30.2: TNM Staging System"**: `/images/30-2-1.png`, added in `a56a887` to the old `Chapter30/3_Anatomical_Classification.mdx`.

   Both image files are still in `public/images/` but nothing references them. Raise this in the **Chapter 17** audit. Their captions were not fact-checked here.
8. **Other old Chapter 30 images.**
   - `30-1-3-1.jpg` and `30-2-4-1.jpg` came through the move and are used in Chapter 17.
   - `/images/18-5-2.jpg` ("Figure 18.3: Gleason Scoring") was removed on purpose in `29f9916`. The audit log records it as a copy-paste duplicate from Chapter 18.
   - None of these affect the current Chapter 30.

---

## Method limits

- **NCI Visuals Online could not be reached.** `visualsonline.cancer.gov` returns NXDOMAIN (DNS failure) from this machine and from the WebFetch tool (`getaddrinfo ENOTFOUND`). The image records for 9 of the 10 figures live there. Without them, provenance and credit lines (patient source, wild-type controls, imaging intervals, creator names) could not be checked, and they are marked **Not found**. Web-search summaries quoted text from those pages, but under the rules that text was **not** used as evidence. If the host comes back, re-checking those records would likely resolve many of the Not found items.
- **NCI Dictionary rendering.** The `/def/` pages returned HTTP 200 but serve the definition through JavaScript, so the HTML held no definition text. The definition text was fetched from NCI's glossary API on cancer.gov (`webapis.cancer.gov`), which serves the same dictionary entries. Each citation gives the public `/def/` URL.
- **Terms not in the NCI Dictionary (404):** scanning-electron-microscope, spheroid, gut-microbiome, lipogenesis, confocal-microscopy, automated-visual-evaluation, wild-type, deep-learning, visual-inspection-with-acetic-acid, immune-checkpoint-blockade-therapy, checkpoint-inhibitor. Dictionary keyword searches for spheroid, lipogenesis, "scanning electron", confocal, "tumor-associated macrophage", time-lapse, "fatty acid synthase", "visual inspection", "deep learning", SOX10 and three-dimensional also found no entry.
- **PubMed scope.** Searches used `review[pt]`. Evidence comes from **abstracts** (efetch), plus PMC full text for two Martin-lab reviews (PMC4232206, PMC4905577), which I read as part of those reviews. Primary research papers (for example Hu et al. 2019 JNCI, the AVE study) were deliberately not used, which is why the AVE sensitivity-vs-AUC question stays open.
- **Two dceg.cancer.gov / cancer.gov pages** were fetched as possible sources for 30.3.1. Neither gave sensitivity figures, and neither was used as evidence.
- **Images were not viewed in this step.** Comparisons rely on the blind descriptions and the inventory, as instructed.
- **The cancer.gov infographic pages** (30.3.1, 30.5.1) contain only a "View and Print Infographic" link. Their long-description pages repeat the caption wording, so they confirm provenance only and are not independent support.

### Access log

**Web searches (WebSearch, restricted to cancer.gov). Used only to find candidate URLs.**
1. `"Circulating Breast Tumor Cells" Min Yu NCI image`. Found Visuals Online IDs 10538 and 10600.
2. `Leveraging AI to Improve Detection of Cervical Precancer infographic automated visual evaluation`. Found the cancer.gov infographic, its long description, the 2019 press release, the DCEG 2021 page and Cancer Currents 2022.
3. `"Finding New Ways to Help the Immune System Fight Cancer" infographic`. Found the cancer.gov infographic, its long description and Visuals Online 12337.
4. `NCI Visuals Online "Xenograft Model of Prostate Cancer" OR "Mesothelioma Microenvironment" OR "Mobile Cancer Factories"`. Found Visuals Online 11855, 9866 and 10556.
5. `NCI Visuals Online "Lipogenesis in Prostate Cancer" OR "Anti-Tumor Immune Response" OR "Treatment-Resistant Breast Cancer Cells"`. Found Visuals Online 10515, 10589 and 10574.

**Could not be reached**

| URL | Result |
|---|---|
| https://visualsonline.cancer.gov/ and `/search.cfm?keyword=microtentacles` (curl, https and http) | Could not resolve host (NXDOMAIN) |
| https://visualsonline.cancer.gov/details.cfm?imageid=10538, 10600, 11855, 9866, 10556, 12337, 10515, 10589, 10574 (WebFetch) | `getaddrinfo ENOTFOUND` |

**cancer.gov pages fetched (curl, HTTP 200)**
- https://www.cancer.gov/research/improve-detection-of-cervical-precancer-leveraging-ai-infographic
- https://www.cancer.gov/media/1151721/long-description
- https://www.cancer.gov/news-events/press-releases/2019/deep-learning-cervical-cancer-screening
- https://www.cancer.gov/research/help-immune-system-fight-cancer-infographic
- https://www.cancer.gov/media/1151671/long-description
- https://www.cancer.gov/types/cervical/hp/cervical-screening-pdq (no AVE content found)
- https://dceg.cancer.gov/news-events/news/2021/ai-cervix (no metric content)
- https://www.cancer.gov/news-events/cancer-currents-blog/2022/artificial-intelligence-cancer-imaging (no metric content)

**NCI Dictionary `/def/` pages (HTTP 200, JavaScript shell without definition text).** All under https://www.cancer.gov/publications/dictionaries/cancer-terms/def/:

circulating-tumor-cell, white-blood-cell, metastasis, liquid-biopsy, organoid, xenograft, patient-derived-xenograft, mesothelioma, scanning-electron-microscope, spheroid, dendritic-cell, macrophage, natural-killer-cell, cytotoxic-t-cell, innate-immunity, adaptive-immunity, microbiome, gut-microbiome, immunotherapy, pd-l1, immune-checkpoint-inhibitor, her2-positive, estrogen-receptor-positive, er-positive, akt, lipogenesis, fatty-acid, confocal-microscopy, pap-test, artificial-intelligence, precancerous, automated-visual-evaluation, tumor-microenvironment, combination-chemotherapy, stem-cell, wild-type, t-cell, antigen, deep-learning, hpv, acetic-acid, visual-inspection-with-acetic-acid, fluorescence-microscopy, enzyme, natural-killer-cell-therapy, dendritic-cell-vaccine, lipid, cell-cycle.

**NCI glossary API (cancer.gov), `https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>`**
- **200:** circulating-tumor-cell, white-blood-cell, metastasis, liquid-biopsy, organoid, xenograft, patient-derived-xenograft, mesothelioma, dendritic-cell, macrophage, natural-killer-cell, cytotoxic-t-cell, innate-immunity, adaptive-immunity, microbiome, immunotherapy, pd-l1, immune-checkpoint-inhibitor, her2-positive, estrogen-receptor-positive, er-positive, akt, fatty-acid, pap-test, artificial-intelligence, precancerous, tumor-microenvironment, combination-chemotherapy, stem-cell, t-cell, antigen, hpv, acetic-acid, fluorescence-microscopy, lipid, cell-cycle, nucleus, radiation-therapy, chemotherapy, drug-resistance, biomarker, breast-cancer, prostate-cancer, cervical-cancer, sensitivity, cytology, metabolite, antibiotic, probiotic, oncolytic-virus, enzyme, mouse-model, mammary-gland, primary-tumor, invasive-breast-cancer.
- **404:** scanning-electron-microscope, spheroid, gut-microbiome, lipogenesis, confocal-microscopy, automated-visual-evaluation, wild-type, deep-learning, visual-inspection-with-acetic-acid, immune-checkpoint-blockade-therapy, checkpoint-inhibitor.
- **Search endpoint** (`/Terms/search/…/<q>?matchType=Contains`), all 200:

  | Query | Hits |
  |---|---|
  | spheroid, lipogenesis, "scanning electron", confocal, "tumor-associated macrophage", time-lapse, "fatty acid synthase", "visual inspection", "deep learning", SOX10, three-dimensional | 0 each |
  | slow | 2 (irrelevant) |
  | microfluidic | 1 (microfluidic-device) |
  | "electron microscope" | 1 (electron-microscope) |
  | "machine learning" | 1 |
  | "cervical intraepithelial" | 1 |
  | HER2 | 8 |

**NCBI Gene (E-utilities esearch + esummary, all 200)**
- SOX10 (6663)
- AKT1 (207)
- CD274 (29126)
- ERBB2 (2064)
- FASN (2194)
- SREBF1 (6720)
- PRF1 (5551)

**PubMed (E-utilities). Every query had `AND review[pt]` appended. PMIDs returned:**
1. circulating tumor cell clusters metastasis: 40850976, 36494603, 27779656, 35856896, 36044866, 30799250
2. circulating tumor cells therapeutic target metastasis: 36076302, 39389953, 39317708, 39992721, 41044624, 33462499
3. microtentacles circulating tumor cells: 20924109, 42193152
4. automated visual evaluation cervical: 6 irrelevant hits
5. artificial intelligence cervical cancer screening images: 39297572, 31791846, 37459457, 42380812, 37811597, 41241582
6. patient-derived organoids xenograft prostate cancer: 38920635, 29311126, 35322860, 38450798, 36428741, 37166213
7. mesothelioma spheroids: 39539262, 33692175, 32269966, 23550710, 25015866, 27898753
8. tumor spheroids drug penetration microenvironment: 37533100, 40422235, 29233763, 39376603, 39850799, 41043589
9. SOX10 breast cancer mammary: 40107901, 42745876, 41224418, 40826431, 38132479, 40511655
10. lipogenesis prostate cancer: 40846043, 22845413, 36151426, 22503963, 40647540, 27303918
11. transparent tumor tomography OR tissue clearing tumor microenvironment imaging: 6 irrelevant hits
12. radiotherapy PD-L1 blockade combination: 35062949, 38771260, 39014460, 40547025, 37595586, 37056572
13. slow-cycling cancer cells breast AKT: **0 results**
14. dendritic cells cancer immunotherapy: 38326563, 39920276, 35053338, 34830221, 31013796, 32508825
15. macrophage phagocytosis CD47 cancer: 35978372, 41360986, 41514569, 39194679, 41329478, 35756848
16. engineered natural killer cells cancer: 41135520, 31907401, 34983953, 36416736, 38951879, 33933160
17. gut microbiome cancer immunotherapy: 33766858, 33674230, 38969161, 40770084, 40354071, 29634945
18. mammary stem cells organoids: 33459801, 33210256, 40254157, 34078471, 31592020, 34850398
19. SOX10 mammary stem cell plasticity: 32025858 (irrelevant)
20. SOX10 triple-negative breast cancer: pathology reviews only
21. tumor dormancy slow-cycling breast cancer chemotherapy resistance: **0 results**
22. quiescent cancer cells therapy resistance: 39138145, 36757577, 36835173, 32503256, 32754274, 39594777
23. tissue clearing three-dimensional imaging cancer: 36697871, 38716075, 27704211, 36773599, 37261345, 38212641
24. microtentacles tubulin detyrosination metastasis: 38805123
25. lipid metabolism prostate cancer metastasis: 35941408, 37203395, 34463264, 41063167, 32358634, 41009695
26. fatty acid synthase prostate cancer: 40846043, 14689581, 15663990, 16778164, 25374912, 22015690
27. circulating tumor cells breast cancer white blood cells clusters: 41324820, 42450242, 34150621
28. SREBP lipogenesis cancer therapy: 29784041, 38036934, 35912181, 38256181, 23859617, 41274355
29. lipid droplets energy storage cancer metastasis: 33074407, 41192632, 41596564, 38325881, 42652095
30. AKT quiescence dormant cancer cells: 31624492 (miRNA; not relevant)
31. SOX10 neural crest-like state cancer plasticity: **0 results**
32. microtentacles: 38805123, 35203300, 42193152, 20924109, 26463706, 34944858
33. cervical cancer screening automated visual evaluation deep learning cervigram: **0 results**

**Abstracts fetched (efetch)**
- 36494603, 30799250, 36044866, 20924109, 38805123, 39297572, 37811597, 29311126, 38450798, 39539262, 33692175, 40422235, 29233763, 40254157, 33210256, 38132479, 37203395, 25374912, 16778164, 35912181, 41009695, 38716075, 37261345, 38771260, 35062949, 36835173, 36757577, 39138145, 38326563, 41360986, 41135520, 31907401, 33766858, 29634945, 40770084, 40354071, 41324820, 34150621
- 33462499, 38325881, 33074407, 26463706

**PMC full text (efetch db=pmc, 200):** PMC4232206 (PMID 20924109), PMC4905577 (PMID 26463706).

**Local files read:** `Chapter_30_figures_inventory.md`, `Chapter_30_figures_blind_descriptions.md`, plus a directory listing and the `file` type check of `images/`.
