# Chapter 4 Figures Inventory

**Chapter:** 4. Genetics and Genomic Instability in Cancer
**Source directory:** `medhavi-cancer/content/docs/Chapter4/`
**Repo state:** `main` @ `84a9122` (clean)
**Page order (from `meta.json`):** 1_Introduction → 2_DNA_Structure_and_Replication → 3_Mutations_Types_and_Consequences → 4_Chromosomal_Abnormalities → 5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer → 6_Genomic_Instability → 7_Summary

**Total figures in the current chapter: 14** (plus 3 videos, listed separately).

Every figure uses the same markup: `<div align="center"><img src="/images/…" alt="…" width="80%"/></div>` followed by a `<p><em><strong>Figure X.Y.Z: Title:</strong> caption … <small>Source: …</small></em></p>`. Figure numbers follow the Chapter.Page.Sequence scheme (commit `dd05398`, "Renumber figures, videos and tables to Chapter.Section.Number format"). Image **file names** still follow the older section numbering (for example, `4-1-x` files sit on page 4.2 and `4-2-x` files on page 4.3).

---

## Summary table

| # | Figure no. | Image path in .mdx | File in `public/` | Exists | File (line) | Section | In-text refs |
|---|---|---|---|---|---|---|---|
| 1 | 4.2.1 | `/images/4-1-1.jpg` | `public/images/4-1-1.jpg` | Yes (370,750 B, 962×1593 JPEG) | 2_DNA_Structure_and_Replication.mdx (L7–11) | Page intro, before 4.2.1 | None |
| 2 | 4.2.2 | `/images/4-1-1.png` | `public/images/4-1-1.png` | Yes (983,735 B, 1024×1024 PNG) | 2_DNA_Structure_and_Replication.mdx (L29–32) | 4.2.1 DNA Structure and Organization › Chromatin Organization | None |
| 3 | 4.2.3 | `/images/4-1-2.jpg` | `public/images/4-1-2.jpg` | Yes (133,838 B, 928×1500 JPEG) | 2_DNA_Structure_and_Replication.mdx (L36–40) | 4.2.2 DNA Replication Process (top of section) | None |
| 4 | 4.2.4 | `/images/4-1-4-1.jpg` | `public/images/4-1-4-1.jpg` | Yes (1,613,904 B, 4266×4266 JPEG) | 2_DNA_Structure_and_Replication.mdx (L82–86) | 4.2.4 DNA Replication and Cancer › Replication Stress and Genomic Instability | None |
| 5 | 4.2.5 | `/images/4-1-4-2.jpg` | `public/images/4-1-4-2.jpg` | Yes (180,761 B, 1500×1500 JPEG) | 2_DNA_Structure_and_Replication.mdx (L90–94) | 4.2.4 DNA Replication and Cancer › Replication Stress and Genomic Instability | None |
| 6 | 4.3.1 | `/images/4-2-2-1.jpg` | `public/images/4-2-2-1.jpg` | Yes (787,293 B, 1350×900 JPEG) | 3_Mutations_Types_and_Consequences.mdx (L41–45) | 4.3.2 Functional Consequences of Mutations › Mechanisms of Oncogene Activation | None |
| 7 | 4.3.2 | `/images/4-2-2-2.jpg` | `public/images/4-2-2-2.jpg` | Yes (702,191 B, 900×1110 JPEG) | 3_Mutations_Types_and_Consequences.mdx (L51–55) | 4.3.2 › Mechanisms of Oncogene Activation | None |
| 8 | 4.3.3 | `/images/4-2-2-3.jpg` | `public/images/4-2-2-3.jpg` | Yes (49,952 B, 960×540 JPEG) | 3_Mutations_Types_and_Consequences.mdx (L61–65) | 4.3.2 › Loss-of-Function Mutations and Tumor Suppressors | None |
| 9 | 4.3.4 | `/images/4-2-2b.png` | `public/images/4-2-2b.png` | Yes (1,957,545 B, 2048×2048; **JPEG data with a `.png` extension**) | 3_Mutations_Types_and_Consequences.mdx (L105–108) | 4.3.2 › Key Tumor Suppressor Mechanisms › Retinoblastoma (RB1) Gene | None |
| 10 | 4.4.1 | `/images/4-3.png` | `public/images/4-3.png` | Yes (864,469 B, 1024×1024 PNG) | 4_Chromosomal_Abnormalities.mdx (L23–26) | 4.4.1 Types and Prevalence › Structural Abnormalities | None |
| 11 | 4.4.2 | `/images/4-3-1.jpg` | `public/images/4-3-1.jpg` | Yes (18,636 B, 480×360 JPEG) | 4_Chromosomal_Abnormalities.mdx (L94–98) | 4.4.11 Diagnostic and Prognostic Implications | None |
| 12 | 4.5.1 | `/images/4-4-2b.png` | `public/images/4-4-2b.png` | Yes (1,597,110 B, 2048×2048; **JPEG data with a `.png` extension**) | 5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx (L33–36) | 4.5.2 Major DNA Repair Pathways › Nucleotide Excision Repair | None |
| 13 | 4.5.2 | `/images/4-4-2d.png` | `public/images/4-4-2d.png` | Yes (1,859,432 B, 2048×2048; **JPEG data with a `.png` extension**) | 5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx (L50–53) | 4.5.2 › Double-Strand Break Repair | None |
| 14 | 4.6.1 | `/images/4-5-1.jpg` | `public/images/4-5-1.jpg` | Yes (471,757 B, 1320×1098 JPEG) | 6_Genomic_Instability.mdx (L11–15) | 4.6.1 Cancer as an Evolutionary Process | None |

All 14 referenced image files exist under `public/images/`, and the file names match in case.

### Videos (not figures, listed for completeness)

| Video no. | Path in .mdx | File(s) in `public/videos/` | File (line) | Section |
|---|---|---|---|---|
| 4.3.1: Normal TP53 Function | `/videos/4-2-2a.mp4` + `/videos/4-2-2a.vtt` | Both exist (3,232,821 B; 802 B) | 3_Mutations_Types_and_Consequences.mdx (L83–89) | 4.3.2 › TP53: The Guardian of the Genome |
| 4.3.2: Loss of TP53 Function | `/videos/4-2-2b.mp4` + `/videos/4-2-2b.vtt` | Both exist (2,388,056 B; 648 B) | 3_Mutations_Types_and_Consequences.mdx (L91–97) | 4.3.2 › TP53: The Guardian of the Genome |
| 4.5.1: Base Excision Repair | `/videos/4-4-2a.mp4` + `/videos/4-4-2a.vtt` | Both exist (2,886,186 B; 842 B) | 5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx (L19–25) | 4.5.2 › Base Excision Repair |

Videos and figures are numbered separately, so "Video 4.5.1" and "Figure 4.5.1" both exist on page 4.5. This is consistent with the scheme but could confuse readers.

---

## Figure details

### Figure 4.2.1: Genetic Changes and Cancer
- **Image path:** `/images/4-1-1.jpg` → `public/images/4-1-1.jpg`: **exists**
- **Alt text:** "Genetic Changes and Cancer"
- **Location:** `2_DNA_Structure_and_Replication.mdx` L7–11, page intro (after the opening paragraph, before `## 4.2.1`)
- **Caption:** Genes contain information to make proteins, and proteins control many important functions like cell growth. Genetic mutations can change how proteins function. Some types of genetic mutations change proteins in ways that cause healthy cells to become cancerous.
- **Source line:** National Cancer Institute (NCI)
- **In-text references:** None
- **Notes:** The image is the full NCI "Genetic Changes and Cancer" infographic: "How genetic information creates proteins" on top and "Types of genetic mutations in cancer" below. The caption is **word for word the same** as Chapter 1's Figure 1.4.1 caption (`Chapter1/4_DNA_RNA_and_Protein_Synthesis.mdx` L8). That figure's image, `1-4.jpg`, is the top half of the same infographic (see cross-chapter section).

### Figure 4.2.2: DNA Structure and Organization
- **Image path:** `/images/4-1-1.png` → `public/images/4-1-1.png`: **exists**
- **Alt text:** "Hierarchical Organization of DNA"
- **Location:** `2_DNA_Structure_and_Replication.mdx` L29–32, section **4.2.1 DNA Structure and Organization › Chromatin Organization** (end of section)
- **Caption:** DNA is organized hierarchically within the cell: most DNA resides in the nucleus, coiled around histone proteins to form nucleosomes, which are further compacted into chromosomes. The DNA molecule consists of two strands twisted into a double helix, held together by complementary base pairs — adenine (A) with thymine (T), and guanine (G) with cytosine (C). Genes are discrete segments of DNA that encode specific genetic information.
- **Source line:** none
- **In-text references:** None
- **Notes:**
  - The figure title matches the section heading "4.2.1 DNA Structure and Organization" exactly. The alt text uses a different title.
  - The file name is the same as Figure 4.2.1's (`4-1-1`) except for the extension (`.png` vs `.jpg`), which makes the two easy to mix up.
  - This is a redrawn graphic (Cell → Chromosome → Nucleosome → Gene → DNA double helix) added in `d51f32d` (2026-08-07).

### Figure 4.2.3: Cells Dividing
- **Image path:** `/images/4-1-2.jpg` → `public/images/4-1-2.jpg`: **exists**
- **Alt text:** "Cells Dividing"
- **Location:** `2_DNA_Structure_and_Replication.mdx` L36–40, section **4.2.2 DNA Replication Process**, directly under the heading and before any text
- **Caption:** A cell division observed. Cancer risk increases with the rate of cell divisions.
- **Source line:** Thomas Ried / NIH National Cancer Institute
- **In-text references:** None
- **Notes:** The image is a fluorescence micrograph of a cell late in division (cytokinesis). It shows cell division, not DNA replication, which is what the section covers. The claim "Cancer risk increases with the rate of cell divisions" does not appear anywhere in the chapter text.

### Figure 4.2.4: Chromosomal Instability in Breast Cancer Cells
- **Image path:** `/images/4-1-4-1.jpg` → `public/images/4-1-4-1.jpg`: **exists**
- **Alt text:** "Chromosomal Instability in Breast Cancer Cells"
- **Location:** `2_DNA_Structure_and_Replication.mdx` L82–86, section **4.2.4 DNA Replication and Cancer › Replication Stress and Genomic Instability**
- **Caption:** Visualization of the enormous degree of chromosomal instability in primary breast cancers using fluorescence in situ hybridization to identify copy number changes of specific chromosomes and oncogenes.
- **Source line:** Thomas Ried / NIH National Cancer Institute
- **In-text references:** None
- **Notes:** At 4266×4266 and 1.6 MB, this is the largest image in the chapter. It is shown at 80% width, so it could be downsized. See the near-duplicate caption note under Figure 4.2.5.

### Figure 4.2.5: Brain Cancer Chromosomes
- **Image path:** `/images/4-1-4-2.jpg` → `public/images/4-1-4-2.jpg`: **exists**
- **Alt text:** "Brain Cancer Chromosomes"
- **Location:** `2_DNA_Structure_and_Replication.mdx` L90–94, section **4.2.4 › Replication Stress and Genomic Instability**
- **Caption:** Chromosomes prepared from a malignant glioblastoma visualized by spectral karyotyping (SKY) reveal an enormous degree of chromosomal instability — a hallmark of cancer.
- **Source line:** Thomas Ried / NIH National Cancer Institute
- **In-text references:** None
- **Notes:** This caption and Figure 4.2.4's caption both use the phrase "enormous degree of chromosomal instability". Both figures are in the same subsection, 8 lines apart.

### Figure 4.3.1: Oncogenes
- **Image path:** `/images/4-2-2-1.jpg` → `public/images/4-2-2-1.jpg`: **exists**
- **Alt text:** "Oncogenes"
- **Location:** `3_Mutations_Types_and_Consequences.mdx` L41–45, section **4.3.2 Functional Consequences of Mutations › Mechanisms of Oncogene Activation**
- **Caption:** This graphic illustrates the stages of how a normal cell is converted to a cancer cell when an oncogene becomes activated.
- **Source line:** NIH National Cancer Institute
- **In-text references:** None
- **Notes:**
  - **The file is byte-identical to images used in Chapters 5 and 9**, and the caption matches theirs (see cross-chapter section).
  - The paragraph right after the figure (L47) begins "The fused chromosome is known as the Philadelphia chromosome…". Neither this figure nor the text before it mentions a fused chromosome, so "the fused chromosome" has nothing to refer to. The Philadelphia chromosome is first explained on page 4.4 (Figure 4.4.1).

### Figure 4.3.2: Electron Micrograph of an Oncogene
- **Image path:** `/images/4-2-2-2.jpg` → `public/images/4-2-2-2.jpg`: **exists**
- **Alt text:** "Electron Micrograph of an Oncogene"
- **Location:** `3_Mutations_Types_and_Consequences.mdx` L51–55, section **4.3.2 › Mechanisms of Oncogene Activation**
- **Caption:** An electron micrograph of an oncogene in a cancer cell. Oncogenes have counterparts in normal cells called proto-oncogenes that control normal cell growth.
- **Source line:** NIH National Cancer Institute
- **In-text references:** None
- **Notes:** The image shows spread strands of DNA, not something that can be identified as "an oncogene in a cancer cell". The wording follows the NCI Visuals Online description, but it is worth checking during fact-checking.

### Figure 4.3.3: What Are Tumor Suppressor Genes?
- **Image path:** `/images/4-2-2-3.jpg` → `public/images/4-2-2-3.jpg`: **exists**
- **Alt text:** "Tumor Suppressor Genes"
- **Location:** `3_Mutations_Types_and_Consequences.mdx` L61–65, section **4.3.2 › Loss-of-Function Mutations and Tumor Suppressors**
- **Caption:** In normal cells, tumor suppressor genes prevent cancer by slowing or stopping cell growth. DNA changes that inactivate tumor suppressor genes can lead to uncontrolled cell growth and cancer.
- **Source line:** National Cancer Institute (NCI)
- **In-text references:** None
- **Notes:** **The file is byte-identical to images used in Chapters 2, 6 and 10, and all four captions are identical** (see cross-chapter section). The title ends in "?:" ("What Are Tumor Suppressor Genes?:"), which looks awkward.

### Figure 4.3.4: Normal RB Function versus RB Inactivation
- **Image path:** `/images/4-2-2b.png` → `public/images/4-2-2b.png`: **exists**. The file holds JPEG data despite its `.png` extension.
- **Alt text:** "Normal RB Function versus RB Inactivation"
- **Location:** `3_Mutations_Types_and_Consequences.mdx` L105–108, section **4.3.2 › Key Tumor Suppressor Mechanisms › Retinoblastoma (RB1) Gene**
- **Caption:** Normal RB function (left) versus RB inactivation (right). In its hypophosphorylated state, RB binds and sequesters the E2F transcription factor, preventing G1-to-S phase transition and maintaining controlled cell division. Loss of RB releases E2F, permitting unrestrained progression through the cell cycle and unchecked proliferation. RB inactivation is implicated in bladder, breast, and lung cancers.
- **Source line:** none
- **In-text references:** None
- **Notes:**
  - The caption repeats the text closely: L101 says "when hypophosphorylated, binds and inhibits E2F", and L103 lists "bladder, breast, and lung carcinomas".
  - The image file has the same base name as the video `/videos/4-2-2b.mp4` (Video 4.3.2, Loss of TP53 Function), which sits on the same page. They are in different folders, so nothing breaks, but the names are easy to confuse.
  - The image label reads "RB Inactivated", while the alt text and caption say "RB Inactivation". The difference is minor.

### Figure 4.4.1: The Philadelphia Chromosome
- **Image path:** `/images/4-3.png` → `public/images/4-3.png`: **exists**
- **Alt text:** "The Philadelphia Chromosome"
- **Location:** `4_Chromosomal_Abnormalities.mdx` L23–26, section **4.4.1 Types and Prevalence of Chromosomal Abnormalities › Structural Abnormalities**
- **Caption:** The Philadelphia chromosome results from a reciprocal translocation between chromosomes 9 and 22, in which the ABL1 gene on chromosome 9 breaks off and fuses with the BCR gene on chromosome 22, forming the BCR::ABL1 fusion gene. This abnormal chromosome 22 — the Philadelphia chromosome — encodes a constitutively active tyrosine kinase that drives uncontrolled cell proliferation and is the defining molecular lesion in chronic myelogenous leukemia (CML).
- **Source line:** none
- **In-text references:** None
- **Notes:** **The caption describes only one-third of the image.** The image has three panels: "1 — Deletion", "2 — Amplification" and "3 — Translocation — Philadelphia Chromosome". The caption and the title cover only panel 3. The paragraph just above (L21) says "deletions are the most common, followed by amplifications and then unbalanced translocations", so the caption could cover all three panels.

### Figure 4.4.2: MEN2A Pedigree
- **Image path:** `/images/4-3-1.jpg` → `public/images/4-3-1.jpg`: **exists**
- **Alt text:** "MEN2A Pedigree"
- **Location:** `4_Chromosomal_Abnormalities.mdx` L94–98, section **4.4.11 Diagnostic and Prognostic Implications**
- **Caption:** Pedigree showing some of the classic features of a family with a deleterious RET mutation across four generations, including affected family members with medullary thyroid cancer, pheochromocytoma, and hyperparathyroidism.
- **Source line:** National Cancer Institute
- **In-text references:** None
- **Notes:**
  - At 480×360 and 18.6 KB, this is the lowest-resolution image in the chapter, and it is shown at 80% width.
  - **The figure doesn't fit the topic.** MEN2A comes from a germline RET point mutation, not a chromosomal abnormality. Neither MEN2A nor RET is mentioned anywhere in Chapter 4's text.
  - The paragraph right after the figure (L100) reads like a caption for a figure that isn't there: "Chromosomes from a breast tumor displaying abnormalities in structure and number. Chromosomes were prepared from a breast tumor cell in metaphase, spread on a glass slide, and stained…" (see Flags).
  - Commit `f4c5b84`, which added this figure, is titled "Uploading images for chapter 2 section 2.5.2". The figure may have been meant for Chapter 2 (hereditary cancer) and ended up here.

### Figure 4.5.1: Nucleotide Excision Repair
- **Image path:** `/images/4-4-2b.png` → `public/images/4-4-2b.png`: **exists**. The file holds JPEG data despite its `.png` extension.
- **Alt text:** "Nucleotide Excision Repair"
- **Location:** `5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx` L33–36, section **4.5.2 Major DNA Repair Pathways › Nucleotide Excision Repair**
- **Caption:** Nucleotide excision repair removes bulky DNA lesions such as UV-induced pyrimidine dimers by cutting out the damaged segment and resynthesizing the missing strand.
- **Source line:** none
- **In-text references:** None
- **Notes:** The file is byte-identical to the unused `public/images/4-4-2-1.png` (see Orphans).

### Figure 4.5.2: Double-Strand Break Repair
- **Image path:** `/images/4-4-2d.png` → `public/images/4-4-2d.png`: **exists**. The file holds JPEG data despite its `.png` extension.
- **Alt text:** "Double-Strand Break Repair"
- **Location:** `5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx` L50–53, section **4.5.2 › Double-Strand Break Repair**
- **Caption:** Double-strand breaks are the most dangerous form of DNA damage — ATM kinase detects the break and activates repair pathways to prevent chromosomal breakdown and cancer development.
- **Source line:** none
- **In-text references:** None
- **Notes:**
  - The file is byte-identical to the unused `public/images/4-4-2-2.png` (see Orphans).
  - The image's third panel shows the two repair outcomes, homologous recombination and non-homologous end joining. Neither the caption nor the chapter text names them.
  - The caption says double-strand breaks are "the most dangerous" form of DNA damage. The text (L48) says only "a potentially dangerous type", so the caption claims more than the text.

### Figure 4.6.1: Dividing Cells Showing Chromosomes and Cell Skeleton
- **Image path:** `/images/4-5-1.jpg` → `public/images/4-5-1.jpg`: **exists**
- **Alt text:** "Dividing Cells Showing Chromosomes and Cell Skeleton"
- **Location:** `6_Genomic_Instability.mdx` L11–15, section **4.6.1 Cancer as an Evolutionary Process**
- **Caption:** This pig cell is in the process of dividing. The chromosomes (purple) have already replicated and the duplicates are being pulled apart by fibers of the cell skeleton known as microtubules (green). Studies of cell division yield knowledge critical to advancing understanding of many human diseases, including cancer.
- **Source line:** Nasser Rusan / NIH National Cancer Institute
- **In-text references:** None
- **Notes:** The title says "Dividing Cells" (plural), but the caption describes one cell ("This pig cell"). Like Figure 4.2.3, this image shows cell division. Neither is a near-duplicate of the other.

---

## Per-page check

| Page | Lines | Figures | Videos | Figure references in text |
|---|---|---|---|---|
| 1_Introduction.mdx | 9 | 0 | 0 | 0 |
| 2_DNA_Structure_and_Replication.mdx | 122 | 5 (4.2.1–4.2.5) | 0 | 0 |
| 3_Mutations_Types_and_Consequences.mdx | 136 | 4 (4.3.1–4.3.4) | 2 (4.3.1–4.3.2) | 0 |
| 4_Chromosomal_Abnormalities.mdx | 102 | 2 (4.4.1–4.4.2) | 0 | 0 |
| 5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx | 75 | 2 (4.5.1–4.5.2) | 1 (4.5.1) | 0 (one implied, see below) |
| 6_Genomic_Instability.mdx | 59 | 1 (4.6.1) | 0 | 0 |
| 7_Summary.mdx | 11 | 0 | 0 | 0 |

The pages were searched for "Figure", "Fig.", "shown", "illustrat", "depicted", "below", "above", "image", "diagram", "graphic" and "panel". Apart from the captions themselves, **no line refers to a figure by number.** Matches that are not figure references: `2_…` L58 ("were shown to be polymerized"), L110 ("As recently shown"); `3_…` L27 ("evidence has shown"); `6_…` L19 ("can be shown to have"), L59 ("Studies have shown").

---

## Flags

| Check | Result |
|---|---|
| Numbering gaps | **None.** Each page's figures run in order from .1: 4.2.1–4.2.5, 4.3.1–4.3.4, 4.4.1–4.4.2, 4.5.1–4.5.2, 4.6.1. Pages 4.1 and 4.7 have no figures, which is expected. Videos are also in order: 4.3.1–4.3.2, 4.5.1. |
| Duplicate figure numbers | **None** among figures. "Figure 4.5.1" and "Video 4.5.1" share a number but are different types of item. |
| Text references to figures that don't exist | **None by number.** One sentence implies a figure that isn't there, and one paragraph looks like a leftover caption (see the next two rows). |
| Implied reference to a missing figure | `5_DNA_Repair_…` L17: "As an example of the general mechanism of base excision repair, **the removal of a deaminated C by uracil DNA glycosylase is shown.**" No figure shows this. Video 4.5.1 (Base Excision Repair) follows at L19–25, and its caption doesn't mention uracil DNA glycosylase or a deaminated C. The sentence seems to come from a textbook figure legend. |
| Text that looks like a stray caption | `4_Chromosomal_Abnormalities.mdx` L100: "Chromosomes from a breast tumor displaying abnormalities in structure and number. Chromosomes were prepared from a breast tumor cell in metaphase, spread on a glass slide, and stained with a general DNA stain or a combination of fluorescent stains…". This reads like a figure legend, but there's no matching image. `3_Mutations_…` L49: "Example of oncogene to proto-oncogene conversion after a point mutation." This is also caption-like, and it has the direction backwards: proto-oncogenes are converted to oncogenes. |
| Figures never referred to in the text | **All 14.** No figure is mentioned in the text by number. All three videos are also never mentioned. |
| Repeated / near-duplicate captions (within chapter) | **4.2.4 / 4.2.5:** both use "enormous degree of chromosomal instability", in the same subsection. **4.2.2:** the title matches its section heading (4.2.1 DNA Structure and Organization). **Video 4.3.1 + Video 4.3.2** together repeat the TP53 text at L79–81 almost word for word ("up to 50% of all cancers", "leukemias, lymphomas, sarcomas, brain tumors, … breast, colon, and lung"). **4.3.4** repeats L101/L103. No two captions in the chapter are identical. |
| Repeated captions (other chapters) | **4.2.1** has the same caption as **Figure 1.4.1** (Chapter 1). **4.3.1** has the same caption as **Figure 5.2.1**, and Figure 9.6.1 starts with the same sentence. **4.3.3** has the same title and caption as **Figures 2.1.3, 6.2.1 and 10.3.1**. |
| Caption describes only part of the image | **4.4.1** (deletion, amplification and translocation panels; the caption covers only the Philadelphia translocation). **4.5.2** (homologous recombination and non-homologous end joining are shown but not named). |
| Off-topic placement | **4.4.2** MEN2A pedigree (a RET point mutation) placed under chromosomal abnormalities. Neither MEN2A nor RET appears in the text. **4.2.3** (cell division) is placed under "DNA Replication Process". |
| Wrong file extensions | `4-2-2b.png`, `4-4-2b.png`, `4-4-2d.png` (and the unused `4-2-2-4.png`, `4-4-2-1.png`, `4-4-2-2.png`) contain **JPEG data** with a `.png` extension. Browsers sniff the content, so they display correctly, but the names are misleading. |
| Orphaned Chapter 4 image files in `public/images/` | **3:** `4-2-2-4.png`, `4-4-2-1.png`, `4-4-2-2.png`. No page in the repo references them. Details below. |

---

## Cross-chapter identical images

All 210 image files under `public/` were compared by SHA-256 hash. Two of Chapter 4's 14 images are **byte-identical** to images used in other chapters:

| Ch 4 figure | Ch 4 file | Identical file(s) | Used as |
|---|---|---|---|
| 4.3.1 Oncogenes | `4-2-2-1.jpg` | `5-1-1.jpg` | **Figure 5.2.1: Oncogenes**, `Chapter5/2_Discovery_of_Oncogenes.mdx` L8. Same caption. |
| | | `9-5-1.jpg` | **Figure 9.6.1: Oncogenes**, `Chapter9/6_Oncogenes_and_Cell_Cycle_Dysregulation.mdx` L14. Same first sentence, followed by more text. |
| 4.3.3 What Are Tumor Suppressor Genes? | `4-2-2-3.jpg` | `2-1-3.jpg` | **Figure 2.1.3: What Are Tumor Suppressor Genes?**, `Chapter2/1_Defining_Cancer_Uncontrolled_Growth_and_Invasion.mdx` L49. Same caption. |
| | | `6-1-2.jpg` | **Figure 6.2.1: What Are Tumor Suppressor Genes?**, `Chapter6/2_Discovery_and_Function_of_Tumor_Suppressor_Genes.mdx` L28. Same caption. |
| | | `10-2-2.jpg` | **Figure 10.3.1: What Are Tumor Suppressor Genes?**, `Chapter10/3_Evasion_of_Apoptosis_by_Cancer_Cells.mdx` L30. Same caption. |

No page outside Chapter 4 points at a `/images/4-…` path. The reuse is done through separate copies of the same file.

**Near-duplicate (same source, different file):**
- **4.2.1** `4-1-1.jpg` (962×1593, full NCI "Genetic Changes and Cancer" infographic) and Chapter 1 **Figure 1.4.1** `1-4.jpg` (1924×1612). The Chapter 1 file is the top half of the same infographic ("How genetic information creates proteins"), and the captions are identical. A reader will see the same graphic and caption in Chapter 1 and again in Chapter 4.

**Compared visually and found to be different images** (similar topics only): 4.2.2 `4-1-1.png` vs Ch 1 Fig 1.4.2 `1-4-1.png` (both DNA packaging, drawn differently); 4.3.4 `4-2-2b.png` vs Ch 6 Fig 6.4.2 `6-4-2.png` (both about Rb, different content); 4.2.1 `4-1-1.jpg` vs Ch 2 Fig 2.5.1 `2-5-2-1.jpg` (a different NCI graphic, "What Causes Genetic Changes?"). The other Chapter 4 images had no matching titles or caption text in any other chapter.

---

## Orphaned files and history

Three Chapter 4 image files exist in `public/images/` but are not referenced anywhere:

| File | Size | Byte-identical to | What it is |
|---|---|---|---|
| `4-2-2-4.png` | 1,515,291 B, 2048×2048 (JPEG data) | — (unique) | A combined still image, "Normal TP53 Function / Loss of TP53". It covers the same content as Videos 4.3.1 and 4.3.2. |
| `4-4-2-1.png` | 1,597,110 B | `4-4-2b.png` (Figure 4.5.1) | An older copy of the Nucleotide Excision Repair image |
| `4-4-2-2.png` | 1,859,432 B | `4-4-2d.png` (Figure 4.5.2) | An older copy of the Double-Strand Break Repair image |

**History:** Kalyan Kumar added all three on 2026-04-12 ("Mapping REDRAWN images to the subsections of chapter 4", `5613521` and `c3a7c32`). The `.mdx` pointed at `.jpg` paths (`/images/4-2-2-4.jpg`, `/images/4-4-2-1.jpg`, `/images/4-4-2-2.jpg`), but the files were uploaded with `.png` names, so those paths would not have loaded. The references were dropped in merge **`dba47eb`** (2026-07-03, dhruv0206, "Merge remote-tracking branch 'origin/audit2026' into development"). Chapter 3's figures were lost in the same merge. Afterwards:
- Risa Samanta re-added NER and DSB on 2026-08-10 (`35ab536`, files from `e2b81b6`) as `4-4-2b.png` and `4-4-2d.png`, which are byte-identical copies. This leaves `4-4-2-1.png` and `4-4-2-2.png` as unused duplicates.
- TP53 was not re-added as a figure. It is now covered by Videos 4.3.1 and 4.3.2, so `4-2-2-4.png` appears to have been replaced on purpose. Its original caption (`5613521`, then numbered "Figure 4.4") was: *"Normal TP53 function (top): following DNA damage, kinase proteins ATM/ATR phosphorylate p53, releasing it from MDM2 suppression. Activated p53 induces p21-mediated G1-S checkpoint arrest or triggers apoptosis if damage is irreparable. Loss-of-function TP53 mutation (bottom) allows damaged cells to replicate unchecked, driving tumorigenesis. TP53 is mutated in up to 50% of all human cancers."* Source: Humanitarians AI / Medhavi Cancer Textbook.

---

## Suggested follow-up (not done; repo left unchanged)
1. Decide whether to keep the repeated figures (4.3.1, 4.3.3, and 4.2.1 vs 1.4.1) or replace them with images specific to this chapter. "What Are Tumor Suppressor Genes?" appears in four chapters.
2. Rewrite the Figure 4.4.1 caption and title so they cover all three panels (deletion, amplification, translocation).
3. Reconsider Figure 4.4.2 (MEN2A pedigree), which is low-resolution and off-topic. It may belong in Chapter 2's hereditary-cancer section.
4. Fix or remove the text at `5_…` L17 ("…is shown"), `4_…` L100 (stray breast-tumor caption) and `3_…` L49 (caption-like fragment with the direction reversed). Also fix `3_…` L47 ("The fused chromosome"), which refers to nothing before it.
5. Add in-text references to the figures, since none currently exist.
6. Housekeeping: rename the JPEG-in-`.png` files, delete or archive the 3 orphaned files, and downsize `4-1-4-1.jpg` (4266×4266, 1.6 MB).
