# Chapter 30 Figures Inventory: Future Directions in Cancer Treatment Research

- **Repo:** medhavi-cancer, branch `main` at `c88475d` (clean). `development` and every other local and remote branch tip have the same 10 image references in these files.
- **Scope:** `content/docs/Chapter30/*.mdx` (9 pages plus `meta.json`).
- **Method:** read the `.mdx` source and run `git` history queries only. No image files were opened or viewed; "exists" means the file is present under `public/` (`ls`).
- **Numbering scheme:** `Figure 30.<page>.<n>`, from commit `dd05398` ("Renumber figures, videos and tables to Chapter.Section.Number format").

## Summary

| # | Figure | Image path | File in public/ | Page (file) |
|---|---|---|---|---|
| 1 | Figure 30.2.1 | `/images/29-1-1-1.jpg` | `public/images/29-1-1-1.jpg`: exists (125,084 B) | 2_Liquid_Biopsies… |
| 2 | Figure 30.2.2 | `/images/29-1-1-2.jpg` | `public/images/29-1-1-2.jpg`: exists (108,844 B) | 2_Liquid_Biopsies… |
| 3 | Figure 30.3.1 | `/images/29-2-3-1.jpg` | `public/images/29-2-3-1.jpg`: exists (432,742 B) | 3_Artificial_Intelligence… |
| 4 | Figure 30.4.1 | `/images/29-3-1-1.jpg` | `public/images/29-3-1-1.jpg`: exists (1,235,688 B) | 4_Organoids_and_PDX… |
| 5 | Figure 30.4.2 | `/images/29-3-2-1.jpg` | `public/images/29-3-2-1.jpg`: exists (515,959 B) | 4_Organoids_and_PDX… |
| 6 | Figure 30.4.3 | `/images/29-3-5-1.jpg` | `public/images/29-3-5-1.jpg`: exists (623,185 B) | 4_Organoids_and_PDX… |
| 7 | Figure 30.5.1 | `/images/29-4-1-1.jpg` | `public/images/29-4-1-1.jpg`: exists (245,939 B) | 5_Microbiome_and_Cancer |
| 8 | Figure 30.6.1 | `/images/29-5-3-1.jpg` | `public/images/29-5-3-1.jpg`: exists (793,942 B) | 6_Metabolic_Targeting… |
| 9 | Figure 30.7.1 | `/images/29-6-3-1.jpg` | `public/images/29-6-3-1.jpg`: exists (1,477,625 B) | 7_Novel_Combinatorial… |
| 10 | Figure 30.8.1 | `/images/29-7-1-1.jpg` | `public/images/29-7-1-1.jpg`: exists (664,692 B) | 8_Addressing_Treatment_Resistance… |

All 10 figures use the same markup: `<div align="center"><img … width="80%"/></div>` followed by a `<p>` caption with `<strong>Figure …:</strong>` and a `<small>Source: …</small>` line. Pages 1 (Introduction) and 9 (Summary) have no figures.

The image filenames start with `29-` because this chapter was Chapter 29 until commit `47dacbd` ("audit restructuring", 2026-06-29) renamed `Chapter29/` to `Chapter30/`. This is a leftover name, not a broken link.

---

## Figure details

### Figure 30.2.1: Circulating Breast Tumor Cells
- **Image path in .mdx:** `/images/29-1-1-1.jpg` (alt: "Circulating Breast Tumor Cells")
- **public/ file:** `public/images/29-1-1-1.jpg`: **exists**
- **Location:** `content/docs/Chapter30/2_Liquid_Biopsies_and_Circulating_Tumor_DNA_for_Monitoring_and_Early_Detection.mdx`, line 10 (caption line 12). Section **30.2.1 Foundations and Definition**, after the opening paragraph on liquid biopsy and cfDNA.
- **Full caption:** "Figure 30.2.1: Circulating Breast Tumor Cells: This cluster of circulating tumor cells (CTCs, shown in red) and white blood cells (shown in green) originated from the blood of a breast cancer patient. CTCs are an important focus of cancer research because they provide a key target for new treatments. By identifying the molecular adaptations and genetic mutations that allow CTCs to metastasize, researchers hope to facilitate the development of strategies for blocking metastatic cancer on a patient-by-patient basis. Source: Min Yu (Eli and Edythe Broad Center for Regenerative Medicine and Stem Cell Research at USC) / NIH National Cancer Institute"
- **Text references to "30.2.1":** none (only its own caption).

### Figure 30.2.2: Time Series of Microtentacles on a Breast Tumor Cell
- **Image path in .mdx:** `/images/29-1-1-2.jpg` (alt: "Time Series of Microtentacles on a Breast Tumor Cell")
- **public/ file:** `public/images/29-1-1-2.jpg`: **exists**
- **Location:** same file (2_Liquid_Biopsies…), line 23 (caption line 25). Section **30.2.1 Foundations and Definition**, after the "Core Components of Liquid Biopsy" list and just before heading 30.2.2.
- **Full caption:** "Figure 30.2.2: Time Series of Microtentacles on a Breast Tumor Cell: Time-lapse image series of microtentacles on the surface of a breast tumor cell (confocal frame taken each 10 seconds). Cells are held by lipid tethers on the surface of microfluidic channels to enable confocal microscopy of microtentacle dynamics. Since the microenvironments of metastasis require tumor cells to transit in a free-floating state, this cell tethering technology allows the dynamics of floating cells to be studied to improve the understanding of metastasis. Source: Stuart S. Martin / NIH National Cancer Institute"
- **Text references to "30.2.2":** none. The string "30.2.2" appears only as the heading "## 30.2.2 Technical Approaches and Methodologies" (line 28), which is a section number, not a figure reference.

### Figure 30.3.1: Leveraging AI to Improve Cancer Detection
- **Image path in .mdx:** `/images/29-2-3-1.jpg` (alt: "Leveraging AI to Improve Cancer Detection")
- **public/ file:** `public/images/29-2-3-1.jpg`: **exists**
- **Location:** `content/docs/Chapter30/3_Artificial_Intelligence_and_Machine_Learning_in_Oncology.mdx`, line 27 (caption line 29). Section **30.3.3 Clinical Decision Support Systems**, under "Diagnostic Applications".
- **Full caption:** "Figure 30.3.1: Leveraging AI to Improve Cancer Detection: This infographic illustrates how researchers are leveraging artificial intelligence (AI) to improve the detection of cervical precancer. In an NCI study in Costa Rica, an AI-based screening approach called automated visual evaluation was more sensitive in detecting cervical precancers than visual evaluation and Pap smear. Source: National Cancer Institute (NCI)"
- **Text references to "30.3.1":** none. "30.3.1" appears only as the heading "## 30.3.1 …".

### Figure 30.4.1: Xenograft Model of Prostate Cancer
- **Image path in .mdx:** `/images/29-3-1-1.jpg` (alt: "Xenograft Model of Prostate Cancer")
- **public/ file:** `public/images/29-3-1-1.jpg`: **exists**
- **Location:** `content/docs/Chapter30/4_Organoids_and_Patient_Derived_Xenografts_for_Drug_Testing.mdx`, line 14 (caption line 16). Section **30.4.1 Patient-Derived Xenograft Models**, under "Model Development" (the text around it is about glioblastoma PDX).
- **Full caption:** "Figure 30.4.1: Xenograft Model of Prostate Cancer: Wild type human prostate cells from an organoid (a man-made construct that resembles an organ). These cells have come from a xenograft where they serve as controls for the study of primary prostate cancer tumor cells, which are also injected into mice and then extracted for characterization. Source: National Institutes of Health (NIH)"
- **Text references to "30.4.1":** none (the heading "## 30.4.1 …" is a section number).

### Figure 30.4.2: Mesothelioma Microenvironment
- **Image path in .mdx:** `/images/29-3-2-1.jpg` (alt: "Mesothelioma Microenvironment")
- **public/ file:** `public/images/29-3-2-1.jpg`: **exists**
- **Location:** same file (4_Organoids…), line 28 (caption line 30). Section **30.4.2 Advantages of PDX Models Over Traditional Cell Lines**, under "Tumor Microenvironment Preservation".
- **Full caption:** "Figure 30.4.2: Mesothelioma Microenvironment: A human mesothelioma spheroid formed ex vivo in three-dimensional tissue culture and visualized by scanning electron microscopy. Cancer cell spheroids allow study of the tumor microenvironment and how it affects the ability of drugs to penetrate and kill tumor cells. Source: Mitchell Ho, Kunio Nagashima / NIH National Cancer Institute"
- **Text references to "30.4.2":** none (the heading "## 30.4.2 …" is a section number).

### Figure 30.4.3: Mobile Cancer Factories
- **Image path in .mdx:** `/images/29-3-5-1.jpg` (alt: "Mobile Cancer Factories")
- **public/ file:** `public/images/29-3-5-1.jpg`: **exists**
- **Location:** same file (4_Organoids…), line 56 (caption line 58). Section **30.4.5 Organoid Technology**, after its opening paragraph.
- **Full caption:** "Figure 30.4.3: Mobile Cancer Factories: Organoids are miniature versions of organs grown in the lab. This image shows an organoid grown from a single mammary stem cell. Researchers used this system to demonstrate how a single critical gene, Sox10, controls whether cells turn into dangerous mini "factories," rapidly churning out more copies and variants of themselves — features that in cancer cells lead to metastasis and drug resistance. Source: Geoffrey Wahl, Christopher Dravis / NIH National Cancer Institute"
- **Text references to "30.4.3":** none (the heading "## 30.4.3 Applications in Drug Development" is a section number).

### Figure 30.5.1: Finding New Ways to Help the Immune System Fight Cancer
- **Image path in .mdx:** `/images/29-4-1-1.jpg` (alt: "Finding New Ways to Help the Immune System Fight Cancer")
- **public/ file:** `public/images/29-4-1-1.jpg`: **exists**
- **Location:** `content/docs/Chapter30/5_Microbiome_and_Cancer.mdx`, line 14 (caption line 16). Section **30.5.1 Microbiome Composition and Cancer Development**, under "Carcinogenic Mechanisms".
- **Full caption:** "Figure 30.5.1: Finding New Ways to Help the Immune System Fight Cancer: Researchers are tapping into the innate immune system by harnessing dendritic cells to activate T-cell immunity, helping macrophages engulf cancer cells, and engineering natural killer cells to target cancer. Researchers are also investigating the gut microbiome's role in immunity and targeting the microbiome for cancer therapy. Source: National Cancer Institute (NCI)"
- **Text references to "30.5.1":** none (the heading "## 30.5.1 …" is a section number).

### Figure 30.6.1: Lipogenesis in Prostate Cancer
- **Image path in .mdx:** `/images/29-5-3-1.jpg` (alt: "Lipogenesis in Prostate Cancer")
- **public/ file:** `public/images/29-5-3-1.jpg`: **exists**
- **Location:** `content/docs/Chapter30/6_Metabolic_Targeting_Beyond_the_Warburg_Effect.mdx`, line 332 (caption line 334). Section **30.6.3 Novel Metabolic Targets**, subsection "Lipid Metabolism as Therapeutic Target", under "Fatty Acid Synthesis".
- **Full caption:** "Figure 30.6.1: Lipogenesis in Prostate Cancer: This image shows increased lipogenesis (formation of fatty acids, in red) in prostate cancer cells. Lipids act as important energy storage units during the spread of cancer. Therapies that disrupt lipogenesis or inhibit oncoproteins that enhance fatty acid biosynthesis could potentially block tumor metastasis. The nucleus of the cell is stained blue. Source: Subhamoy Dasgupta / NIH National Cancer Institute"
- **Text references to "30.6.1":** none (the heading "## 30.6.1 …" is a section number).

### Figure 30.7.1: Anti-Tumor Immune Response
- **Image path in .mdx:** `/images/29-6-3-1.jpg` (alt: "Anti-Tumor Immune Response")
- **public/ file:** `public/images/29-6-3-1.jpg`: **exists**
- **Location:** `content/docs/Chapter30/7_Novel_Combinatorial_Approaches.mdx`, line 242 (caption line 244). Section **30.7.3 Immunotherapy Combinations**, subsection "Immunotherapy Plus Chemotherapy/Radiation", under "Immunogenic Cell Death".
- **Full caption:** "Figure 30.7.1: Anti-Tumor Immune Response: Using a novel imaging technique called transparent tumor tomography that three-dimensionally visualizes the tumor microenvironment at single cell resolution, researchers obtained this image from a mouse model for HER2-positive breast cancer. Shown are cytotoxic T cells attacking the tumor after treatment with radiation and a PD-L1 immune checkpoint blockade therapy. Source: Steve Seung-Young Lee / NIH National Cancer Institute"
- **Text references to "30.7.1":** none (the heading "## 30.7.1 …" is a section number).

### Figure 30.8.1: Treatment-Resistant Breast Cancer Cells
- **Image path in .mdx:** `/images/29-7-1-1.jpg` (alt: "Treatment-Resistant Breast Cancer Cells")
- **public/ file:** `public/images/29-7-1-1.jpg`: **exists**
- **Location:** `content/docs/Chapter30/8_Addressing_Treatment_Resistance_and_Relapse.mdx`, line 11 (caption line 13). Section **30.8.1 Mechanisms of Treatment Resistance**, under "Primary and Acquired Resistance".
- **Full caption:** "Figure 30.8.1: Treatment-Resistant Breast Cancer Cells: Human tumors often include slowly proliferating cancer cells that resist treatment. This image shows a cluster of slow-cycling breast cancer cells (red) within a human ER+ primary breast tumor (cell nuclei in blue; rapidly cycling cancer cells in green). AKT-low cancer cells within invasive breast cancer tumors persist after combination chemotherapy and contribute to tumor progression. Source: Sheheryar Kabraji, Sridhar Ramaswamy / NIH National Cancer Institute"
- **Text references to "30.8.1":** none (the heading "## 30.8.1 …" is a section number).

---

## Flags

### Numbering gaps
**None.** Each page's figures run in order from 1 (30.2.1–2, 30.3.1, 30.4.1–3, 30.5.1, 30.6.1, 30.7.1, 30.8.1). Pages 30.1 and 30.9 have no figures. Under the Chapter.Section.Number scheme that is not a gap.

Note: the middle number is the **page** (file), not the `##` subsection. For example, Figure 30.4.3 is in subsection 30.4.5 and Figure 30.3.1 is in subsection 30.3.3, so a figure number and the heading it sits under often look alike but don't match. This follows the scheme and is not an error, but readers could find it confusing.

### Duplicate figure numbers
**None** in the current chapter. In the past, the pre-`dd05398` scheme used `Figure 29.N` / `Figure 30.N`, and the old classification content then in `Chapter30/` gave two figures the same number. That content now lives in Chapter 17 (see the history section).

### Text references to figures that don't exist
**None now.** Searches for `Figure`, `Fig.`, `Figs.` and phrases such as "shown below/above" or "see the image" found no in-text figure references in any of the 9 pages.

There used to be a dangling reference. In `3_Artificial_Intelligence_and_Machine_Learning_in_Oncology.mdx` (section 30.3.1, "Growth in Medical Literature"), the text said:
> "Figure 2 illustrates the explosive growth of ML and AI through the number of Pubmed publications over the years between 1990 and 2022. …"

No such figure (a PubMed publication-growth chart) was ever in the chapter. Its history:
- `f861e89` (2025-09-09, initial import): "Figure 2 illustrates…"
- `72d56b5` (2026-06-27, "audit 29"): renumbered to "Figure 29.3 illustrates…". This pointed at the cervical-cancer AI infographic, which shows something else.
- `47dacbd` (2026-06-29, "audit restructuring"): renumbered to "Figure 30.3 illustrates…"
- `224ef65` (2026-09-24, "Ch30 file 3: fact-check text edits"): rewritten to "The number of PubMed publications on ML and AI grew rapidly between 1990 and 2022…", which removed the reference.

Today the paragraph cites no figure, so it is not broken. But the source clearly had a publication-growth chart that was never brought into this textbook. If you want that visual, it would have to be added from scratch. No image for it exists in `public/images`.

### Figures never referred to in the text
**All 10.** No figure is cited in the body text; each one appears only in its own caption. This matches the rest of the book's style (images placed inline next to related text). Flagged because you asked.

### Repeated or near-duplicate captions
**None.** All 10 caption titles, bodies, alt texts and image paths are different. The closest pairs are related in topic, not duplicates:
- 30.2.1 "Circulating Breast Tumor Cells" and 30.8.1 "Treatment-Resistant Breast Cancer Cells": different subjects (CTC cluster vs. slow-cycling cells within a tumor).
- 30.4.1 "Xenograft Model of Prostate Cancer" and 30.6.1 "Lipogenesis in Prostate Cancer": different subjects.

Other observations (not duplicates, but worth a fact-checker's look):
- **30.4.1:** the title says "Xenograft Model", but the caption body describes wild-type cells "from an organoid" used as controls, and the figure sits in text about **glioblastoma** PDX models. The figure-to-text fit is loose.
- **30.5.1:** the caption is mainly about innate immunotherapy (dendritic cells, macrophages, NK cells) and mentions the microbiome only in its last sentence. It sits under "Carcinogenic Mechanisms" (bacterial genotoxins), so the fit is loose.
- **30.4.2:** a mesothelioma *spheroid* (ex vivo culture) is placed under "Advantages of PDX Models", next to text about brain-tumor spheroids. Related, but it is not a PDX image.
- Every caption's wording (number aside) is **identical** to the version first added in March 2026 (commits `6f7c9b6`…`599a172`), so no caption text has been edited or damaged by later merges.

### Image files under `public/images` with a `30-` prefix that this chapter doesn't use
These belong to the **old** Chapter 30 (cancer classification), not to this chapter. Listed here for completeness:
- `30-1-3-1.jpg`: used by `content/docs/Chapter17/2_Histopathological_Classification.mdx:34`
- `30-2-4-1.jpg`: used by `content/docs/Chapter17/3_Anatomical_Classification.mdx:51`
- `30-1-2.png`: **not referenced anywhere** in `content/` (see "lost in merge" below)
- `30-2-1.png`: **not referenced anywhere** in `content/` (see "lost in merge" below)

---

## Merge and commit history: were figures lost?

### Method
A script walked **every commit on every branch** (`git rev-list --all`, 25 commits touch `content/docs/Chapter30`). For each commit it compared against **each parent separately** (so both sides of a merge were checked). It collected every `<img src=…>` and `![](…)` in this chapter's 8 content files under either `Chapter29/` or `Chapter30/`, matched by filename. Any image present in a parent but missing in the child was flagged. Separately, `git log -S` traced the removed references, and `dba47eb` and `d69fbd8` were diffed against both parents.

### Result for the current chapter (Future Directions): no figures lost
- Exactly 10 image references were ever added, all on 2026-03-17 by Kalyan Kumar ("Mapping images to the subsections of chapter 29": `6f7c9b6`, `53a49b7`, `4b0fee0`, `ff7020a`, `f011827`, `403b083`, `9115ae7`, `599a172`).
- **No commit or merge ever removed** any of those 10 references. All 10 are still present, the image files exist, and caption text is unchanged apart from renumbering (29.N → 30.N → 30.S.N).
- Every branch tip (local and `origin/*`, 24 refs) has the same 10 references.

### `dba47eb`: "Merge remote-tracking branch 'origin/audit2026' into development"
- Parent 1 `e1b0ac5` (development), parent 2 `610a83c` (audit2026).
- **Compared with parent 2:** no changes to `Chapter29/` or `Chapter30/`. The merge took the audit2026 version of these directories as-is.
- **Compared with parent 1:** this merge moved Future Directions from `Chapter29/` to `Chapter30/` and renumbered its 10 captions from `Figure 29.N` to `Figure 30.N`. All 10 `<img>` tags came through. **No loss for this chapter.**
- **However, the old Chapter 30 (classification) lost 2 figures in this merge.** On the development side, `Chapter30/` still held the classification pages, which included 2 figures added on 2026-05-18 by risa-samanta. The audit2026 side had already moved those pages to `Chapter17/` from an **older** copy without these 2 figures. Because the merge took the audit2026 version, both were dropped and never came back:
  1. **"Figure 30.1: Tumor Grading System"**: `/images/30-1-2.png`, added in `0ab63c8` to `Chapter30/2_Histopathological_Classification.mdx` (after the Grade I–IV list). Caption: "Tumor grading reflects the degree of cellular differentiation as assessed by histopathology. Grade 1 tumors retain well-organized architecture and uniform nuclei resembling normal tissue; Grade 2 shows moderate loss of organization with increased nuclear variability; Grade 3 displays poorly differentiated, densely packed cells with enlarged hyperchromatic nuclei; Grade 4 tumors are undifferentiated, with extreme nuclear pleomorphism and complete loss of normal tissue architecture. Higher grade correlates with more aggressive tumor behavior."
  2. **"Figure 30.2: TNM Staging System"**: `/images/30-2-1.png`, added in `a56a887` to `Chapter30/3_Anatomical_Classification.mdx` (after the T/N/M definitions). Caption: "The TNM staging system classifies cancer severity across three dimensions: T (tumor size), N (regional lymph node involvement), and M (distant metastasis). T stage ranges from T1 (≤20 mm) to T4 (local tissue invasion); N stage reflects the number of affected regional lymph nodes from N0 (none) to N2 (four or more); M stage indicates the absence (M0) or presence (M1) of distant metastases to sites including the brain, lung, liver, and bone. Together, TNM staging guides prognosis and treatment planning in breast cancer management."
  
  Both image files are still in `public/images/` but nothing references them. That content is now **Chapter 17**, so this loss belongs in the Chapter 17 audit, not the current Chapter 30. It is recorded here because the loss happened under the `Chapter30/` path. (The other 2 old-Chapter-30 figures, `30-1-3-1.jpg` and `30-2-4-1.jpg`, came through and are in Chapter 17.)

### `d69fbd8`: "Merge branch 'development' into visual-edits"
- Parent 1 `d3e03d6` (visual-edits), parent 2 `a4f51ba` (development).
- **Compared with parent 2:** no changes to `Chapter30/`.
- **Compared with parent 1:** only 10 caption lines changed, `Figure 30.N` → `Figure 30.S.N` (the renumbering from development's `dd05398`). No `<img>` lines removed. **No figures lost.**

### Ordinary (non-merge) commits that deleted image references
- **For the current chapter: none.**
- Under the `Chapter30/` path in general:
  - `47dacbd` ("audit restructuring", 2026-06-29) moved the old classification pages (with `30-1-3-1.jpg` and `30-2-4-1.jpg`) from `Chapter30/` to `Chapter17/`. This was a move, not a loss.
  - `29f9916` ("remove orphaned chapter 30 files", Evin Gultepe, 2026-06-27) deleted the old classification files `Chapter30/5_Cancer_Staging_and_Grading.mdx` and `Chapter30/6_Conclusion.mdx`, which were no longer in the navigation. One image reference went with them: `/images/18-5-2.jpg`, captioned "Figure 18.3: Prostate Cancer Histology - Gleason Scoring". This was deliberate. `content/_audit/chapter-30-audit-log.md` records it as a copy-paste mistake from Chapter 18, with the same Gleason image already shown elsewhere (now `30-1-3-1.jpg` in Chapter 17). `public/images/18-5-2.jpg` still exists. This is old classification content and does not affect the current Chapter 30.

---

## Bottom line
- 10 figures, all present, all image files exist, numbering continuous, no duplicates, no duplicate captions.
- No figure is cited in the body text, and no text points at a missing figure (the old "Figure 2 illustrates…" PubMed-growth reference was removed in `224ef65`).
- **The current Chapter 30 has never lost a figure** in any merge (including `dba47eb` and `d69fbd8`) or ordinary commit.
- Under the `Chapter30/` path, **merge `dba47eb` dropped 2 figures from the old classification content** ("Tumor Grading System" `30-1-2.png`, "TNM Staging System" `30-2-1.png`). That content is now Chapter 17, so raise it there. (Separately, `29f9916` removed a mislabelled "Figure 18.3" Gleason image from the old classification content on purpose, as recorded in the audit log.)
