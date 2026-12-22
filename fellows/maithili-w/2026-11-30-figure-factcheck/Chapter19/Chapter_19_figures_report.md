# Chapter 19 Figures: Caption vs. Description Comparison and Fact-Check

- **Inputs:** `Chapter_19_figures_inventory.md` (captions, consistency findings) and `Chapter_19_figures_blind_descriptions.md` (descriptions written without the captions). Neither file was edited.
- **Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, and PubMed review articles. NCBI Bookshelf could not be reached, and NCBI Gene was not needed because no caption makes a gene-level claim (see Method limits).
- **Rules:** every verdict rests on text fetched from an allowed source. The two web searches were used only to find candidate URLs. A claim marked "Not found" means no fetched allowed text supported or contradicted it. It does not mean the claim is false.
- **Date:** 2026-12-01

## Summary

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 19.2.1 (`19-2-2.png`) CT vs. radiography | **Needs review** | **Conflict.** The X-ray beam is drawn running from head to waist, which could not produce the frontal chest film shown below it. 7 slice planes are drawn but only 5 slices are shown. The 3D box has ribs outside it and duplicate rib-like arcs. The claim of "superior spatial resolution" for CT/MRI/PET is Not found. "Limiting soft-tissue characterization" is Not found. | NCI CT fact sheet; NCI Dictionary [CT scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ct-scan), [x-ray](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/x-ray), [MRI](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mri), [PET scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pet-scan); PMID 39831206 |
| 19.3.1 (`19-3-2.png`) Sentinel node biopsy | **Needs review** | **Conflict.** The "Sentinel node- removed" label points to the tumor site, and the sentinel node is missing from Step 3. Lymph nodes are drawn inside the breast; NCI says breast cancer spreads first to the axilla. The arrow "Cancer cells present → further lymph node dissection" is stated without qualification, but NCI says the surgeon "may" remove more nodes and that SLNB alone was sufficient in a trial of women with 1–2 positive nodes. There is also a stray hyphen. | NCI SLNB fact sheet; NCI Dictionary [sentinel lymph node](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/sentinel-lymph-node), [sentinel lymph node biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/sentinel-lymph-node-biopsy), [lymph node dissection](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/lymph-node-dissection), [pathologist](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pathologist); PMID 33353365 |
| 19.3.3 (`19-3-3.png`) Cell block | **Needs review** | **Match**, but the figure has a misspelled label ("In Situ Hybritization"). The section ribbon peels off the block face instead of being cut, and the connector lines are unclear. "Exfoliation" and the claim that these techniques were "previously available only" to histology are Not found. | PMIDs 38343761 (PMC10858773), 29909418, 30539451, 38805049 (PMC11522159); NCI Dictionary [aspiration](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/aspiration), [fine-needle aspiration biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/fine-needle-aspiration-biopsy), [cytology](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cytology), [immunohistochemistry](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/immunohistochemistry) |
| 19.3.4 (`19-3-4.png`) Specimen to slide | **Needs review** | **Match**, but the figure has drawing problems: stray marks on the ruler numerals, a black-inked "block" stuck on the specimen, and square sections floating while the one on the slide is round. Several claims are Not found: deparaffinization/rehydration, cultures and IHC being impossible after fixation, measuring the specimen, and the need for consultation. Some claims are Supported (simplified): the 6–24 h window and 3–5 µm thickness. | PMIDs 30158787 (PMC6097380), 10895825, 19886755 (PMC2891300), 24926080, 24406626, 30539451, 33512128, 38805049 (PMC11522159), 34859397; NCI Dictionary [margin](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/margin), [flow cytometry](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/flow-cytometry), [histology](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/histology) |
| 19.4.1 (`18-4-3.jpg`) Circulating tumor cells | **Needs review** | **Match** on colours (red-rimmed cells, green cells). The source page (NCI Visuals Online) could not be reached, so the red = CTC / green = WBC assignment, the breast-cancer origin, and the credit are Not found. Visual problems: blur, unexplained blue nuclear signal and diagonal bands, no scale bar. The filename comes from Chapter 18. | NCI Dictionary [circulating tumor cell](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/circulating-tumor-cell), [white blood cell](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/white-blood-cell), [metastasis](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/metastasis), [liquid biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/liquid-biopsy); PMIDs 36494603 (PMC9734934), 27779656 (PMC5117994) |

**Result: 0 Pass, 0 Pass (simplified), 5 Needs review.** Every figure's blind description lists at least one garbled, misspelled or visual problem, so none can pass under the stated rule even where all the claims check out.

### Verdict key
- **Claim status (caption vs. description):** Shown / Not shown / Conflicting
- **Fact-check:** Supported / Supported (simplified) / Contradicted / Not found
- **Classification:** Match / Caption too brief to compare / Conflict
- **Figure verdict:** Pass / Pass (simplified) / Needs review

---

## Figure 19.2.1: Two-Dimensional Projection vs. Cross-Sectional Volumetric Imaging (`19-2-2.png`)

**Classification: Conflict.** **Verdict: Needs review.**

### A. Caption claims vs. description

| # | Caption claim | Status | Basis in description |
|---|---|---|---|
| C1 | Conventional radiography projects all tissue depths onto a single 2D plane, superimposing structures | **Conflicting** | The figure is labelled "Single 2D Projection" and shows a beam reaching a detector plate. However, the beam runs head-to-waist along the body's long axis onto a plate below the waist. That geometry could not produce the frontal chest X-ray shown beneath it. |
| C2 | …limiting soft-tissue characterization | Not shown | Nothing in the figure addresses soft-tissue contrast. |
| C3 | CT acquires a series of thin cross-sectional slices around the body | Shown (partly) | 7 horizontal slice planes and a stack of axial slices are shown. "Around the body" (rotation or gantry) is not depicted. The plane count (7) does not match the slice count (5). |
| C4 | …which are reconstructed into a 3D volume | Shown | A green arrow leads from the slices to a 3D box ("3D Volume Reconstruction"). |
| C5 | …allowing structures at different depths to be distinguished and evaluated independently | Shown (weakly) | Only the middle slice shows the lesion. The other slices look nearly identical. |
| C6 | This underlies the superior spatial resolution of cross-sectional modalities (CT, MRI, PET) vs. radiography | Not shown | MRI and PET do not appear in the figure. |
| C7 | …and staging utility of cross-sectional modalities | Not shown | — |

### B. Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1 | Radiography superimposes structures; CT avoids overlap | **Supported (simplified)** | PMID 39831206 (Zhang et al., *J Thorac Dis* 2024, Review) | "Compared with chest radiography, chest CT greatly improves the detection rate and diagnostic accuracy of chest lesions because of the absence of overlapping structures" |
| C1 | Radiography makes pictures of inside the body with X-rays | Supported | [NCI Dictionary: x-ray](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/x-ray) | "In low doses, x-rays are used to diagnose diseases by making pictures of the inside of the body." |
| C2 | Radiography limits soft-tissue characterization | **Not found** | — | No fetched allowed text addressed soft-tissue contrast in radiography. |
| C3 | CT acquires a series of thin cross-sectional slices | **Supported (simplified)** | [NCI CT fact sheet](https://www.cancer.gov/about-cancer/diagnosis-staging/ct-scans-fact-sheet) | "Each picture created during a CT procedure shows the organs, bones, and other tissues in a thin 'slice' of the body." This is simplified because the same page says: "Modern CT machines take continuous pictures in a helical (or spiral) fashion rather than taking a series of pictures of individual slices of the body, as the original CT machines did." |
| C3 | …around the body | Supported | [NCI Dictionary: CT scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ct-scan) | "The pictures are taken from different angles and are used to create 3-dimensional (3-D) views of tissues and organs." |
| C4 | Reconstructed into a 3D volume | Supported | NCI CT fact sheet | "you can look at each slice individually (2-dimensional pictures), or you can look at the whole loaf (a 3-dimensional picture). Computer programs are used to create both types of pictures." |
| C5 | Depths distinguished and evaluated independently | Supported (simplified) | NCI CT fact sheet; PMID 39831206 | "you can look at each slice individually"; "absence of overlapping structures" |
| C6 | **Superior spatial resolution** of CT, MRI, PET vs. radiography | **Not found** | — | No fetched allowed text states that CT, MRI or PET has higher *spatial* resolution than radiography. The NCI dictionary entries for [MRI](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mri) and [PET scan](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pet-scan) say only "detailed pictures". **This claim needs an expert to check it.** The cited advantage of CT in PMID 39831206 is the absence of overlap, not spatial resolution. |
| C7 | Staging utility of CT | Supported | NCI CT fact sheet | CT uses include "providing information about the stage of a cancer" |
| C7 | Staging utility of MRI and PET | **Not found** | NCI Dictionary MRI / PET scan | The fetched definitions say MRI "may be used to help diagnose disease, plan treatment, or find out how well treatment is working" and PET pictures "can be used to find cancer cells in the body". Neither mentions staging. |
| D1 (description only) | A frontal radiograph's beam path (the drawing shows head-to-waist) | Not found | — | No fetched allowed text describes radiographic beam geometry. This is flagged as a visual problem, not fact-checked. |

### C. Visual and text problems carried over from the description
- The beam is drawn head-to-waist and lands on a plate below the waist, which does not fit the frontal chest film shown.
- The head is cut off by the top plate (left). The ghosted head, fused spine and sternum, and spine extending past the outline are on the right.
- 7 slice planes are drawn but only 5 slice images are shown. The slices are nearly identical, with the lesion only in the middle one.
- The 3D box has ribs extending outside it and duplicate rib-like arcs.
- The subtitle "3D Volume Reconstruction" is out of alignment, and the panel borders fade out.

---

## Figure 19.3.1: Sentinel Lymph Node Biopsy (`19-3-2.png`)

**Classification: Conflict.** **Verdict: Needs review.**

### A. Caption claims vs. description

| # | Caption claim | Status | Basis in description |
|---|---|---|---|
| C1 | SLNB identifies the first lymph node(s) to which cancer cells from a primary breast tumor are likely to spread | Shown | Label: "Sentinel lymph node — first node cancer cells likely to reach" |
| C2 | A radioactive substance and/or blue dye is injected near the tumor | Shown | Step 1 label and syringe |
| C3 | …tracked using visual inspection or a gamma detection probe | Shown (partly) | A "Radioactivity detection probe" is shown. Visual inspection for dye is not depicted. The probe beam is aimed between the tumor and the node, not at the node. |
| C4 | The sentinel node, and the primary tumor, are surgically removed | **Conflicting** | "Tumor removed" is shown. But the "Sentinel node- removed" leader points to the same dashed circle as the tumor, and the sentinel node location from Step 2 is not marked in Step 3. |
| C5 | …and examined histopathologically | Shown | "Node examined for cancer cells" with a magnifier |
| C6 | Absence of cancer cells → further lymph node dissection unlikely to be necessary | Shown | "No cancer cells → no further node removal" |

### B. Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1 | First node(s) cancer is likely to spread to | Supported | [NCI Dictionary: sentinel lymph node biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/sentinel-lymph-node-biopsy) | "Removal and examination of the sentinel node(s) (the first lymph node(s) to which cancer cells are likely to spread from a primary tumor)." |
| C1 | (same) | Supported | [NCI Dictionary: sentinel lymph node](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/sentinel-lymph-node) | "The first lymph node to which cancer is likely to spread from the primary tumor." |
| C2 | Radioactive substance and/or blue dye injected near tumor | Supported | [NCI SLNB fact sheet](https://www.cancer.gov/about-cancer/diagnosis-staging/staging/sentinel-node-biopsy-fact-sheet) | "a surgeon injects a radioactive substance, a blue dye, or both near the tumor." |
| C3 | Visual inspection or **gamma** detection probe | Supported (simplified) | NCI Dictionary: sentinel lymph node biopsy; NCI SLNB fact sheet; PMID 33353365 (Review) | "The surgeon then uses a probe to find the sentinel lymph node(s) containing the radioactive substance or looks for the lymph node(s) stained with dye." The fact sheet calls it "a device that detects radioactivity". PMID 33353365 names the isotope "radioisotope (99mTc)". None of the fetched text uses the word "gamma". |
| C4 | Sentinel node and primary tumor both removed | Supported (simplified) | NCI SLNB fact sheet | "SLNB is usually done at the same time the primary tumor is removed. In some cases the procedure can also be done before or even after … removal of the tumor." |
| C5 | Node examined histopathologically | Supported | NCI SLNB fact sheet; [NCI Dictionary: pathologist](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pathologist) | "The sentinel node is then checked for the presence of cancer cells by a pathologist." A pathologist is "A doctor who has special training in identifying diseases by studying cells and tissues under a microscope." |
| C6 | Negative node → further dissection unlikely needed | Supported | NCI SLNB fact sheet | "A negative SLNB result suggests that cancer has not yet spread to nearby lymph nodes or other organs." In addition: "Two NCI-sponsored randomized phase 3 clinical trials have shown that SLNB without ALND is sufficient for staging breast cancer and for preventing regional recurrence in women who have no clinical signs of axillary lymph node metastasis". |
| D1 (description only) | "Cancer cells present → further lymph node dissection" (stated without qualification) | **Contradicted (as an unqualified rule)** | NCI SLNB fact sheet; PMID 33353365 | Fact sheet: "If cancer is found, the surgeon **may** remove additional lymph nodes". It also describes a trial of "891 women with tumors up to 5 cm in the breast and one or two positive sentinel lymph nodes" in which SLNB only vs. ALND gave "similar 10-year overall survival, disease-free survival, and regional recurrence rates." PMID 33353365: "In case of more than 2 metastatic SLN or capsular effraction, ALND is still indicated." |
| D2 (description only) | Sentinel and secondary lymph nodes drawn **inside the breast**, below the tumor and toward the nipple | **Contradicted** | NCI SLNB fact sheet | "Breast cancer cells are most likely to spread first to lymph nodes located in the axilla, or armpit area, next to the affected breast. However, in breast cancers close to the center of the chest (near the breastbone), cancer cells may spread first to lymph nodes inside the chest … (internal mammary nodes)". |
| D3 (description only) | Lymph node dissection as the follow-up procedure | Supported | [NCI Dictionary: lymph node dissection](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/lymph-node-dissection) | "A surgical procedure in which the lymph nodes are removed and a sample of tissue is checked under a microscope for signs of cancer." |

### C. Visual and text problems carried over from the description
- "Sentinel node- removed" points at the tumor site, the sentinel node is missing from Step 3, and the label has a stray hyphen.
- The large arrows are labelled "1" and "2", which can be confused with the step numbers, and arrow "2" is not connected to Step 2.
- The dotted tracer line starts at a node near the chest wall, not at the injection site. The Step 1 spread arrows point away from the area where the node later appears.
- The probe beam is not aimed at the sentinel node.
- The decision connector has no clear starting point.

### D. Inventory note
The inventory says "sentinel" appears nowhere in the chapter body. The figure sits under "Excisional Biopsy", so its topic is not supported by the surrounding text.

---

## Figure 19.3.3: The Cell Block Technique (`19-3-3.png`)

**Classification: Match.** **Verdict: Needs review** because of the misspelled label and the visual problems.

### A. Caption claims vs. description

| # | Caption claim | Status | Basis in description |
|---|---|---|---|
| C1 | Cytological material obtained by exfoliation or aspiration | Shown | "Obtained by exfoliation or aspiration" |
| C2 | …ordinarily examined as a loose cell smear | Shown | "Loose Cell Smear"; "Examined as dispersed individual cells" |
| C3 | …is instead concentrated, fixed, and embedded in paraffin | Shown | "Concentration → Fixation → Paraffin Embedding"; "Concentrated, fixed, and embedded" |
| C4 | …producing a solid tissue-like block that can be sectioned onto slides | Shown (with a visual problem) | A cube with dense cells and a section on a slide. The section is drawn peeling off the block face. |
| C5 | This "mini-biopsy" format… | Not shown | The phrase does not appear in the figure. |
| C6 | …enables IHC, in situ hybridization, and molecular testing | Shown | Three labelled connectors, with ISH misspelled "Hybritization" |
| C7 | …extending techniques previously available only to conventional histological tissue | Not shown | — |

### B. Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1 | Material obtained by aspiration | Supported | [NCI Dictionary: fine-needle aspiration biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/fine-needle-aspiration-biopsy); [aspiration](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/aspiration); PMID 38343761 | "The removal of fluid, cells, or tissue with a thin needle for examination under a microscope." PMID 38343761: "Most cytological specimens, such as fine-needle aspirations, cavitary effusion, washings, brushings, and gynecological and non-gynecological liquid specimens, may be used to produce CBs." |
| C1 | Material obtained by **exfoliation** | **Not found** | — | No fetched allowed text uses "exfoliation". PMID 38343761 lists "washings, brushings", which are related sample types, but the term itself was not found. The NCI dictionary slug `exfoliative-cytology` returned 404. |
| C2 | Usually examined as a smear; cell blocks add to smears | Supported (simplified) | PMID 38343761 | "High-quality CBs can serve as useful additions to cytological smear preparations and touch imprint cytology." Also: "CBs have been widely used as diagnostic information, complementing FNA smears." |
| C3 | Concentrated, fixed, embedded in paraffin | Supported | PMID 38343761 (PMC10858773 full text) | "centrifugation (2,000 g for 5 min) may be used to concentrate the sediment"; "preserved in 10% buffered formalin for 24 h"; "The residual material for the cytological specimen is sedimented before being added to the medium and processed and embedded as FFPE." |
| C4 | Solid block that can be sectioned onto slides | Supported | PMID 29909418 (Review); PMID 38343761 | "processing of sediments, blood clots, or grossly visible tissue fragments from cytological specimens into paraffin blocks that can be cut and stained by the same methods used for histopathology." Also: "A single block provides about 100 sections that are 5 μm thick". |
| C5 | "Mini-biopsy" (tissue-like) format | Supported (simplified) | PMID 29909418; PMID 38343761 | "The technique brings additional tissue architectural information." Also: "The tissue blocks of surgical pathology specimens that are formalin-fixed and paraffin-embedded (FFPE) are similar to the CBs." The term "mini-biopsy" itself was not found. |
| C6 | Enables IHC, ISH, molecular testing | Supported | PMID 38343761 | "These testing platforms include IHC, fluorescence in situ hybridization, and molecular genetic testing." |
| C7 | Techniques "previously available only" to histological tissue | **Not found** | PMID 29909418; PMID 38805049 (PMC11522159, Review) | The fetched text supports "same methods used for histopathology", but not the exclusivity. PMID 38805049 points the other way for molecular testing: "cytological specimens prepared by various methods are often equivalent or even superior to small biopsies and cell blocks". |
| D1 (description only) | Section drawn peeling off the block face instead of being cut | Not fact-checked (visual) | PMID 30539451 (Review) | For reference, sections are cut "using a rotary microtome". |

### C. Visual and text problems carried over from the description
- **Misspelling:** "Hybritization" should be "Hybridization".
- The three connector lines start at unclear points on the cube.
- The section ribbon peels off the front face. The section on the slide is larger and rectangular while the cell area on the block is round, and the section is washed out.
- There are unexplained grid lines on the cube top and dotted trails on the smear cells.

### D. Inventory note
The caption repeats body line 235 ("mini-biopsies"), so the same unverified phrase appears twice in the chapter.

---

## Figure 19.3.4: From Specimen to Slide (`19-3-4.png`)

**Classification: Match.** **Verdict: Needs review** because of the visual problems and several Not-found claims.

### A. Caption claims vs. description

| # | Caption claim | Status | Basis in description |
|---|---|---|---|
| C1 | Gross exam: specimen and lesion measured, described | Shown | Bullet plus a ruler |
| C2 | …margins marked with ink before dissection | Shown | Bullet plus coloured ink on the specimen |
| C3 | Fixation: 10% buffered formalin | Shown | Jar label and box |
| C4 | …for 6–24 hours | Shown | "10% buffered formalin, 6–24 hours" |
| C5 | …preserves architecture, prevents autolysis | Shown | Bullet |
| C6 | Dehydration through graded alcohols | Shown | Bullet plus 3 jars (unlabelled) |
| C7 | Clearing in xylene | Shown | Bullet |
| C8 | Paraffin infiltration → stable paraffin block | Shown | Bullets plus cassette |
| C9 | Microtome cuts 3–5 µm sections | Shown | Microtome plus "3–5 µm sections" |
| C10 | …floated on a water bath and mounted on glass slides | Shown | Water tray plus slide. Floating sections are square; the mounted one is round. |
| C11 | Deparaffinized, rehydrated | Shown | Bullet |
| C12 | Hematoxylin stains nuclei blue-purple | Shown | Bullet plus stained slide |
| C13 | Eosin stains cytoplasm/matrix pink | Shown | Bullet plus stained slide |
| C14 | Once fixed, fresh-tissue studies (cultures, flow cytometry, select IHC) are no longer possible | Shown | Warning box |
| C15 | …making pre-fixation consultation with pathology essential | Not shown | — |

### B. Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1 | Specimen and lesion measured and described | **Not found** | — | No fetched allowed text describes measuring at grossing. |
| C2 | Margins inked | Supported | PMID 33512128 (Systematic Review); [NCI Dictionary: margin](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/margin) | "Inking of resected margins is the most reliable and safe method." A margin is "The edge or border of the tissue removed in cancer surgery." |
| C3 | 10% buffered formalin | Supported | PMID 10895825 (Review) | "Most laboratories use neutral-buffered formalin (10%) for tissue fixation" |
| C4 | 6–24 hours | **Supported (simplified)** | PMID 19886755 (Review; PMC2891300); PMID 10895825; PMID 24926080 (Systematic Review) | "fixation for diagnostic pathology typically is less than 24 h … H & E staining has been reported to be compromised with fixation in 10% NBF for 8 h or less". Also: "avoid overfixation (>24-48 hrs)". For breast IHC the "recommended fixation time" is "(6-72 hours)", so 6–24 h is a common window, not a universal rule. |
| C5 | Preserves architecture, prevents autolysis | Supported | PMID 30158787 (Review; PMC6097380); PMID 34859397 (Review) | "Ideally, tissues should be fixed immediately and completely from the living state to prevent loss of enzymes, mitochondrial damage, RNA and protein degradation". Also: "Solutions such as normal saline do not fix the tissue and tissue will undergo autolysis." PMID 34859397: "a clear preservation of histological and cytological details". |
| C6 | Dehydration through graded alcohols | Supported | PMID 30158787 | "Dehydration should be always gradual starting from 50%." Also: "Too long treatment in higher concentration of alcohol results in high degree of shrinkage". |
| C7 | Clearing in xylene | Supported | PMID 30158787 | "if specimen is not cleared properly in xylene, the paraffin will not impregnate properly" |
| C8 | Paraffin infiltration → block | Supported | PMID 30158787; PMID 10895825 | (as above) Also: "inadequate tissue dehydration prior to paraffin embedding". |
| C9 | Microtome | Supported | PMID 30539451 (Review) | "the process of cutting paraffin embedded sections using a rotary microtome" |
| C9 | 3–5 µm | **Supported (simplified)** | PMID 19886755; PMID 38343761 | "4–5 µm paraffin sections"; "sections that are 5 μm thick". The 3 µm lower bound was not found. |
| C10 | Floated on water bath, mounted | Supported | PMID 30158787 | "Artifacts related to floatation and mounting Prolonged floating of sections on the water bath" |
| C11 | Deparaffinized and rehydrated before staining | **Not found** | — | Not stated in the fetched text. |
| C12 | Hematoxylin → nuclei blue-purple | Supported (simplified) | PMID 24406626 (Review); PMID 30158787 | "the nucleus, rough endoplasmic reticulum, and ribosomes are basophilic". Also: "the former is blue (nuclear material) while the latter is purple". |
| C13 | Eosin → cytoplasm/matrix pink | Supported (simplified) | PMID 24406626 | "Most cellular organelles and extracellular matrix are eosinophilic". The word "pink" was not found. |
| C14 | Flow cytometry needs fresh tissue | Supported (simplified) | PMID 38805049 (Review; PMC11522159); [NCI Dictionary: flow cytometry](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/flow-cytometry) | "Samples need to be processed rapidly as fresh material". Also: "a part will be fixed and paraffin embedded, and a part will be dilacerated to make a cell suspension for MFC." NCI: cells are "placed in a fluid, and then passed one at a time through a beam of light." |
| C14 | Cultures not possible after fixation | **Not found** | — | — |
| C14 | Select IHC not possible after fixation | **Not found** | PMID 21526952 (Review) | Fetched text shows only that fixation *affects* IHC: "15 preanalytical variables that were capable of impacting immunohistochemistry (including fixation delay; fixative type; time in fixative…)". It does not say IHC becomes impossible. |
| C15 | Pre-fixation consultation essential | **Not found** | — | — |

### C. Visual and text problems carried over from the description
- Stray tick marks are fused to the ruler numerals ("1ı", "2ı", "7/").
- The black-inked corner looks like a separate block stuck on the specimen.
- Heading positions are inconsistent between boxes.
- The processing jars are unlabelled, and the tissue appears to sit on top of the cassette instead of being embedded.
- The floating sections are square but the mounted section is round. The tissue shape differs between Box 3 and Box 4.
- The stain covers the label area of the slide.

---

## Figure 19.4.1: Circulating Tumor Cells (`18-4-3.jpg`)

**Classification: Match.** **Verdict: Needs review.**

### A. Caption claims vs. description

| # | Caption claim | Status | Basis in description |
|---|---|---|---|
| C1 | A cluster of CTCs (red) and white blood cells (green) | Shown | About 12–13 cells in a loose band. Several have red rims, and some are green or green-rimmed. Blue nuclei are present in almost all cells but the caption does not explain them. |
| C2 | …from the blood of a breast cancer patient | Not shown | Not determinable from the image. |
| C3 | CTCs are an important focus of cancer research | Not shown | — |
| C4 | …provide a key target for new treatments | Not shown | — |
| C5 | Identifying the molecular adaptations and mutations that let CTCs metastasize may help in developing strategies to block metastasis | Not shown | — |
| C6 | Credit: Min Yu, USC / NIH NCI | Not shown | The image has no credit text. |

### B. Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1 | CTCs are tumor cells in blood | Supported | [NCI Dictionary: circulating tumor cell](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/circulating-tumor-cell) | "A cancer cell that breaks away from the original (primary) tumor and enters the bloodstream." |
| C1 | CTCs can form clusters with white blood cells | Supported | PMID 36494603 (Review; PMC9734934); PMID 27779656 (Review); [NCI Dictionary: white blood cell](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/white-blood-cell) | "the formation of homotypic (cancer cells only) and heterotypic (cancer cells together with immune or stromal cells) clusters". Also: "Neutrophils support CTCs in circulation by enhancing their proliferation and survival". PMID 27779656: "the interplay between tumor cells and non-tumor cells such as platelets and leukocytes within CTC clusters". |
| C1 | **Red = CTC, green = WBC** in this image | **Not found** | NCI Visuals Online (unreachable) | The source page could not be fetched (DNS failure). A web search pointed to `visualsonline.cancer.gov/details.cfm?imageid=10538` as the likely page, but search results cannot support a verdict. |
| C2 | From a breast cancer patient's blood | **Not found** | NCI Visuals Online (unreachable) | Same as above. |
| C3 | Important research focus | Supported | PMID 36494603 | "exceptional technological advances have enabled the identification and interrogation of rare circulating tumour cells (CTCs) from blood samples of patients, leading to new fields of research" |
| C4 | Key target for new treatments | Supported (simplified) | PMID 27779656; PMID 36494603 | "This will ultimately identify the clinical value of CTC clusters as a biomarker and therapeutic target." Also: "exploiting these developments to design future clinical tools for improving the diagnosis and treatment of cancer." Both treat CTCs as a prospective target, not an established one. |
| C5 | Adaptations and mutations enabling metastasis → strategies to block it | Supported (simplified) | PMID 36494603 | "single-CTC analysis has uncovered copy number variants, therapeutic targets (for example, HER2) and resistance mutations (for example, in PIK3CA)". Also: "CTCs can increase their survival and metastatic potential by dynamically adapting to organ-specific requirements via metabolic changes". And: "CTC clustering enhances metastatic potential". |
| C6 | Credit: Min Yu, USC | Not found (source page) | PMID 30799250 (Review) | The fetched text confirms only that a Min Yu at USC works on CTC clusters ("Department of Stem Cell Biology and Regenerative Medicine, and USC Norris Comprehensive Cancer Center … University of Southern California"). It does not confirm this image. |
| D1 (description only) | Blue nuclear signal in nearly every cell | Not found | — | The caption does not explain the blue channel, and no fetched source describes this image's stains. |
| D2 (description only) | CTCs used as a liquid-biopsy biomarker (section context) | Supported | [NCI Dictionary: liquid biopsy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/liquid-biopsy); [circulating tumor cell](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/circulating-tumor-cell) | "Circulating tumor cells are being used as a biomarker in some types of cancer to help plan treatment or make a likely prognosis." |

### C. Visual problems carried over from the description
- There is no legend or scale bar.
- Many cells are blurred or overlapping, and some red and green signal is diffuse haze instead of being tied to cells.
- The diagonal background bands are unexplained.
- The blue channel is not described in the caption.
- The filename is from Chapter 18 (`18-4-3`).

---

## Chapter-level notes (from the inventory)

1. **Figure lost in merge `d69fbd8`:** Figure 19.3.2, "Incisional vs. Excisional Biopsy" (`/images/19-3-2b.png`), was added in `e6a562b` and deleted when merge `d69fbd8` (2026-09-17, visual-edits ← development/PR #47 "renumber-all") kept development's version of `3_Biopsy_and_Pathology_Histology_Cytology.mdx`. The image file still exists, unused, in `public/images/`. The caption can be restored from `git show e6a562b:content/docs/Chapter19/3_Biopsy_and_Pathology_Histology_Cytology.mdx` (lines 141–145). **That figure was not part of this check:** its image is not in `images/`, and its caption (Breslow depth, neoadjuvant therapy and so on) has not been fact-checked. Check it before restoring.
2. **Same merge renumbered the CTC figure** from "Figure 19.2" to 19.4.1.
3. **Merge `dba47eb` dropped no Chapter 19 figures.**
4. **Numbering gap:** section 19.3 runs 19.3.1 → 19.3.3 → 19.3.4, because 19.3.2 is missing.
5. **No figure is cited in the body text.** All 5 figures are uncited. Figure 19.3.1 (sentinel node biopsy) has no matching discussion anywhere in the chapter.
6. **Figure numbers collide with section numbers** (e.g. Figure 19.3.3 and section 19.3.3), so a bare "see 19.3.3" would be ambiguous.
7. **Filenames don't match figure numbers:** `19-2-2.png` → 19.2.1, `19-3-2.png` → 19.3.1, `18-4-3.jpg` → 19.4.1 (a Chapter 18 filename).
8. **Repetition:** three captions open by repeating their bold title (19.2.1, 19.3.3, 19.3.4), and caption 19.3.3 repeats body line 235.
9. **Only Figure 19.4.1 has a source credit.** The other four have none, and their style (generated-looking illustrations with drawing artifacts) suggests their provenance should be documented.

---

## Method limits

### Scope and interpretation
- The comparison relies on the blind descriptions as written. The images were not re-examined for this report.
- **PubMed review articles:** "review" was checked using PubMed publication type (`Review` / `Systematic Review` / `Scoping Review`). Where full text was used, it was retrieved through NCBI E-utilities (`db=pmc`) for the same PubMed-indexed review and cited by PMID. PMID 19886755 is tagged `Review` in PubMed although PMC labels it `research-article`. No primary research articles were used as sources. PMID 24298546 (a PubMed `Journal Article`, not Review), 19886759 and 31107113 were found but not used for that reason.
- **NCI Dictionary:** the `/def/` pages render the definition in the browser, so the saved HTML had no definition text. The definitions were read from NCI's own glossary API on `webapis.cancer.gov` (the API the page calls), and each citation gives the `/def/` URL.
- **NCBI Bookshelf** could not be used (see below), so the StatPearls chapters on CT, histology and tissue processing were not consulted.
- **NCBI Gene** was not queried because no caption makes a gene-level claim. The HER2 and PIK3CA mentions are quoted from PMID 36494603 only as examples.
- A "Not found" verdict reflects the limited reachable sources, not evidence that the claim is false. Claims that are probably checkable with access to Bookshelf or Visuals Online include C1 and C2 of Fig 19.4.1, C11 of Fig 19.3.4, and C6 of Fig 19.2.1.

### Access log

**cancer.gov pages (curl, HTTP 200):**
- https://www.cancer.gov/about-cancer/diagnosis-staging/ct-scans-fact-sheet (used)
- https://www.cancer.gov/about-cancer/diagnosis-staging/staging/sentinel-node-biopsy-fact-sheet (used)
- NCI Dictionary `/def/` pages (HTTP 200, but the shell had no definition text): ct-scan, x-ray, sentinel-lymph-node, sentinel-lymph-node-biopsy, circulating-tumor-cell, margin, formalin, cytology, exfoliative-cytology, fine-needle-aspiration, gamma-probe, microtome

**NCI glossary API (`https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<slug>`):**
- 200: ct-scan, x-ray, sentinel-lymph-node, sentinel-lymph-node-biopsy, circulating-tumor-cell, margin, cytology, fine-needle-aspiration-biopsy, aspiration, histology, immunohistochemistry, flow-cytometry, lymphadenectomy, lymph-node-dissection, pet-scan, mri, biomarker, metastasis, white-blood-cell, liquid-biopsy, pathologist
- 404 (no such term): formalin, exfoliative-cytology, fine-needle-aspiration, gamma-probe, microtome, in-situ-hybridization, radioactive-tracer, autolysis, paraffin, cell-block

**cancer.gov site-wide search API (`webapis.cancer.gov/sitewidesearch/v1/Search/cgov/en/…`):** queries "circulating tumor cells breast", "Min Yu circulating tumor cells", "circulating breast tumor cells white blood cells", "CTCs shown in red". None returned the image page.

**NCI Visuals Online: unreachable.**
- `https://visualsonline.cancer.gov/search.cfm?searchstring=circulating%20tumor%20cells` and `https://visualsonline.cancer.gov/` failed under curl (exit 6, could not resolve host).
- `details.cfm?imageid=10538` and `imageid=10536` failed under WebFetch via the web-fetch agent ("getaddrinfo ENOTFOUND").

**NCBI Bookshelf: unreachable.** Every page returned a "Checking your browser - reCAPTCHA" page, both under curl (NBK614165, NBK604199, NBK594242, NBK592389, NBK572102, NBK607998, NBK622747, NBK613280, NBK614157, NBK610684, NBK606123) and under WebFetch (NBK607998, NBK610684, NBK567789, NBK614165, NBK597347). Bookshelf `esearch`/`esummary` (E-utilities) worked and were used only to list candidate chapter IDs:
- `"computed tomography"[title] AND statpearls`
- `radiography[title] AND statpearls`
- `"chest radiograph" statpearls`
- `histology staining statpearls`
- `tissue processing histology statpearls`
- `sentinel lymph node biopsy statpearls`
- `fine needle aspiration statpearls`
- `cytology statpearls`
- `formalin fixation statpearls`
- `microtome statpearls`

**PubMed via E-utilities (`esearch`/`esummary`/`efetch`, db=pubmed):**
- Searches:
  - `"cell block"[ti] AND review[pt]`
  - `"cell block"[ti] AND (immunohistochemistry OR molecular) AND review[pt]`
  - `circulating tumor cell clusters metastasis review[pt]`
  - `circulating tumor cells breast cancer review[pt] AND 2018:2025[dp]`
  - `sentinel lymph node biopsy breast cancer technique radioisotope blue dye review[pt]`
  - `tissue processing histology fixation paraffin embedding review[pt]`
  - `formalin fixation time immunohistochemistry review[pt]`
  - `hematoxylin eosin staining review[pt]`
  - `tissue processing dehydration ethanol xylene paraffin review[pt] AND pmc[sb]` (0)
  - `histology tissue processing overview review[pt] AND (microtome OR sectioning) AND pmc[sb]` (0)
  - `gross examination surgical specimen inking margins review[pt]`
  - `fresh tissue flow cytometry lymphoma specimen handling formalin review[pt]` (0)
  - `chest radiography limitations superimposition review[pt]`
  - `computed tomography principles cross-sectional reconstruction review[pt] AND pmc[sb]` (0)
  - `spatial resolution radiography computed tomography comparison review[pt]`
  - `"exfoliative cytology" review[pt]`
  - `"tissue processing"[ti] AND review[pt]`
  - `histotechnology paraffin embedding dehydration clearing review[pt]` (0)
  - `fresh tissue (cytogenetics OR flow cytometry OR culture) formalin fixation precludes review[pt]` (0)
  - `pathology specimen handling fresh tissue lymphoma flow cytometry review[pt]`
  - `superimposition chest radiograph computed tomography lung nodule review[pt]` (0)
  - `chest radiograph "computed tomography" lung cancer detection review[pt] AND pmc[sb]` (0)
  - `(superimposition OR superimposed OR overlapping) AND ("chest radiography" OR "chest radiograph") AND "computed tomography" AND review[pt] AND hasabstract`
  - `"spatial resolution" AND ("plain radiography" OR "conventional radiography" OR "projection radiography") AND ("computed tomography" OR CT) AND "contrast resolution" AND review[pt]`
  - `"three-dimensional" AND tomography AND (superimposition OR overlap) AND radiography AND review[pt] AND hasabstract`
- Abstracts fetched: 29909418, 38343761, 24215758, 36494603, 30799250, 27779656, 33353365, 30539451, 34859397, 10895825, 21526952, 31230963, 24406626, 24926080, 33512128, 2009743, 19886755, 38805049, 33556995, 39831206, 29859831, plus the abstracts returned by the last three searches (40404047, 17308925, 23791520, 40916968, 36562930, 27786548, 17601511, 7816457, 23456738). Only those cited above were used.

**PMC full text via E-utilities (db=pmc):**
- Used: PMC10858773 (PMID 38343761), PMC9734934 (PMID 36494603), PMC5117994 (PMID 27779656), PMC2891300 (PMID 19886755), PMC11522159 (PMID 38805049), PMC6097380 (PMID 30158787)
- Returned no body text: PMC3843421, PMC8168065
- PMC `esearch` queries:
  - four with `review[filter]` (0 results)
  - `tissue processing[title] histology xylene ethanol`
  - `histopathology laboratory tissue processing dehydration xylene microtome "water bath" "review"[title]`
  - `chest radiograph superimposition computed tomography lung nodules "review"[title]`
  - `digital tomosynthesis chest superimposition "review"[title]`

**Web searches (WebSearch, used only to find candidates; nothing was cited from them):**
1. `"circulating tumor cells" "shown in red" "white blood cells" Min Yu USC National Cancer Institute image` (domain limited to cancer.gov). It pointed to NCI Visuals Online imageid 10538 / 10536, which could not be fetched.
2. `chest radiography superimposition of structures computed tomography review spatial resolution contrast resolution` (domain limited to ncbi.nlm.nih.gov / pubmed.ncbi.nlm.nih.gov). No usable review was identified from it.
