# Chapter 17 — Figure Inventory

**Chapter:** 17. Principles of Cancer Classification (`content/docs/Chapter17/`)
**Repo state checked:** `main` @ `c88475d` (working tree clean)
**Date:** 2026-12-16
**Method:** Read all five `.mdx` pages and `meta.json`. Checked image files with `stat`/`file`/`shasum` only; no images were opened or viewed. Searched all branches' git history, including both sides of every merge.

Page order (from `meta.json`): `1_Introduction` → `2_Histopathological_Classification` → `3_Anatomical_Classification` → `4_Molecular_and_Genomic_Classification` → `5_Summary`.

---

## 1. Figures currently in the chapter (in order)

The chapter has **2 figures**. `1_Introduction`, `4_Molecular_and_Genomic_Classification` and `5_Summary` have none.

### Figure 17.2.1 — Prostate Cancer Gleason Histology
| Field | Value |
|---|---|
| Figure number as written | `Figure 17.2.1` |
| Image path in .mdx | `/images/30-1-3-1.jpg` (alt: "Prostate Cancer Gleason Histology") |
| File under public/ | `public/images/30-1-3-1.jpg`: **exists**, 777,351 bytes, real JPEG (1350×900, JFIF/Exif), not a stub |
| File / section | `2_Histopathological_Classification.mdx`, line 33–37, in **17.2.3 Tissue-Specific Classification Systems** (after "Prostate Cancer Grading") |
| Text references to "Figure 17.2.1" | **None** (only the caption itself) |

**Full caption:**
> **Figure 17.2.1: Prostate Cancer Gleason Histology:** Histological slide (H&E stain at x300) showing prostate cancer. On the right is a somewhat normal Gleason Value of 3 (out of 5) with moderately differentiated cancer. On the left is less normal tissue with a Gleason Value of 4 (out of 5) that is highly undifferentiated. The Gleason score is the sum of the two worst areas of the histological slide.
> *Source: Otis Brawley / NIH National Cancer Institute*

### Figure 17.3.1 — VHL Renal Tumors, Bilateral
| Field | Value |
|---|---|
| Figure number as written | `Figure 17.3.1` |
| Image path in .mdx | `/images/30-2-4-1.jpg` (alt: "VHL Renal Tumors, Bilateral") |
| File under public/ | `public/images/30-2-4-1.jpg`: **exists**, 126,642 bytes, real JPEG (1536×982), not a stub |
| File / section | `3_Anatomical_Classification.mdx`, line 50–54, in **17.3.4 Site-Specific Modifications** (after the "Wilms Tumor Staging" list) |
| Text references to "Figure 17.3.1" | **None** (only the caption itself) |

**Full caption:**
> **Figure 17.3.1: VHL Renal Tumors, Bilateral:** Axial view of an individual's midsection showing tumors in both kidneys. The left kidney has a tumor with a dark cystic component and the right kidney has a predominantly solid tumor. VHL-associated renal cell carcinomas are characteristically multifocal and bilateral, presenting as a combined cystic and solid mass.
> *Source: Brian Shuch, MD, Yale University School of Medicine / NIH National Cancer Institute*

---

## 2. Consistency flags

| Check | Result |
|---|---|
| Numbering gaps | **None** under the section-based scheme (`17.<section>.<n>`): 17.2.1 and 17.3.1 are each the first figure in their section. Sections 17.1, 17.4 and 17.5 have no figures. |
| Duplicate figure numbers | **None** |
| Text references to figures that don't exist | **None.** The body text never cites any figure number ("Figure", "Fig." appear only in the two captions). |
| Figures never referred to in the text | **Both** (17.2.1 and 17.3.1). Neither is cited in the text. |
| Repeated / near-duplicate captions | **None** within the chapter. |
| Missing or stub image files | **None.** Both files exist and are real JPEGs. |

**Placement note (not a numbering issue):** Figure 17.3.1 shows VHL-associated bilateral **renal cell carcinoma**, but it sits directly under the **Wilms tumor** staging list. The likely link is bilateral disease (Wilms Stage V), but the caption never mentions Wilms tumor, so a reader may assume the image shows one.

---

## 3. Figures lost in history

### 3.1 Claim about merge `dba47eb`: **CONFIRMED**

Merge `dba47eb` (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development"; parents `e1b0ac5` = development, `610a83c` = audit2026) dropped two figures from the classification pages that are now Chapter 17:

| Lost figure | Image | Was in (development parent `e1b0ac5`) | Number then |
|---|---|---|---|
| Tumor Grading System | `/images/30-1-2.png` | `Chapter30/2_Histopathological_Classification.mdx`, after the WHO Grade I–IV list (now **17.2.2 WHO Classification System**) | `Figure 30.1` |
| TNM Staging System | `/images/30-2-1.png` | `Chapter30/3_Anatomical_Classification.mdx`, after the T/N/M components list (now **17.3.1 TNM Classification System**) | `Figure 30.2` |

**How it happened:**
- The figures were added on the main line in `0ab63c8` and `a56a887` ("Mapping images to chapter 30 subsection", 2026-05-18). They reached `development` through merge `8bc336b` (2026-07-02, "Merge branch 'main' into development").
- The `audit2026` branch had split from development earlier, at merge base `29776bc` (2026-06-22). The base did **not** have these two figures, so the audit branch never had them. On that branch the pages were rewritten and renamed from `Chapter30/` to `Chapter17/` (`94693de`, `d8f2fab`, `4a78fae`, `47dacbd`).
- I re-ran the merge in memory with `git merge-tree` (no files changed). Both `Chapter17/2_Histopathological_Classification.mdx` and `Chapter17/3_Anatomical_Classification.mdx` produce **content conflicts**.
- In the committed result, both files are **byte-identical to the audit2026 side** (`git diff 610a83c dba47eb` is empty for both). The conflicts were resolved by taking the audit version whole, which dropped development's two figure additions. This was a conflict-resolution loss, not a deliberate edit on either branch.

The loss then reached `main` through the merges `64ae43d` (2026-07-09, PR #18) and `57e9db8` (2026-07-15, PR #23). These are the same loss passing through. Neither is a separate deletion. Both show as "lost" only when compared with the old main parent `92bcf15`.

**Where those figures are now:**
- The same captions now appear in **Chapter 2**, `content/docs/Chapter2/4_Terminology_in_Oncology.mdx`, as **Figure 2.4.1: Tumor Grading System** (`/images/2-4-2.png`, line 137–139) and **Figure 2.4.2: TNM Staging System** (`/images/2-4-3.png`, line 149–151). The caption text after the title is identical to the dropped Chapter 30 versions.
- The image files are byte-identical copies (SHA-1): `30-1-2.png` = `2-4-2.png` (`41923449…`), and `30-2-1.png` = `2-4-3.png` (`ebc9c870…`).
- `public/images/30-1-2.png` (1,843,449 bytes) and `public/images/30-2-1.png` (1,895,660 bytes) still exist but are **referenced nowhere** in the current content (orphaned).
- Both have a `.png` extension but contain **JPEG data** (2048×2048). This is a file-type mismatch, not a stub. The Chapter 2 copies are the same bytes, so they have the same mismatch.

So the content was not lost from the book entirely. Chapter 17 lost its own copy, and the figures now exist only in Chapter 2. Whether Chapter 17 should get them back (as duplicates of Chapter 2's) is an editorial decision.

### 3.2 Merge `d69fbd8`: **no loss**
`d69fbd8` (2026-09-17, "Merge branch 'development' into visual-edits") does not touch `content/docs/Chapter17/` at all. Its changes under `Chapter30/` are in the current Chapter 30, which has different content. Before and after the merge, each Chapter 17 page has the same image count (0/1/1/0/0), the same as HEAD.

### 3.3 Full-history sweep (all commits, all branches, every merge parent)
For every commit in `git rev-list --all`, I collected the image `src` values in the five classification pages under either path (`Chapter17/` or the former `Chapter30/`). I compared each commit against **each** of its parents. Only three commits ever dropped an image reference:

| Commit | Date | Lost vs parent | Images |
|---|---|---|---|
| `dba47eb` | 2026-07-03 | `e1b0ac5` | `30-1-2.png`, `30-2-1.png` **(the original loss)** |
| `64ae43d` | 2026-07-09 | `92bcf15` | same two (the dba47eb loss passing through) |
| `57e9db8` | 2026-07-15 | `92bcf15` | same two (the dba47eb loss passing through) |

**No ordinary (non-merge) commit** ever removed an image reference from these pages. The audit commits and the renumbering commit `dd05398` ("Renumber figures, videos and tables to Chapter.Section.Number format") only changed the figure labels: `Figure 17.1` → `17.2.1` and `Figure 17.2` → `17.3.1`.

### 3.4 Figure history for the two surviving figures
- `30-1-3-1.jpg` was added in `462b66c` (2026-03-17). Its number went from `Figure 30.1` to `Figure 17.1` (audit) to `Figure 17.2.1` (`dd05398`).
- `30-2-4-1.jpg` was added in `ddd3c8b` (2026-03-17). Its number went from `Figure 30.2` to `Figure 17.2` (audit) to `Figure 17.3.1` (`dd05398`).

(Side note: before the audit, the development version had duplicate numbers. Two figures were labelled `Figure 30.1` and two `Figure 30.2`. That no longer matters, but it shows the dropped figures were never given distinct numbers.)

---

## 4. Incidental observations (not figure-structure issues)
- **Figure 17.2.1 caption accuracy:** "The Gleason score is the sum of the two worst areas" is imprecise. The score is usually the sum of the most common (primary) and second most common or highest-grade (secondary) patterns. Describing Gleason 4 as "highly undifferentiated" also overstates it. Worth a fact-check.
- **Mojibake** in `4_Molecular_and_Genomic_Classification.mdx` (no figures): `53â€“gene` and `(TMB)â€”a`. These should be an en dash and an em dash.
