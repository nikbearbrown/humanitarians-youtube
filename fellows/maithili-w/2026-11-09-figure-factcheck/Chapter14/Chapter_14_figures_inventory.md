# Chapter 14 — The Tumor Microenvironment: Figure Inventory

- **Scope:** `content/docs/Chapter14/` (6 `.mdx` pages + `meta.json`), repo `medhavi-cancer`, branch `main` @ `84a9122`
- **Generated:** 2026-11-11
- **Method:** Searched every `.mdx` for `<img>`, `![...]`, `<Figure>`/`<Image>`, "Figure"/"Fig." and image extensions. Checked each `src` against `public/`. Searched the body text for any mention of figure numbers or "shown/illustrated/see/below/above". Opened each image and compared it with its caption. Compared the figure sets in both parents of merge `dba47eb`, in the merge itself, and in HEAD.
- **Markup used:** every figure is `<div align="center"><img src=…/></div>` followed by a `<p><em><strong>Figure N…</strong> caption</em></p>`. No Markdown `![]()` images or figure components are used.

## Summary

| # | Figure | Image path in .mdx | public/ file | Exists | File / section | Text refs |
|---|---|---|---|---|---|---|
| 1 | 14.2.1 | `/images/14-1.jpg` | `public/images/14-1.jpg` (223 KB) | Yes | `2_Components…mdx:7`, opening of 14.2 (before 14.2.1) | None |
| 2 | 14.2.2 | `/images/14-1-1.jpg` | `public/images/14-1-1.jpg` (2.4 MB) | Yes | `2_Components…mdx:16`, 14.2.1 Cancer-Associated Fibroblasts | None |
| 3 | 14.2.3 | `/images/14-1-2.jpg` | `public/images/14-1-2.jpg` (948 KB) | Yes | `2_Components…mdx:55`, 14.2.2 Immune Cells in the TME | None |
| 4 | 14.2.4 | `/images/14-2-2.png` | `public/images/14-2-2.png` (7.1 MB) | Yes | `2_Components…mdx:79`, 14.2.2 Immune Cells in the TME | None |
| 5 | 14.2.5 | `/images/14-1-3-2.png` | `public/images/14-1-3-2.png` (1.2 MB) | Yes | `2_Components…mdx:93`, 14.2.3 Endothelial Cells and Angiogenesis | None |
| 6 | 14.2.6 | `/images/14-1-3.jpg` | `public/images/14-1-3.jpg` (791 KB) | Yes | `2_Components…mdx:108`, 14.2.3 Endothelial Cells and Angiogenesis | None |
| 7 | 14.3.1 | `/images/14-2.jpg` | `public/images/14-2.jpg` (373 KB) | Yes | `3_Interaction…mdx:7`, opening of 14.3 (before 14.3.1) | None |
| 8 | 14.3.2 | `/images/14-3-2.png` | `public/images/14-3-2.png` (830 KB) | Yes | `3_Interaction…mdx:35`, 14.3.2 Metabolic Crosstalk → "The Reverse Warburg Effect" | None |
| 9 | 14.4.1 | `/images/14-4-2.png` | `public/images/14-4-2.png` (4.9 MB) | Yes | `4_Inflammation…mdx:26`, 14.4.2 Inflammatory Pathways → "Inflammatory Mediators" | None |
| 10 | 14.5.1 | `/images/14-4.jpg` | `public/images/14-4.jpg` (237 KB) | Yes | `5_Extracellular_Matrix_Remodeling.mdx:7`, opening of 14.5 (before 14.5.1) | None |

- **10 figures, all 10 image files present.** There are exactly ten `public/images/14-*` files and the chapter uses each one once. No orphan images, and no chapter image is used anywhere else in `content/`.
- `1_Introduction.mdx` (14.1) and `6_Summary.mdx` have no figures.

## Flags at a glance

1. **Numbering gaps:** none. Figures are numbered by section (14.2.1–14.2.6, 14.3.1–14.3.2, 14.4.1, 14.5.1) and each section's sequence is continuous. Sections 14.1 and 14.6 have no figures, which is not a gap under this scheme.
2. **Duplicate figure numbers:** none.
3. **Text references to figures that don't exist:** none by number. There is one **dangling figure-style sentence**: `4_Inflammation…mdx:17` says *"The pathways that are activated by … chronic inflammation and that contribute to tumour growth, invasion, and metastasis **are illustrated**."* No figure is cited, and it reads like a figure legend from the source paper pasted into the body. It has been there since the initial commit `f861e89` (2025-09-09). It sits 9 lines above Figure 14.4.1, but that figure shows cytokine/NF-κB/STAT3 signalling rather than the persistent-inflammation pathways the sentence describes.
4. **Figures never referred to in the text:** **all 10.** The body text never mentions any figure number.
5. **Repeated or near-duplicate captions:** no exact duplicates. Near-duplicates and overlaps:
   - 14.2.5 "Steps of tumor angiogenesis" vs 14.2.6 "Tumor angiogenesis in ovarian tumor microenvironment" have similar titles and alt text (`"Tumor angiogenesis"` vs `"Tumor angiogenesis in ovarian tumor microenvironment"`), but the content is different (a schematic vs a micrograph). This is acceptable.
   - 14.2.1 is titled "Tumor microenvironment", the same as the chapter topic. It is generic but not a duplicate.
6. **Possible confusion between figure and section numbers:** figure numbers use the same `14.x.y` form as subsection headings. For example, "Figure 14.2.2" appears in section *14.2.1*, while a section *14.2.2* also exists. This is not an error, but readers may confuse the two.
7. **Caption content issues** (found by comparing images with captions):
   - **14.3.2 title vs content:** the title says "The reverse warburg effect", but the image (Kim & Baek 2021) and the caption body describe the **classic Warburg effect** (normal cell vs cancer cell glycolysis). The reverse Warburg effect is CAF-to-cancer-cell metabolite shuttling, which is what the surrounding text discusses. The alt text also says "The reverse Warburg Effect". "warburg" should be capitalised. The caption text has some garbled wording: "normal cells produce carbon dioxide up to 38 ATPs", "pyruvates accumulated in the muscle tissue", and "Cancer cells only use the glycolysis process" (the image shows OXPHOS reduced, not absent).
   - **14.2.4 caption vs image:** the caption lists M2 macrophage products as "arginase, IL-10, TGF-β, **and IL-23**". The image shows only Arginase-1, IL-10 and TGF-β, with no IL-23.
   - **14.2.4 and 14.4.1 have no `Source:` line**, unlike the other 8 figures. Both are new illustrations added in `8e05041` (2026-08-09), so their provenance and licence should be recorded.
   - **14.2.5:** "pericytes (lila)" uses the German word *lila*; suggest "purple" or "lilac". The caption says tip cells are "(brown)" but they look dark purple/maroon in the image. This is minor.
   - **14.2.6:** "collagen II fibrils" should be checked against the NCI source. Second-harmonic signal in stroma usually comes from fibrillar collagen I.
8. **Formatting inconsistencies:** some figure labels end with a colon ("Figure 14.2.1:", "Figure 14.2.4:", "Figure 14.4.1:") and others don't ("Figure 14.2.2 Fibroblasts:"). 14.2.4 and 14.4.1 have no space after `<strong>`. These are cosmetic.

## Merge `dba47eb` check

`dba47eb` (2026-07-03) is "Merge remote-tracking branch 'origin/audit2026' into development". It is an ancestor of HEAD.

| Commit | Ch14 figures | Image srcs |
|---|---|---|
| Parent 1 `e1b0ac5` (development) | 8 (Figure 14.1–14.8) | 14-1.jpg, 14-1-1.jpg, 14-1-2.jpg, 14-1-3-2.png, 14-1-3.jpg, 14-2.jpg, 14-2-2.png, 14-4.jpg |
| Parent 2 `610a83c` (audit2026) | 8 (Figure 14.1–14.8) | same 8 |
| Merge `dba47eb` | 8 (Figure 14.1–14.8) | same 8 |
| HEAD `84a9122` | 10 (renumbered 14.x.y) | the 8 above + 14-3-2.png + 14-4-2.png (see below) |

**Verdict: the merge did not lose any Chapter 14 figures.** Both parents and the merge result have the same 8 figures and image paths.

Related things to know:
- The merge **dropped** parent 1's page `5_Clinical_Implications_and_Future_Directions.mdx` (3 paragraphs, **no figures**) and took audit2026's structure, which added `1_Introduction.mdx` and `6_Summary.mdx` and renumbered the files. If you are checking for lost content as well as lost figures, compare that page's text with the new `6_Summary.mdx`.
- **After the merge:**
  - `8e05041` (2026-08-09) **overwrote** `public/images/14-2-2.png`, which until then was the Warburg diagram, with the new "Immune Cell Balance" image, and added `14-4-2.png`.
  - `25f7ecd` and `4d6e0a2` (2026-08-09) added Figures 14.2.4 and 14.4.1 to the text.
  - `dd05398` (2026-08-19) renumbered figures to the Chapter.Section.Number format.
  - `a32406f` and `efdbfcb` (2026-08-19) re-uploaded the Warburg image as `14-3-2.png` and repointed Figure 14.3.2 to it.
  - **Between 2026-08-09 and 2026-08-19, the Warburg figure displayed the immune-balance image.** That is fixed in HEAD, and each image now matches its caption.

---

## Detailed entries (in order)

### Figure 14.2.1 — Tumor microenvironment
- **File / section:** `2_Components_of_the_Tumor_Microenvironment.mdx` line 7 (caption line 9). Page "14.2 Components of the Tumor Microenvironment", before the first subsection.
- **Image path:** `/images/14-1.jpg` → `public/images/14-1.jpg`, **exists**. alt: "Tumor microenvironment". width 80%.
- **Image check:** NCI infographic "What Is the Tumor Microenvironment?". It matches the caption.
- **Caption:** "Figure 14.2.1: Tumor microenvironment: Within a tumor, cancer cells are surrounded by a variety of immune cells, fibroblasts, molecules, and blood vessels -- what's known as the tumor microenvironment. Cancer cells can change the microenvironment, which in turn can affect how cancer grows and spreads. Source: National Cancer Institute (NCI)"
- **Text references:** none.

### Figure 14.2.2 — Fibroblasts
- **File / section:** `2_Components_of_the_Tumor_Microenvironment.mdx` line 16 (caption line 18). Section 14.2.1 Cancer-Associated Fibroblasts.
- **Image path:** `/images/14-1-1.jpg` → `public/images/14-1-1.jpg`, **exists**. alt: "Fibroblast". width 60%.
- **Image check:** confocal image of a fibroblast with a blue nucleus, red mitochondria and green actin. It matches.
- **Caption:** "Figure 14.2.2 Fibroblasts: A confocal microscopy image of a fibroblast showing the nucleus (blue), mitochondria (red), and actin cytoskeleton (green). As is evident from their large number of mitochondria, fibroblasts are very metabolically active, continuously synthesizing elements of the extracellular matrix and collagen. Tissue damage is a major trigger for the activation of fibroblasts from fibrocytes, and so fibroblasts play an important role in wound healing. Fibroblast assays are currently being studied as a means of predicting how normal tissue may respond to radiation therapy in cancer patients and others. Source: NCI Center for Cancer Research. Creator: Guy Jones, Matthew Dreher, Brad Wood"
- **Text references:** none.

### Figure 14.2.3 — Tumor-Associated Macrophages
- **File / section:** `2_Components_of_the_Tumor_Microenvironment.mdx` line 55 (caption line 57). Section 14.2.2 Immune Cells in the Tumor Microenvironment.
- **Image path:** `/images/14-1-2.jpg` → `public/images/14-1-2.jpg`, **exists**. alt: "Tumor-Associated Macrophages". width 60%.
- **Image check:** multiphoton image with cyan tumor cells, red macrophages and green collagen. It matches.
- **Caption:** "Figure 14.2.3 Tumor-Associated Macrophages: This image of a breast cancer tumor and its microenvironment was obtained from a live mouse model using multiphoton microscopy and endogenous fluorescence. That is, the image was obtained without any fluorophores, stains, or dyes, using only the metabolic co-factors of NADH and FAD, which are already inside of cells, along with second harmonic generation to see collagen. This technique has important clinical potential for patients who require label-free imaging, and may lead to more effective diagnoses and treatments. Tumor cells display in cyan, macrophages in red, collagen fibers in green. Source: National Cancer Institute \ Carbone Cancer Center at the Univ. of Wisconsin creators: Joseph Szulczewski, David Inman, Kevin Eliceiri, and Patricia Keely"
- **Text references:** none.

### Figure 14.2.4 — Immune Cell Balance in the Tumor Microenvironment
- **File / section:** `2_Components_of_the_Tumor_Microenvironment.mdx` line 79 (caption line 81). Section 14.2.2 Immune Cells in the Tumor Microenvironment.
- **Image path:** `/images/14-2-2.png` → `public/images/14-2-2.png`, **exists** (7.1 MB, the largest image in the chapter). alt: "Immune Cell Balance in the Tumor Microenvironment". width 80%.
- **Image check:** antitumor vs protumor "balance scale" illustration. It matches, except that the image shows no IL-23 (see flag 7).
- **Caption:** "Figure 14.2.4: Immune Cell Balance in the Tumor Microenvironment: Antitumor arm: Th1-polarized cytotoxic T lymphocytes and M1-polarized macrophages (induced by interferon-driven type 1 responses) recognize and eliminate tumor cells. Protumor arm: M2-polarized macrophages (driven by IL-4/IL-13, producing arginase, IL-10, TGF-β, and IL-23), Th2 and Th17 cells, regulatory T (Treg) cells, and myeloid-derived suppressor cells (MDSCs) collectively suppress antitumor immunity and promote angiogenesis and invasion. The balance between these two arms determines whether the immune response constrains or facilitates tumor progression."
- **Flags:** no Source line. IL-23 is in the caption but not in the image. Added after merge `dba47eb`.
- **Text references:** none.

### Figure 14.2.5 — Steps of tumor angiogenesis
- **File / section:** `2_Components_of_the_Tumor_Microenvironment.mdx` line 93 (caption line 95). Section 14.2.3 Endothelial Cells and Angiogenesis.
- **Image path:** `/images/14-1-3-2.png` → `public/images/14-1-3-2.png`, **exists**. alt: "Tumor angiogenesis". width 80%.
- **Image check:** 5-panel schematic (Hypoxia → Proteolytic degradation → Tip cell migration → Tube formation → Tumor vascularization). It matches.
- **Caption:** "Figure 14.2.5 Steps of tumor angiogenesis: Step 1 (hypoxia): the hypoxic or inflamed tumor microenvironment (TME) induces the production of vasculogenetic growth factors. Step 2 (proteolytic degradation): VEGF-A and -D binding to VEGFR-2 induce the production of matrix metalloproteinases (MMPs), degrading the extracellular matrix (ECM). Step 3 (tip cell migration): VEGFR-2 activation induces the transformation of ECs to tip cells (brown). Step 4 (tube formation): tip cells migrate into the TME with coordinated proliferation of stalk cells, forming a new tube. Step 5 (tumor vascularization): the new vessels mature by establishing tight junctions and by the coverage by pericytes (lila). Source: Bokhari, S.M.Z.; Hamar, P. Vascular Endothelial Growth Factor-D (VEGF-D): An Angiogenesis Bypass in Malignant Tumors. Int. J. Mol. Sci. 2023, 24, 13317. via Wikimedia Commons"
- **Flags:** "lila" and "(brown)" colour wording (minor). Near-duplicate title with 14.2.6.
- **Text references:** none.

### Figure 14.2.6 — Tumor angiogenesis in ovarian tumor microenvironment
- **File / section:** `2_Components_of_the_Tumor_Microenvironment.mdx` line 108 (caption line 110). Section 14.2.3 Endothelial Cells and Angiogenesis.
- **Image path:** `/images/14-1-3.jpg` → `public/images/14-1-3.jpg`, **exists**. alt: "Tumor angiogenesis in ovarian tumor microenvironment". width 60%.
- **Image check:** 3-D cleared-tissue render with blue SHG and green GFP/autofluorescence. It matches.
- **Caption:** "Figure 14.2.6 Tumor angiogenesis in ovarian tumor microenvironment: In this image from a mouse model of ovarian cancer, optically cleared tumor excised from a murine SKOV tumor seeded with CD63+ cells reveals a high-resolution landscape of the three-dimensional tumor-stromal interfaces that comprise the tumor microenvironment (TME). Second harmonic signal (blue) and autofluorescent /GFP signals (green) demonstrates the interplay of collagen II fibrils and vessels generated from angiogenesis. The use of optical tissue clearing has the potential to greatly improve researchers' ability to assess the anatomic, structural, and cellular constituents that govern metastatic colonization in the TME at a single-cell resolution. Source: National Cancer Institute \ Comprehensive Cancer Center of Wake Forest Univ.  creator: Chris Booth, Kyle Cowdrick, Frank C. Marini"
- **Flags:** check "collagen II" against the source. Near-duplicate title with 14.2.5.
- **Text references:** none.

### Figure 14.3.1 — Cancer cells and the stroma
- **File / section:** `3_Interaction_between_Cancer_Cells_and_the_Stroma.mdx` line 7 (caption line 9). Page "14.3 Interaction between Cancer Cells and the Stroma", before 14.3.1.
- **Image path:** `/images/14-2.jpg` → `public/images/14-2.jpg`, **exists**. alt: "Cancer cells and the stroma". width 60%.
- **Image check:** red cancer, cyan nuclei, green stroma and purple marker. It matches.
- **Caption:** "Figure 14.3.1 Cancer cells and the stroma: As shown here, lung cancer is associated with a vast stromal desmoplastic reaction (the "neighborhood") in which the connective tissue, associated with the tumor, thickens similarly to scars. Cancer is in red; cell nuclei in cyan; stroma/desmoplasia in green; and an active stroma-specific marker in purple. Source: National Cancer Institute \ Fox Chase Cancer Center creator: Neelima Shah, Edna Cukierman"
- **Text references:** none.

### Figure 14.3.2 — The reverse warburg effect
- **File / section:** `3_Interaction_between_Cancer_Cells_and_the_Stroma.mdx` line 35 (caption line 37). Section 14.3.2 Metabolic Crosstalk, sub-heading "The Reverse Warburg Effect".
- **Image path:** `/images/14-3-2.png` → `public/images/14-3-2.png`, **exists**. alt: "The reverse Warburg Effect". width 80%. Before `efdbfcb` (2026-08-19) the path was `/images/14-2-2.png`.
- **Image check:** Kim & Baek diagram, "(A) Normal cell / (B) Cancer cell", showing the **classic Warburg effect**.
- **Caption:** "Figure 14.3.2 The reverse warburg effect: Differences in glycolysis pathways between normal cells and cancer cells. (A) In the presence of oxygen, normal cells produce carbon dioxide up to 38 ATPs per glucose molecule through glycolysis, TCA cycle, and electron transport system. In a hypoxic environment, pyruvates are accumulated without going through the TCA cycle. These accumulated pyruvates in the muscle tissue are converted to lactic acid and only produce 2 ATPs. (B) Cancer cells only use the glycolysis process, regardless of the presence or absence of oxygen; 2 ATPs are produced per glucose molecule and, therefore, compared to normal cells, more glucose is required to obtain energy. Source: Kim, S.-H.; Baek, K.-H. Regulation of Cancer Metabolism by Deubiquitinating Enzymes: The Warburg Effect. Int. J. Mol. Sci. 2021, 22, 6173. https://doi.org/10.3390/ijms22126173 via Wikimedia Commons."
- **Flags:** the title and alt say "reverse Warburg", but the figure shows the classic Warburg effect. "warburg" should be capitalised. Some caption wording is garbled (see flag 7).
- **Text references:** none.

### Figure 14.4.1 — Cytokine-Driven Pro-Tumorigenic Signaling in the Tumor Microenvironment
- **File / section:** `4_Inflammation_and_the_Tumor_Microenvironment.mdx` line 26 (caption line 28). Section 14.4.2 Inflammatory Pathways in Cancer Development, after the "Inflammatory Mediators" paragraphs.
- **Image path:** `/images/14-4-2.png` → `public/images/14-4-2.png`, **exists** (4.9 MB). alt: "Cytokine-Driven Pro-Tumorigenic Signaling in the Tumor Microenvironment". width 80%.
- **Image check:** IL-1, TNF-α and IL-6 → NF-κB ↔ STAT3 → three outcomes. It matches. The image also shows an "Additional intracellular signaling (AP-1, p38 MAPK, JNK)" box that the caption doesn't mention.
- **Caption:** "Figure 14.4.1: Cytokine-Driven Pro-Tumorigenic Signaling in the Tumor Microenvironment: IL-1, TNF-α, and IL-6 — produced by tumor, endothelial, and inflammatory cells — activate NF-κB and STAT3 as the core intracellular signaling axis. Constitutive activation of NF-κB and STAT3 is found in many human tumors, and the two act synergistically to sustain tumor-associated inflammation. Downstream, this signaling drives three convergent outcomes: production of inflammatory mediators, increased invasive capacity, and promotion of tumor angiogenesis."
- **Flags:** no Source line. Added after merge `dba47eb`. The figure number is 14.4.1, but the file is named `14-4-2.png` (harmless).
- **Text references:** none. The dangling "…are illustrated." sentence at line 17 of the same page does not cite this figure (see flag 3).

### Figure 14.5.1 — Extracellular matrix remodeling
- **File / section:** `5_Extracellular_Matrix_Remodeling.mdx` line 7 (caption line 9). Page "14.5 Extracellular Matrix Remodeling", before 14.5.1.
- **Image path:** `/images/14-4.jpg` → `public/images/14-4.jpg`, **exists**. alt: "Extracellular Matrix Remodeling". width 80%.
- **Image check:** panels A–E (early tumor → late tumor, CAF heterogeneity, EC heterogeneity). It matches.
- **Caption:** "Figure 14.5.1 Extracellular matrix remodeling: (A) Initial tumor stages are characterized by the presence of inactive, non-invasive fibroblasts within the tumor microenvironment (TME). (B) Conditions like hypoxia initiate tumor-related inflammation and set off environmental signals that are involved in the paracrine communication cycle (including cytokines, chemokines, and growth factors) along with angiogenesis triggers (VEGF, PDGF-b, FGF, and EGF), leading to the alteration or transformation of stromal cells. These elements collectively contribute to the variation in stromal cell populations as the cancer progresses. (C) The release of cytokines and growth factors such as TGF-b, IL-6 by tumor cells leads to the activation of dormant fibroblasts. (D) These activated fibroblasts then evolve into secretory types that are adept at remodeling the extracellular matrix (ECM) and influencing the immune environment. These fibroblasts display increased growth and ECM production abilities (known as desmoplasia). Various aggressive subtypes of cancer-associated fibroblasts (CAF) identified in numerous cancers include antigen-presenting CAFs (apCAFs), inflammatory CAFs (iCAFs), and myofibroblastic CAFs (myCAFs). These subtypes are identified using single-cell RNA sequencing transcriptomics, named for their secreted factors and their functions within the TME. (E) Diverse endothelial cell types in tumor tissue: typical endothelial cells in central or peripheral tumor regions are referred to as tumor endothelial cells. Beyond the usual tip and stalk cells, several subgroups have been found that show genetic markers linked to breaking through the basement membrane (initiating metastasis), attracting immune cells, and creating an immunosuppressive TME. The discovery of such angiogenic entities with active angiogenic transcription factors and enzymes critical for angiogenesis presents a promising avenue for developing anti-angiogenic treatments. Source: Arora Leena, Pal Durba Remodeling of Stromal Cells and Immune Landscape in Microenvironment During Tumor Progression, Frontiers in Oncology 2021, 11, https://doi.org/10.3389/fonc.2021.596798 via Wikimedia Commons."
- **Flags:** "PDGF-b" and "TGF-b" should be written "PDGF-β" and "TGF-β" (cosmetic). Panel A of the caption says "inactive, non-invasive fibroblasts", while the image labels them "Cancer associated fibroblast (Quiescent stage)". This is consistent.
- **Text references:** none.
