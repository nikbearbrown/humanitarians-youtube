# Chapter 19 Figure Inventory: Cancer Detection and Diagnosis

- **Repo:** medhavi-cancer, branch `main` at `c88475d` (clean working tree)
- **Chapter folder:** `content/docs/Chapter19/`
- **Pages (meta.json order):** 1_Introduction, 2_Imaging_Techniques, 3_Biopsy_and_Pathology_Histology_Cytology, 4_Molecular_Diagnostics_Biomarkers_Liquid_Biopsy, 5_Summary
- **Method:** I searched every `.mdx` file for `<img`, `![`, `Figure`/`Fig.` and image extensions, and checked file existence with `ls` only. I did not open any image file.
- **Date:** 2026-11-23

## Summary

| # | Figure no. | Page | Image path | File in public/ | Text references |
|---|---|---|---|---|---|
| 1 | 19.2.1 | 2_Imaging_Techniques | `/images/19-2-2.png` | Exists | None |
| 2 | 19.3.1 | 3_Biopsy_and_Pathology… | `/images/19-3-2.png` | Exists | None |
| – | ~~19.3.2~~ | (removed) | `/images/19-3-2b.png` | Exists, unused | None (figure is missing) |
| 3 | 19.3.3 | 3_Biopsy_and_Pathology… | `/images/19-3-3.png` | Exists | None |
| 4 | 19.3.4 | 3_Biopsy_and_Pathology… | `/images/19-3-4.png` | Exists | None |
| 5 | 19.4.1 | 4_Molecular_Diagnostics… | `/images/18-4-3.jpg` | Exists | None |

The chapter has 5 figures. The Introduction and Summary pages have none. All 5 image files exist. No sentence in the chapter text cites a figure number.

---

## Figure details

### Figure 19.2.1
- **File / section:** `2_Imaging_Techniques.mdx`, lines 35–38, under **19.2.2 Computed Tomography (CT)**, after the "Advanced CT Techniques" list
- **Image path:** `/images/19-2-2.png` → `public/images/19-2-2.png`: **exists** (6.7 MB)
- **Alt text:** "Two-Dimensional Projection vs. Cross-Sectional Volumetric Imaging"
- **Caption (full):**
  > **Figure 19.2.1: Two-Dimensional Projection vs. Cross-Sectional Volumetric Imaging:** Two-dimensional projection imaging versus cross-sectional volumetric imaging. Conventional radiography projects all tissue depths onto a single two-dimensional plane, superimposing structures and limiting soft-tissue characterization. Computed tomography instead acquires a series of thin cross-sectional slices around the body, which are reconstructed into a three-dimensional volume, allowing structures at different depths to be distinguished and evaluated independently. This distinction underlies the superior spatial resolution and staging utility of cross-sectional modalities (CT, MRI, PET) compared to conventional radiography.
- **Text references to "19.2.1":** None. The string "19.2.1" appears only as the section heading "## 19.2.1 Conventional Radiography" (line 7), which is a section number, not a figure reference.
- **Notes:** The file is named `19-2-2` but the figure is numbered 19.2.1. The name matches its section (19.2.2 CT). It is the only figure in section 19.2, so the number 19.2.1 is correct.

### Figure 19.3.1
- **File / section:** `3_Biopsy_and_Pathology_Histology_Cytology.mdx`, lines 136–139, at the end of **19.3.2 Biopsy Techniques → Excisional Biopsy: Complete Lesion Removal**, after the "guiding principle" paragraph
- **Image path:** `/images/19-3-2.png` → `public/images/19-3-2.png`: **exists** (1.1 MB)
- **Alt text:** "Sentinel Lymph Node Biopsy Procedure"
- **Caption (full):**
  > **Figure 19.3.1: Sentinel Lymph Node Biopsy:** Sentinel lymph node biopsy identifies the first lymph node(s) to which cancer cells from a primary breast tumor are likely to spread. A radioactive substance and/or blue dye is injected near the tumor and tracked using visual inspection or a gamma detection probe to locate the sentinel node. The sentinel node — and the primary tumor — are surgically removed and examined histopathologically; the absence of cancer cells indicates that further lymph node dissection is unlikely to be necessary.
- **Text references to "19.3.1":** None. The heading "## 19.3.1 Principles of Cancer Pathology" (line 7) is a section number only.
- **Notes:**
  - The file is named `19-3-2` but the figure is numbered 19.3.1.
  - **The figure's topic does not appear in the body text.** "Sentinel" appears nowhere in the chapter except this caption and its alt text. The figure sits in a section about general excisional biopsy.

### Figure 19.3.2: missing
- Not in the current chapter. See "Lost figures" below.

### Figure 19.3.3
- **File / section:** `3_Biopsy_and_Pathology_Histology_Cytology.mdx`, lines 237–240, under **19.3.3 Cytological Diagnosis → Role in Modern Cancer Diagnosis**, after the paragraph on cell block techniques (line 235)
- **Image path:** `/images/19-3-3.png` → `public/images/19-3-3.png`: **exists** (3.1 MB)
- **Alt text:** "The Cell Block Technique — Bridging Cytology and Histology"
- **Caption (full):**
  > **Figure 19.3.3: The Cell Block Technique:** The cell block technique. Cytological material obtained by exfoliation or aspiration — ordinarily examined as a loose cell smear — is instead concentrated, fixed, and embedded in paraffin, producing a solid tissue-like block that can be sectioned onto slides. This "mini-biopsy" format enables immunohistochemistry, in situ hybridization, and molecular testing on cytology specimens, extending techniques previously available only to conventional histological tissue.
- **Text references to "19.3.3":** None. The heading "## 19.3.3 Cytological Diagnosis" (line 141) is a section number only. Line 235 covers the same topic but does not cite the figure.

### Figure 19.3.4
- **File / section:** `3_Biopsy_and_Pathology_Histology_Cytology.mdx`, lines 284–287, under **19.3.4 Histopathological Analysis → Tissue Processing: From Specimen to Slide**
- **Image path:** `/images/19-3-4.png` → `public/images/19-3-4.png`: **exists** (4.7 MB)
- **Alt text:** "From Specimen to Slide — Standard Histological Tissue Processing"
- **Caption (full):**
  > **Figure 19.3.4: From Specimen to Slide:** Standard histological tissue processing, from specimen to slide. (1) Gross examination: the specimen and lesion are measured, described, and margins marked with ink before dissection. (2) Fixation: tissue is immersed in 10% buffered formalin for 6–24 hours to preserve architecture and prevent autolysis. (3) Processing and embedding: dehydration through graded alcohols, clearing in xylene, and paraffin infiltration produce a stable paraffin block. (4) Sectioning: a microtome cuts 3–5 μm sections, floated on a water bath and mounted on glass slides. (5) Staining: sections are deparaffinized, rehydrated, and stained with hematoxylin (nuclei, blue-purple) and eosin (cytoplasm/matrix, pink). Once tissue is fixed in formalin, studies requiring fresh tissue — including certain microbiological cultures, flow cytometry, and select immunohistochemistry protocols — can no longer be performed, making pre-fixation consultation with pathology essential.
- **Text references to "19.3.4":** None. The heading "## 19.3.4 Histopathological Analysis" (line 242) is a section number only.

### Figure 19.4.1
- **File / section:** `4_Molecular_Diagnostics_Biomarkers_Liquid_Biopsy.mdx`, lines 74–78, under **19.4.3 Liquid Biopsy Technologies → Circulating Tumor Cells (CTCs)**
- **Image path:** `/images/18-4-3.jpg` → `public/images/18-4-3.jpg`: **exists** (125 KB)
- **Alt text:** "Circulating Breast Tumor Cells"
- **Caption (full):**
  > **Figure 19.4.1: Circulating Tumor Cells (CTCs):** This cluster of circulating tumor cells (CTCs, shown in red) and white blood cells (shown in green) originated from the blood of a breast cancer patient. CTCs are an important focus of cancer research because they provide a key target for new treatments. By identifying the molecular adaptations and genetic mutations that allow CTCs to metastasize, researchers hope to facilitate the development of strategies for blocking metastatic cancer.
  > *Source: Min Yu, Eli and Edythe Broad Center for Regenerative Medicine and Stem Cell Research at USC / NIH National Cancer Institute*
- **Text references to "19.4.1":** None. The heading "## 19.4.1 Cancer Biomarkers" (line 7) is a section number only.
- **Notes:**
  - The file is named for Chapter 18 (`18-4-3.jpg`) but is used in Chapter 19. No other chapter uses it.
  - This is the only figure with a source credit.
  - This figure was numbered "Figure 19.2" until merge d69fbd8, which renumbered it to 19.4.1.

---

## Flags

### 1. Numbering gaps
- **19.3.2 is missing.** Section 19.3 runs 19.3.1 → 19.3.3 → 19.3.4. The figure was removed (see "Lost figures" below).
- Figures are numbered per section (Chapter.Section.N). Sections 19.1 and 19.5 have no figures, which is expected, not a gap.

### 2. Duplicate figure numbers
- None. Note, though, that every figure number is also used as a section heading number (e.g. Figure 19.3.3 and heading "19.3.3 Cytological Diagnosis"). That's a result of the numbering scheme, not a duplicate, but it means a bare "see 19.3.3" in the text would be ambiguous.

### 3. Text references to figures that don't exist
- None. The text cites no figures at all.

### 4. Figures never referred to in the text
- **All 5 figures** (19.2.1, 19.3.1, 19.3.3, 19.3.4, 19.4.1) are never cited in the body text.
- Figure 19.3.1 (sentinel lymph node biopsy) also has no matching discussion in the text.

### 5. Repeated or near-duplicate captions
- No two captions duplicate each other.
- In three captions, the first sentence repeats the bold title:
  - 19.2.1: "Two-Dimensional Projection vs. Cross-Sectional Volumetric Imaging:" → "Two-dimensional projection imaging versus cross-sectional volumetric imaging."
  - 19.3.3: "The Cell Block Technique:" → "The cell block technique."
  - 19.3.4: "From Specimen to Slide:" → "Standard histological tissue processing, from specimen to slide."
- Caption 19.3.3 repeats body line 235 (cell blocks as paraffin-embedded "mini-biopsies").

### 6. Other observations
- Filenames don't match figure numbers for 19.2.1 (`19-2-2.png`), 19.3.1 (`19-3-2.png`) and 19.4.1 (`18-4-3.jpg`).
- Orphan image: `public/images/19-3-2b.png` exists but no chapter uses it. It belongs to the missing Figure 19.3.2.

---

## Lost figures

### Merge dba47eb (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development"): no figures lost
- First parent `e1b0ac5`: the old Chapter 19 (Goals of Cancer Treatment, Multidisciplinary Approach, Personalized Medicine, Conclusion) had **no figures**.
- Second parent `610a83c` (audit2026): the new Chapter 19 had **one figure**, "Figure 19.2: Circulating Tumor Cells (CTCs)", using `/images/18-4-3.jpg`.
- Merge result: identical to the second parent for `content/docs/Chapter19/` (the diff is empty). The CTC figure was kept.
- **Conclusion:** dba47eb did not drop any Chapter 19 figures.

### Merge d69fbd8 (2026-09-17, risa-samanta, "Merge branch 'development' into visual-edits"): Figure 19.3.2 lost
I found this while checking the chapter history. It is outside the commit you asked about.
- Commit `e6a562b` (2026-09-16, "Mapping images to chapter 19 subsection") added Figures 19.3.2, 19.3.3 and 19.3.4 to `3_Biopsy_and_Pathology_Histology_Cytology.mdx`.
- Figure 19.3.2 was in every visual-edits commit up to `d3e03d6`. Merge `d69fbd8`, which combined visual-edits with development (`a4f51ba`, PR #47 "renumber-all"), deleted its 5-line block. The development side never had the figure, so the merge resolution kept development's version of that part of the file. The same merge renamed the CTC figure from 19.2 to 19.4.1.
- **Lost figure as it was in e6a562b:**
  - Position: right after Figure 19.3.1, at the end of 19.3.2 Biopsy Techniques → Excisional Biopsy
  - Image: `/images/19-3-2b.png` (the file still exists in `public/images/`)
  - Alt: "Incisional vs. Excisional Biopsy — Diagnostic and Clinical Comparison"
  - Caption:
    > **Figure 19.3.2: Incisional vs. Excisional Biopsy:** Comparison of incisional and excisional biopsy approaches. Incisional biopsy samples only a portion of a lesion, preserving the remainder for definitive treatment planning; it is preferred for large or inoperable lesions, cases requiring neoadjuvant therapy, and situations where complete excision would cause unacceptable functional or cosmetic morbidity, but carries a risk of sampling error in heterogeneous tumors. Excisional biopsy removes the entire lesion, providing complete architectural assessment and surgical margins, and may serve as definitive therapy for small lesions (e.g., early breast cancer); it is preferred for suspected melanoma requiring accurate Breslow depth measurement, but is not technically feasible for very large or anatomically constrained lesions and eliminates landmarks needed for any subsequent oncologic surgery.
- To restore it, re-insert the block from `git show e6a562b:content/docs/Chapter19/3_Biopsy_and_Pathology_Histology_Cytology.mdx` (lines 141–145) after Figure 19.3.1. Before doing that, check whether the caption still matches the text, since the chapter has had fact-check edits since then.
