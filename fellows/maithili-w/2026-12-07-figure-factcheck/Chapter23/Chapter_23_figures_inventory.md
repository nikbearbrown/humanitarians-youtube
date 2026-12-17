# Chapter 23 (Chemotherapy): Figure Inventory

- **Repo:** medhavi-cancer, branch `main` at `c88475d` (Chapter 23 is identical on `development` / `origin/development`)
- **Scope:** `content/docs/Chapter23/*.mdx`, in `meta.json` page order
- **Date of check:** 2026-12-09
- **Method:** text search of the .mdx sources plus git history. Image files were checked for existence only and were not opened or viewed.

## Summary

- **The chapter has 7 figures.** All 7 image files exist under `public/images/`.
- **No figure is referred to anywhere in the chapter text.** No body text says "Figure 23.x", "Fig.", "see figure" or anything like it. Each figure appears only in its own caption.
- **Numbering:** no duplicate figure numbers. There are gaps by section: §23.4 and §23.7 have no figures. Within each section the numbering runs on with no gaps.
- **Figures lost from this chapter in git history: 3.**
  - Two hormone-therapy figures (`23-1-1.jpg`, `23-1-2.jpg`) were dropped in merge **dba47eb**.
  - One chemotherapy figure (`22-6-2.jpg`, Radiopharmaceuticals) was deleted in the audit commit **859afbd**. That was an ordinary commit, not a merge. The audit log says the figure was left in place for author review, but it was actually deleted.
  - Merge **d69fbd8** lost nothing.
- **The image files for all 3 lost figures are still in `public/images/`.** No page in `content/` uses any of them.

---

## 1. Figure-by-figure inventory

### Figure 23.1.1: Intravenous (IV) Chemotherapy
| Field | Value |
|---|---|
| Figure number as written | `Figure 23.1.1` |
| Image path in .mdx | `/images/23-1.png` (alt: "Intravenous (IV) Chemotherapy") |
| File under public/ | `public/images/23-1.png`: **exists** |
| Location | `1_Introduction.mdx`, lines 20–23; section "Introduction" (23.1 Introduction to Chemotherapy), after the paragraph on combination chemotherapy curing childhood leukemia and Hodgkin lymphoma |
| Text references | **None** |

**Full caption:**
> Figure 23.1.1: Intravenous (IV) Chemotherapy: Intravenous (IV) chemotherapy delivers anti-cancer drugs directly into the bloodstream through a vein, typically in the arm. The drug circulates systemically throughout the body via the blood, enabling it to reach and kill cancer cells at both the primary tumor site and distant locations. This systemic distribution makes IV chemotherapy effective against cancers that have spread beyond the original tumor site.
> Source: National Cancer Institute (NCI)

### Figure 23.2.1: Treating Triple-Negative Breast Cancer
| Field | Value |
|---|---|
| Figure number as written | `Figure 23.2.1` |
| Image path in .mdx | `/images/22-1-4.jpg` (alt: "Treating Triple-Negative Breast Cancer") |
| File under public/ | `public/images/22-1-4.jpg`: **exists** |
| Location | `2_Principles_of_Chemotherapy_Mechanism_of_Action.mdx`, lines 172–175; §23.2.3 Apoptosis Pathways in Chemotherapy-Induced Cell Death, sub-heading **p53-Independent Cell Death**, directly after the p53-independent pathways table |
| Text references | **None** |

**Full caption:**
> Figure 23.2.1: Treating Triple-Negative Breast Cancer: This image shows a triple-negative breast cancer cell undergoing retraction and apoptosis after treatment with a combination of the chemotherapy drug cisplatin and a mitochondrial division inhibitor. Actin in red; mitochondria in green; nuclei in blue. Understanding how drugs work at the molecular level contributes to better cancer treatments.
> Source: Wei Qian / NIH National Cancer Institute

### Figure 23.3.1: 5-Fluorouracil (5-FU) Mechanism — Thymineless Death
| Field | Value |
|---|---|
| Figure number as written | `Figure 23.3.1` |
| Image path in .mdx | `/images/23-3-2.png` (alt: "5-Fluorouracil (5-FU) Mechanism: Thymineless Death") |
| File under public/ | `public/images/23-3-2.png`: **exists** |
| Location | `3_Classes_of_Chemotherapeutic_Agents.mdx`, lines 174–176; §23.3.2 Antimetabolites, sub-heading **Pyrimidine Analogs: 5-FU, Capecitabine, Gemcitabine, Cytarabine**, after the 5-FU mechanism paragraphs |
| Text references | **None** |

**Full caption:**
> Figure 23.3.1: 5-Fluorouracil (5-FU) Mechanism — Thymineless Death: 5-Fluorouracil (5-FU) mechanism: thymineless death. 5-FU's active metabolite, fluorodeoxyuridine monophosphate (FdUMP), forms a stable covalent ternary complex with thymidylate synthase (TS) and its cofactor 5,10-methylenetetrahydrofolate (5,10-MTHF). This complex inhibits TS, depleting deoxythymidine monophosphate (dTMP) — the immediate precursor of DNA building block dTTP — causing "thymineless death." Leucovorin (folinic acid), co-administered clinically, expands the intracellular 5,10-MTHF pool, stabilizing the FdUMP-TS complex and enhancing TS inhibition — the pharmacological basis of FOLFOX and FOLFIRI regimens. A secondary mechanism, more relevant with bolus dosing, involves incorporation of fluorouridine triphosphate (FUTP) into RNA, disrupting rRNA processing and mRNA translation.

*(This is the only figure with no `<small>Source: …</small>` line.)*

### Figure 23.3.2: ATR-Induced Damage
| Field | Value |
|---|---|
| Figure number as written | `Figure 23.3.2` |
| Image path in .mdx | `/images/22-2-3.jpg` (alt: "ATR-Induced Damage") |
| File under public/ | `public/images/22-2-3.jpg`: **exists** |
| Location | `3_Classes_of_Chemotherapeutic_Agents.mdx`, lines 218–221; §23.3.3 Topoisomerase Inhibitors, at the end, under sub-heading **Anthracycline Cardiotoxicity** |
| Text references | **None** |

**Full caption:**
> Figure 23.3.2: ATR-Induced Damage: Human colorectal cancer cells treated with a topoisomerase inhibitor and an inhibitor of the protein kinase ATR, a drug combination under study as a cancer therapy. Cell nuclei are stained blue; the chromosomal protein histone gamma-H2AX marks DNA damage in red and foci of DNA replication in green.
> Source: Yves Pommier, Rozenn Josse / NIH National Cancer Institute

### Figure 23.3.3: Taxol Molecule
| Field | Value |
|---|---|
| Figure number as written | `Figure 23.3.3` |
| Image path in .mdx | `/images/22-2-4.jpg` (alt: "Taxol Molecule") |
| File under public/ | `public/images/22-2-4.jpg`: **exists** |
| Location | `3_Classes_of_Chemotherapeutic_Agents.mdx`, lines 318–321; §23.3.4 Antimicrotubule Agents, at the end, under sub-heading **Vinca Alkaloids: Vincristine, Vinblastine, Vinorelbine**, after the antimicrotubule table |
| Text references | **None** |

**Full caption:**
> Figure 23.3.3: Taxol Molecule: A space-filling model of a taxol molecule, computer generated. Taxol, the brand name of paclitaxel, was originally extracted from the Pacific yew tree and is used as chemotherapy for a variety of cancers.
> Source: George McGregor / NIH National Cancer Institute

### Figure 23.5.1: How Adaptive Cancer Therapy Works
| Field | Value |
|---|---|
| Figure number as written | `Figure 23.5.1` |
| Image path in .mdx | `/images/22-4-4.jpg` (alt: "How Adaptive Cancer Therapy Works") |
| File under public/ | `public/images/22-4-4.jpg`: **exists** |
| Location | `5_Drug_Resistance.mdx`, lines 314–317; §23.5.6 Multidrug Resistance and the Tumor Microenvironment, at the end, under sub-heading **Cancer Stem Cells and Therapy Resistance**, after the table; immediately before §23.5.7 Clinical Strategies to Overcome Drug Resistance |
| Text references | **None** |

**Full caption:**
> Figure 23.5.1: How Adaptive Cancer Therapy Works: NCI-funded studies are testing whether different drug doses and schedules might decrease the likelihood that drug resistance will develop. In adaptive therapy, drugs are given in a way that allows drug-sensitive cells to compete with and block the growth of drug-resistant cells, potentially stabilizing the tumor while limiting the development of uncontrollable drug resistance.
> Source: National Cancer Institute (NCI)

### Figure 23.6.1: Testing for Cardiotoxicity
| Field | Value |
|---|---|
| Figure number as written | `Figure 23.6.1` |
| Image path in .mdx | `/images/22-5-4.jpg` (alt: "Testing for Cardiotoxicity") |
| File under public/ | `public/images/22-5-4.jpg`: **exists** |
| Location | `6_Side_Effects_and_Supportive_Care.mdx`, lines 141–144; §23.6.4 Organ-Specific Toxicities, sub-heading **Cardiotoxicity Monitoring and Management** |
| Text references | **None** |

**Full caption:**
> Figure 23.6.1: Testing for Cardiotoxicity: Researchers have created heart muscle cells called cardiomyocytes from induced pluripotent stem cells. These lab-made cardiomyocytes can be used to test chemotherapy drugs for potentially heart-harming side effects. This image shows an iPSC-derived cardiomyocyte with proteins important for muscle cell contraction highlighted in red and green, and cell nuclei in blue.
> Source: Joseph C. Wu / NIH National Cancer Institute

### Quick-reference table

| # | Figure | Image path | public/ file | File | Section | Text refs |
|---|---|---|---|---|---|---|
| 1 | 23.1.1 | /images/23-1.png | exists | 1_Introduction.mdx | Introduction | none |
| 2 | 23.2.1 | /images/22-1-4.jpg | exists | 2_Principles_of_Chemotherapy_Mechanism_of_Action.mdx | 23.2.3 | none |
| 3 | 23.3.1 | /images/23-3-2.png | exists | 3_Classes_of_Chemotherapeutic_Agents.mdx | 23.3.2 | none |
| 4 | 23.3.2 | /images/22-2-3.jpg | exists | 3_Classes_of_Chemotherapeutic_Agents.mdx | 23.3.3 | none |
| 5 | 23.3.3 | /images/22-2-4.jpg | exists | 3_Classes_of_Chemotherapeutic_Agents.mdx | 23.3.4 | none |
| 6 | 23.5.1 | /images/22-4-4.jpg | exists | 5_Drug_Resistance.mdx | 23.5.6 | none |
| 7 | 23.6.1 | /images/22-5-4.jpg | exists | 6_Side_Effects_and_Supportive_Care.mdx | 23.6.4 | none |

---

## 2. Flags

### 2a. Numbering gaps
- Figures are numbered Chapter.Section.Number. Within each section the numbers run on with no gaps or skips.
- Sections with no figure:
  - **§23.4** Pharmacology and Pharmacokinetics
  - **§23.7** Summary

  This is a gap only if every section is expected to have a figure.
- The **image filenames** do not follow the figure numbers. Most are left over from when this chapter was Chapter 22.

  | Figure | Image file |
  |---|---|
  | 23.2.1 | `22-1-4.jpg` |
  | 23.3.1 | `23-3-2.png` |
  | 23.3.2 | `22-2-3.jpg` |
  | 23.3.3 | `22-2-4.jpg` |
  | 23.5.1 | `22-4-4.jpg` |
  | 23.6.1 | `22-5-4.jpg` |

  This doesn't affect how the pages render, but it's easy to mix up. Figure 23.3.1 is the most confusing case, because its file is named `23-3-2`.

### 2b. Duplicate figure numbers
- **None** in the chapter as it is now.
- They did exist in the past. For example, `6be2fc5` (Aug 2026) had two figures both labelled "Figure 23.1". Renumbering commit `dd05398` fixed this.

### 2c. Text references to figures that don't exist
- **None.** The chapter text never refers to any figure.

### 2d. Figures never referred to in the text
- **All 7 figures** (23.1.1, 23.2.1, 23.3.1, 23.3.2, 23.3.3, 23.5.1, 23.6.1). None of them is mentioned anywhere in the body text.

### 2e. Repeated or near-duplicate captions
- **No two figures share a caption.**
- **Figure 23.3.1 repeats itself and the body text:**
  - **Within the caption:** the bold title "5-Fluorouracil (5-FU) Mechanism — Thymineless Death:" is followed at once by "5-Fluorouracil (5-FU) mechanism: thymineless death."
  - **Against the body text:** the rest of the caption is a close paraphrase of the two paragraphs just above it (`3_Classes_of_Chemotherapeutic_Agents.mdx` lines ~170–172). Both cover FdUMP forming the ternary complex with TS and 5,10-MTHF, dTMP depletion and "thymineless death", leucovorin stabilizing the complex as the basis of FOLFOX/FOLFIRI, and FUTP getting into RNA with bolus dosing.
- **Other observations** (not part of the requested checks):
  - **Missing source line:** Figure 23.3.1 is the only figure without a `Source:` line.
  - **Figure 23.3.2 (ATR/topoisomerase inhibitor):** it sits under the sub-heading "Anthracycline Cardiotoxicity". It is still inside §23.3.3 Topoisomerase Inhibitors.
  - **Figure 23.3.3 (Taxol/paclitaxel):** it sits under "Vinca Alkaloids", not under "Taxanes".
  - **Figure 23.5.1 (adaptive therapy):** it sits under "Cancer Stem Cells and Therapy Resistance". It might fit better in §23.5.7 Clinical Strategies, which starts right after it.

---

## 3. Merge and history check: lost figures

**How I checked:**
- For every one of the 65 merge commits in the repo (all branches), I compared the Chapter 23 image `src`s in the merge result with the images in its parents combined.
- I also traced every commit that touched `content/docs/Chapter23` or the earlier chemotherapy chapter.

**Context:** before the 2026 audit, Chapter 23 was **Hormonal Therapies** and chemotherapy was **Chapter 22**. The audit restructuring (`47dacbd`, 2026-06-29, Evin Gultepe) moved chemotherapy to Chapter 23 and hormonal therapies to Chapter 24.

### dba47eb: **LOST 2 figures**
`dba47eb` · 2026-07-03 · dhruv0206 · "Merge remote-tracking branch 'origin/audit2026' into development"
- **Parents:**
  - `e1b0ac5` (development). Its Chapter 23 was still Hormonal Therapies, with 2 figures.
  - `610a83c` (audit2026). Its Chapter 23 was the new Chemotherapy chapter, with 5 figures.
- **What happened:**
  - Commit `ef3c7fc` (2026-04-20, risa-samanta, "Mapping images to chapter 23 subsection") added two figures on `development`.
  - `ef3c7fc` is **not** an ancestor of `audit2026`.
  - The merge kept audit2026's version of the chapter folders. That dropped development's `Chapter23/2_Hormone_Sensitive_Cancers.mdx` together with both figures.
  - They were not carried over into the new hormone chapter. Chapter 24 had no images at `dba47eb` and still has none at HEAD.
- **Lost figures:**

  **(i) Figure 23.1: Breast Cancer Biomarkers**
  - **Image:** `/images/23-1-1.jpg`. File still exists in `public/images/` (uploaded in `567ff6d`) but is not used anywhere in `content/`.
  - **Was in:** `Chapter23/2_Hormone_Sensitive_Cancers.mdx`, §23.1.1 Breast Cancer
  - **Caption:**
    > Figure 23.1: Breast Cancer Biomarkers: Drawing showing a breast cancer cell with estrogen receptor, progesterone receptor, and Ki-67 proteins inside the nucleus, and a HER2 protein on the surface. Breast cancer cells are tested for these biomarkers to help determine the stage of cancer and plan treatment. Approximately 70% of breast cancers express estrogen and/or progesterone receptors, making them candidates for hormone-targeted therapies.
    > Source: Illustration by Terese Winslow, National Cancer Institute. U.S. Government has reuse rights.

  **(ii) Figure 23.2: Prostate Hormone Loop**
  - **Image:** `/images/23-1-2.jpg`. File still exists in `public/images/` but is not used anywhere in `content/`.
  - **Was in:** `Chapter23/2_Hormone_Sensitive_Cancers.mdx`, §23.1.2 Prostate Cancer
  - **Caption:**
    > Figure 23.2: Prostate Hormone Loop: Drawing showing how androgens (male sex hormones) are made in the body. The hypothalamus releases luteinizing hormone-releasing hormone (LHRH), which causes the pituitary to make luteinizing hormone (LH). LH acts on cells in the testicles to make testosterone. Androgens are also made by the adrenal glands. Androgens cause prostate cells to grow and may also cause prostate cancer cells to grow.
    > Source: Illustration by Terese Winslow, National Cancer Institute. U.S. Government has reuse rights.

- **Note:** these are hormone-therapy figures. Their natural home now is **Chapter 24 (Hormonal Therapies)**, not the current chemotherapy Chapter 23.
- **Later merges carried the same loss forward:** `64ae43d` (PR #18, 2026-07-09) and `57e9db8` (PR #23, 2026-07-15). Neither merge lost anything new.

### d69fbd8: **no loss**
`d69fbd8` · 2026-09-17 · risa-samanta · "Merge branch 'development' into visual-edits"
- **Parents:**
  - `d3e03d6` (visual-edits). It had all 6 images then present, with the old numbering 23.1.1, 23.1–23.5.
  - `a4f51ba` (development). It had the same 6 images, renumbered 23.1.1, 23.2.1, 23.3.1, 23.3.2, 23.5.1, 23.6.1.
- **Result:** all 6 images kept, with the new numbering. Nothing dropped.

### Other merges touching Chapter 23
- **`209822b`** (2026-11-10, risa-samanta, development → visual-edits): no loss.
- **`09bcf0d`** (2026-11-18, risa-samanta, development → visual-edits): no loss.
  - Its development parent came through the mojibake fix (`eba6597`, Obidele Kehinde). That branch never had the 5-FU figure; its base predates `75704c2`.
  - The merge correctly kept the 5-FU figure (`23-3-2.png`), added in `75704c2` (2026-11-18).
- **The other 59 merges** dropped no Chapter 23 images.

### Non-merge loss: 859afbd (Figure 22.6, Radiopharmaceuticals)
`859afbd` · 2026-06-26 · Evin Gultepe · "chapter 22 audit" (an ordinary commit, not a merge)
- **What happened:**
  - Before the renumbering, the chemotherapy chapter (then Chapter 22) had **6** figures.
  - The audit deleted `Chapter22/6_Conclusion_and_Clinical_Significance.mdx` and replaced it with `7_Summary.mdx`. The 6th figure went with the deleted file and never reached the chemotherapy Chapter 23.
- **Lost figure: Figure 22.6: Radiopharmaceuticals**
  - **Image:** `/images/22-6-2.jpg`. File still exists in `public/images/` but is not used anywhere in `content/`.
  - **Was in:** `Chapter22/6_Conclusion_and_Clinical_Significance.mdx`, §22.6.2, under "Combined Modality Therapy"
  - **Caption:**
    > Figure 22.6: Radiopharmaceuticals: NCI-supported cancer researchers are developing a new class of drugs called radiopharmaceuticals, which deliver radiation therapy directly and specifically to cancer cells. Radiopharmaceuticals consist of a radioactive molecule, a targeting molecule, and a linker that joins the two.
    > Source: National Cancer Institute (NCI)
- **Discrepancy:** the audit log added in the same commit (`content/docs/_audit/chapter-22-audit-log.md`) says:

  > Fig 22.6 (Radiopharmaceuticals) in §22.6.2 topically belongs to Ch21 (Radiation Oncology) per book-reference — not moved unilaterally; flagged for author review

  In fact the figure was deleted. It was not left in place, and it is not in the Radiation Oncology chapter (now Chapter 22) either.

### History summary

| Lost figure | Image (file still in public/) | Lost in | Kind | Where it belongs now |
|---|---|---|---|---|
| Fig 23.1 Breast Cancer Biomarkers | 23-1-1.jpg | dba47eb | merge | Ch 24 Hormonal Therapies |
| Fig 23.2 Prostate Hormone Loop | 23-1-2.jpg | dba47eb | merge | Ch 24 Hormonal Therapies |
| Fig 22.6 Radiopharmaceuticals | 22-6-2.jpg | 859afbd | audit commit | Ch 23 (as before) or Radiation Oncology (Ch 22), as the audit note suggested; author's call |

**Of the 7 figures in today's Chapter 23:**
- **5 were carried over** from the old Chapter 22: 22-1-4, 22-2-3, 22-2-4, 22-4-4, 22-5-4.
- **2 were added later:**
  - `23-1.png`, added in `f2c3884` (2026-08-18)
  - `23-3-2.png`, added in `75704c2` (2026-11-18)
- **None of these 7 has been lost since.**
