# Chapter 26 (Cancer Immunotherapy): Figure Inventory

- **Repo:** medhavi-cancer, branch `main` at `c88475d` (Merge PR #57)
- **Scope:** `content/docs/Chapter26/` (9 `.mdx` pages + `meta.json`)
- **Method:** text search of the `.mdx` source and `git` history. Image files were only checked for existence; none were opened or viewed.
- **Date:** 2026-12-09

## Summary

- **6 figures**, all in two pages: `2_Fundamentals_of_Cancer_Immunology.mdx` (3) and `4_CAR_T_and_Adoptive_Cell_Therapies.mdx` (3). Pages 26.1, 26.3, 26.5, 26.6, 26.7, 26.8 and 26.9 have no figures.
- All 6 image files exist under `public/images/`.
- Numbering is continuous within each section (26.2.1–26.2.3, 26.4.1–26.4.3). There are no gaps and no duplicate numbers.
- **None of the 6 figures is mentioned anywhere in the chapter text.** No "Figure", "Fig." or "see the diagram" style references exist outside the captions themselves.
- No text mentions a figure that doesn't exist.
- **No figure was lost in any merge**, including dba47eb and d69fbd8. The only two images ever removed from `Chapter26/` belonged to the old Gene Therapy chapter. That chapter moved to Chapter 27 with its images, and they are still in Chapter 27.

## Figure-by-figure inventory

### Figure 26.2.1: How Does the Immune System Interact with Cancer?
- **Image path in .mdx:** `/images/25-1.jpg`
- **File under public/:** `public/images/25-1.jpg`. **Exists** (40,075 bytes)
- **Alt text:** "How Does the Immune System Interact with Cancer?"
- **Location:** `2_Fundamentals_of_Cancer_Immunology.mdx`, lines 7–11. It sits in the page introduction, after the opening paragraph and before `## 26.2.1 The Immune System and Tumor Recognition`.
- **Full caption:** "Figure 26.2.1: How Does the Immune System Interact with Cancer?: Immune system cells can detect and attack cancer cells. But some cancer cells avoid detection or thwart an attack. Some cancer treatments can help the immune system better detect and kill cancer cells. Source: National Cancer Institute (NCI)"
- **Text references:** None.
- **Notes:** The filename keeps the old Chapter 25 numbering (`25-1`) from before the restructure. The heading has a doubled colon ("…with Cancer?:").

### Figure 26.2.2: CTLA-4 Pathway
- **Image path in .mdx:** `/images/26-2-2.png`
- **File under public/:** `public/images/26-2-2.png`. **Exists** (4,839,544 bytes, about 4.8 MB)
- **Alt text:** "CTLA-4 Immune Checkpoint Pathway"
- **Location:** `2_Fundamentals_of_Cancer_Immunology.mdx`, lines 50–53. It is under `## 26.2.2 Immune Surveillance and Escape Mechanisms` › `### The Cancer Immunoediting Concept`, at the end of **Phase 1: Elimination** and just before **Phase 2: Equilibrium**.
- **Full caption:** "Figure 26.2.2: CTLA-4 Pathway: CTLA-4 is an inhibitory receptor on T cells that competes with CD28 for binding to B7-1 and B7-2 on antigen-presenting cells (APCs). When CTLA-4 engages B7-1/B7-2, the co-stimulatory signal through CD28 is suppressed, keeping the T cell inactive and allowing tumor immune evasion. Anti-CTLA-4 antibodies block this interaction, restoring CD28-mediated co-stimulation and enabling T cell activation and tumor cell killing."
- **Text references:** None.
- **Notes:**
  - **Placement mismatch.** The surrounding text is about the immunoediting elimination and equilibrium phases. The section never discusses CTLA-4. In this page, CTLA-4 only appears again in a list at line 192. CTLA-4 is covered in detail in 26.3 Immune Checkpoint Inhibitors (14 mentions).
  - **No source/credit line.** 26.2.3 is the only other figure without one.
  - The caption is followed directly by `**Phase 2: Equilibrium**` with no blank line in between.
  - Very large file (about 4.8 MB).
  - Added in 501bf02 ("Update 2_Fundamentals_of_Cancer_Immunology.mdx", 2026-08-18).

### Figure 26.2.3: PD-1/PD-L1 Pathway
- **Image path in .mdx:** `/images/26-2-3.png`
- **File under public/:** `public/images/26-2-3.png`. **Exists** (4,958,333 bytes, about 5.0 MB)
- **Alt text:** "PD-1/PD-L1 Immune Checkpoint Pathway"
- **Location:** `2_Fundamentals_of_Cancer_Immunology.mdx`, lines 116–119. It is under `## 26.2.3 Mechanisms of Immune Escape` › `### Tumor-Intrinsic Escape Mechanisms` › **2. Immune Checkpoint Molecule Expression**, after the *Upregulation of Inhibitory Ligands* list and before *Constitutional vs. Adaptive Expression*.
- **Full caption:** "Figure 26.2.3: PD-1/PD-L1 Pathway: Immune checkpoint inhibition restores anti-tumor T cell activity by blocking the PD-L1/PD-1 signaling axis. In the absence of treatment, PD-L1 expressed on tumor cells binds PD-1 on T cells, suppressing cytotoxic activity and allowing tumor immune evasion. Anti-PD-L1 and anti-PD-1 antibodies block this interaction, releasing T cell suppression and enabling tumor cell killing via T cell receptor (TCR)-mediated recognition of tumor antigens."
- **Text references:** None. The nearby text (lines 111–112) discusses PD-L1/PD-1 but doesn't point to the figure.
- **Notes:**
  - Placement fits the surrounding text.
  - No source/credit line.
  - Very large file (about 5.0 MB).
  - Added in 501bf02.
  - Nearby mojibake on main at line 112: "IFN-Î³" should be "IFN-γ". This is fixed on the unmerged `origin/text-edits` branch (f8fbbc3).

### Figure 26.4.1: CAR T-Cell Therapy
- **Image path in .mdx:** `/images/25-3-1.jpg`
- **File under public/:** `public/images/25-3-1.jpg`. **Exists** (473,719 bytes)
- **Alt text:** "CAR T-Cell Therapy"
- **Location:** `4_CAR_T_and_Adoptive_Cell_Therapies.mdx`, lines 7–11. It is right under `## 26.4.1 Chimeric Antigen Receptor (CAR) T-cell Therapy`, before **CAR Design and Function**.
- **Full caption:** "Figure 26.4.1: CAR T-Cell Therapy: This schematic shows the steps for creating CAR T-cell therapy, a type of treatment in which a patient's T cells are changed in the laboratory so they will attack cancer cells. Source: National Cancer Institute (NCI)"
- **Text references:** None. Section `26.4.2 CAR T-cell Therapy Process` describes the same steps but doesn't cite the figure.
- **Notes:** The filename keeps the old Chapter 25 numbering (`25-3-1`).

### Figure 26.4.2: Treating Melanoma with Adoptive Cell Therapy
- **Image path in .mdx:** `/images/25-3-4-1.jpg`
- **File under public/:** `public/images/25-3-4-1.jpg`. **Exists** (139,562 bytes)
- **Alt text:** "Treating Melanoma with Adoptive Cell Therapy"
- **Location:** `4_CAR_T_and_Adoptive_Cell_Therapies.mdx`, lines 74–78. It is right under `## 26.4.4 Tumor-Infiltrating Lymphocyte (TIL) Therapy`.
- **Full caption:** "Figure 26.4.2: Treating Melanoma with Adoptive Cell Therapy: Before and after pictures of a patient with advanced melanoma who underwent treatment with tumor-infiltrating lymphocytes (adoptive cell therapy). Within two weeks of treatment, the large tumor had disappeared. Source: Steven A. Rosenberg, Mark Dudley / NIH National Cancer Institute"
- **Text references:** None.
- **Notes:**
  - The figure number (26.4.**2**) doesn't match the section it sits in (26.4.**4**). This is fine under a per-page sequential scheme but could confuse readers.
  - The claim that the tumor disappeared "within two weeks" may be worth fact-checking.

### Figure 26.4.3: Melanoma Treatment Response
- **Image path in .mdx:** `/images/25-3-4-2.jpg`
- **File under public/:** `public/images/25-3-4-2.jpg`. **Exists** (888,553 bytes)
- **Alt text:** "Melanoma". This is very generic and differs from the caption title.
- **Location:** `4_CAR_T_and_Adoptive_Cell_Therapies.mdx`, lines 93–97. It is under `## 26.4.4 Tumor-Infiltrating Lymphocyte (TIL) Therapy`, after the **Advantages** list, at the end of the page.
- **Full caption:** "Figure 26.4.3: Melanoma Treatment Response: A patient with metastatic melanoma was treated with tumor infiltrating lymphocytes transduced with the gene for tumor necrosis factor. Following treatment, a biopsy showed massive coagulative necrosis of the tumor with no viable tumor seen, demonstrating a substantial objective response. Source: NIH National Cancer Institute"
- **Text references:** None.
- **Notes:** "tumor infiltrating" isn't hyphenated here, but it is in 26.4.2.

## Flags

### Numbering gaps
None. 26.2.1 → 26.2.2 → 26.2.3 and 26.4.1 → 26.4.2 → 26.4.3. The numbers follow the page number (26.2, 26.4) plus a sequence within each page. They don't follow subsection numbers, so 26.4.2 and 26.4.3 both sit inside subsection 26.4.4.

### Duplicate figure numbers
None.

### Text references to figures that don't exist
None. The chapter text contains no figure references at all.

### Figures never referred to in the text
**All six:** 26.2.1, 26.2.2, 26.2.3, 26.4.1, 26.4.2 and 26.4.3.

### Repeated or near-duplicate captions
- **26.4.2 and 26.4.3 overlap in topic.** Both are NCI melanoma TIL-therapy treatment-response images placed in the same subsection (26.4.4). One shows before and after clinical photos; the other shows biopsy necrosis after TNF-transduced TIL. The captions say different things, but readers may see them as redundant. Consider merging them or making the difference clearer, for example in the alt text ("Melanoma" alone doesn't say what the image shows).
- **26.2.2 and 26.2.3 use parallel wording.** Both say "…allowing tumor immune evasion. Anti-… antibodies block this interaction, … enabling … tumor cell killing". They look like templated captions. The subjects differ (CTLA-4 vs PD-1/PD-L1), so they aren't duplicates.
- No two captions or image paths are identical.

### Other observations
- 26.2.2 is misplaced: a CTLA-4 figure sits in the immunoediting section.
- 26.2.2 and 26.2.3 have no source/credit lines. The other four credit NCI or NIH.
- 26.2.2 and 26.2.3 are about 5 MB PNGs each, which may slow page loads.
- Four of the six images still use old Chapter 25 filenames (`25-1.jpg`, `25-3-1.jpg`, `25-3-4-1.jpg`, `25-3-4-2.jpg`). Meanwhile, `26-2-1.jpg` and `26-3-4.jpg` are used by **Chapter 27**. This naming is confusing but not broken.
- Page 26.3 Immune Checkpoint Inhibitors has no figures, even though the checkpoint pathway figures (26.2.2 and 26.2.3) would fit there naturally.

## Merge and history check: were any figures lost?

### Figure set at each commit touching `content/docs/Chapter26/` (all branches)

| Commit | Date | Message (short) | Images in Chapter26 |
|---|---|---|---|
| f861e89 | 2025-09-09 | initialize project | none |
| 203679a | 2026-02-20 | cancer-textbook-updated | none |
| e17dc69 | 2026-03-17 | Mapping images to subsections of ch 26 | 26-2-1.jpg (Fig 26.1) |
| f4169f4 | 2026-03-17 | Mapping images to subsections of ch 26 | 26-2-1.jpg, 26-3-4.jpg (Fig 26.1, 26.2) |
| e280fe0 | 2026-06-27 | 26 audit | 26-2-1.jpg, 26-3-4.jpg |
| 47dacbd | 2026-06-29 | audit restructuring | 25-1, 25-3-1, 25-3-4-1, 25-3-4-2 (Fig 26.1–26.4) |
| 501bf02 | 2026-08-18 | Update 2_Fundamentals… | + 26-2-2.png, 26-2-3.png (6 total) |
| dd05398 | 2026-08-19 | Renumber figures… to Chapter.Section.Number | same 6, renumbered to current numbers |
| f8fbbc3 … 99605e7 | 2026-12-08 | Ch26 fact-check edits (`origin/text-edits`, not on main) | same 6 |
| main (c88475d) | — | Merge PR #57 | same 6 |

### The images that left Chapter26: 26-2-1.jpg and 26-3-4.jpg
Before the restructure, `Chapter26/` was the **Gene Therapy / Oncolytic Virotherapy** chapter. Its figures were:
- Figure 26.1, Self-Driven Probiotic-CRISPR/Cas9 Nanosystem (`26-2-1.jpg`), in `3_Gene_Editing_Technologies.mdx`
- Figure 26.2, HHV-6 Electron Micrograph (`26-3-4.jpg`), in `4_Viral_Vectors_Mechanisms_and_Safety.mdx`

In audit restructuring (47dacbd) and its merge into development (dba47eb), that chapter moved to **Chapter 27**. The old Chapter 25 (Immunotherapy) became Chapter 26. Both gene-therapy figures moved with their text and are on main now:
- `content/docs/Chapter27/3_Gene_Editing_Technologies.mdx:26`, Figure 27.3.1
- `content/docs/Chapter27/4_Viral_Vectors_Mechanisms_and_Safety.mdx:66`, Figure 27.4.2

The captions are unchanged except for the numbering. **These figures were moved, not lost.** My script flags the same removal at merges 1c470bc (PR #17), 64ae43d (PR #18) and 57e9db8 (PR #23). Each of those merges is just this restructure reaching another branch.

### Old Chapter 25 (Immunotherapy) → new Chapter 26
Before the restructure (dba47eb first parent e1b0ac5), old Chapter 25 Immunotherapy had 4 figures: 25.1 (`25-1.jpg`), 25.2 (`25-3-1.jpg`), 25.3 (`25-3-4-1.jpg`) and 25.4 (`25-3-4-2.jpg`). All 4 are in the current Chapter 26 with the same image paths. A word diff shows their captions changed only in the figure number. No immunotherapy figure was dropped. Other `25-*` images in `public/images/` (`25-3-2`, `25-3-5`, `25-4-2`, `25-4-3`, `25-7-2`, `25-10-1`) belong to the current Chapter 25 (Targeted Therapy) pages and were never in the immunotherapy chapter.

### dba47eb: Merge `origin/audit2026` into development (2026-07-03)
- **First parent** e1b0ac5 (development): Chapter26 = old gene-therapy chapter, images 26-2-1.jpg and 26-3-4.jpg.
- **Second parent** 610a83c (audit2026): Chapter26 = new immunotherapy chapter with 4 images (25-1, 25-3-1, 25-3-4-1, 25-3-4-2).
- **Merge result:** identical to the second parent for `Chapter26/` (zero diff), so all 4 figures are kept. The two gene-therapy images went to Chapter27 in the same merge (`Chapter27/3_Gene_Editing_Technologies.mdx:26`, `Chapter27/4_Viral_Vectors_Mechanisms_and_Safety.mdx:61`).
- **Verdict: no figures lost.**

### d69fbd8: Merge `development` into `visual-edits`
- **First parent** d3e03d6: 6 images, with the CAR-T figures still numbered 26.2, 26.3 and 26.4.
- **Second parent** a4f51ba: the same 6 images, numbered 26.4.1–26.4.3.
- **Merge result:** the same 6 images. The only Chapter26 change from the first parent is 3 caption lines in `4_CAR_T_and_Adoptive_Cell_Therapies.mdx`, renumbered 26.2/26.3/26.4 → 26.4.1/26.4.2/26.4.3. It is identical to the second parent.
- **Verdict: no figures lost.** This merge also fixed what would otherwise have been a duplicate "26.2" label clash with the 26.2.x figures.

### Unmerged branch
`origin/text-edits` has six Ch26 fact-check commits (f8fbbc3 through 99605e7, 2026-12-08) that are not on main. All six keep the same 6 figures. f8fbbc3 also fixes the mojibake (for example "IFN-Î³").

## Conclusion
Chapter 26 has 6 figures, all of whose images exist, with clean numbering and no duplicates. The main problems are:
1. None of the figures is cited in the text.
2. CTLA-4 Figure 26.2.2 sits in the immunoediting section, where the text doesn't discuss CTLA-4.
3. Figures 26.4.2 and 26.4.3 overlap in topic.
4. Figures 26.2.2 and 26.2.3 have no source lines.

No figures were lost in any merge.
