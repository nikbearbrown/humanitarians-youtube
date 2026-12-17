# Chapter 18 — Figures Inventory

**Chapter:** 18. Cancer Prevention and Screening (`content/docs/Chapter18/`)
**Checked against:** `main` @ `c88475d` (working tree clean). The figure markup is identical on `origin/development`. That branch's only extra Chapter 18 commit is `ecc0204`, a mojibake/BOM repair that doesn't touch any figure lines.
**Method:** I read the `.mdx` source and git history only. I did **not** open or view any image file. "Real image" was checked with `file` (magic bytes), the file size and the pixel dimensions from the header.
**Date:** 2026-12-16

Page order (from `meta.json`): 1_Introduction → 2_Primary_Prevention_Lifestyle_Modifications_Vaccinations → 3_Secondary_Prevention_Early_Detection_and_Screening_Programs → 4_Chemoprevention → 5_Integration_of_Prevention_Strategies → 6_Summary.

Pages 1, 4, 5 and 6 contain **no figures**.

---

## Figures in order

### 1. Figure 18.2.1: Cancers Associated with Drinking Alcohol
- **File / location:** `2_Primary_Prevention_Lifestyle_Modifications_Vaccinations.mdx`, lines 11–15. Section **18.2.1 Modifiable Risk Factors and Lifestyle Interventions**, just before "Tobacco Control: The Single Most Important Prevention Strategy".
- **Image path in .mdx:** `/images/17-1-1.jpg` (alt: "Cancers Associated with Drinking Alcohol")
- **File under public/:** `public/images/17-1-1.jpg`. **Exists.** Real image: JPEG, 907×1490, 76,065 bytes. Added in `16f8a96` "Uploading images for Chapter 17".
- **Full caption:**
  > **Figure 18.2.1: Cancers Associated with Drinking Alcohol:** There is a strong scientific consensus that alcohol drinking can cause several types of cancer. The evidence indicates that the more alcohol a person drinks regularly over time, the higher the risk of developing an alcohol-associated cancer.
  > *Source: National Cancer Institute (NCI). Public domain.*
- **Text references to "Figure 18.2.1":** None.
- **Notes:** The file name still uses the old Chapter 17 numbering (`17-1-1`). This content was moved from Ch17 to Ch18 during the audit restructuring. The caption read "Figure 17.1" until `dd05398` renumbered it.

### 2. Figure 18.3.1: Breast Imaging Technology - Mammography vs. MRI
- **File / location:** `3_Secondary_Prevention_Early_Detection_and_Screening_Programs.mdx`, lines 36–40. Section **18.3.2 Evidence-Based Screening Programs → Breast Cancer Screening**, after the "Impact" list and before "Technical Advances".
- **Image path in .mdx:** `/images/18-1-2.jpg` (alt: "Mammogram vs. MRI")
- **File under public/:** `public/images/18-1-2.jpg`. **Exists.** Real image: JPEG with EXIF, 1350×900, 398,024 bytes. Added in `4568865` "Add files via upload".
- **Full caption:**
  > **Figure 18.3.1: Breast Imaging Technology - Mammography vs. MRI:** A side-by-side comparison of mammography (left) and magnetic resonance imaging (MRI) (right). Breast imaging technology has changed over the years. Note MRI's enhancement ability to confirm diagnosis. The white dot on the mammogram indicates a palpable abnormality.
  > *Source: Mitchell D. Schnall, MD, PhD, University of Pennsylvania / NIH National Cancer Institute*
- **Text references to "Figure 18.3.1":** None.
- **Notes:** This file has the same base name as the next figure's file (`18-1-2.jpg` vs `18-1-2.png`). They are different images, so the names are easy to mix up.

### 3. Figure 18.3.2: Cervical Cancer Screening (Pap Test)
- **File / location:** `3_Secondary_Prevention_Early_Detection_and_Screening_Programs.mdx`, lines 62–66. Section **18.3.2 → Cervical Cancer Screening**, after the "Screening Methods" list and before "Colorectal Cancer Screening".
- **Image path in .mdx:** `/images/18-1-2.png` (alt: "Cervical Cancer Screening (Pap Test)")
- **File under public/:** `public/images/18-1-2.png`. **Exists.** Real image: PNG, 1024×1024, 1,365,963 bytes. Added in `fedc135` "Uploading redrawn images for Chapter 18".
- **Full caption:**
  > **Figure 18.3.2: Cervical Cancer Screening (Pap Test):** The Pap test screens for cervical cancer by collecting cells from the cervix — particularly the transformation zone, the most common site of malignant change — using a cervical brush inserted through a speculum. The collected sample is prepared on a slide or in liquid medium and examined microscopically for abnormal cells indicating dysplasia or early malignancy. Regular Pap testing enables detection of precancerous changes before symptoms develop and has substantially reduced cervical cancer mortality since its widespread adoption.
  > *Source: Humanitarians AI / Medhavi Cancer Textbook*
- **Text references to "Figure 18.3.2":** None.

### 4. Figure 18.3.3: Low-Dose CT Lung Cancer Screening
- **File / location:** `3_Secondary_Prevention_Early_Detection_and_Screening_Programs.mdx`, lines 96–99. Section **18.3.2 → Lung Cancer Screening**, at the end of the section and just before "18.3.3 Emerging Technologies in Cancer Screening".
- **Image path in .mdx:** `/images/18-3-2.png` (alt: "Low-Dose CT Lung Cancer Screening")
- **File under public/:** `public/images/18-3-2.png`. **Exists.** Real image: PNG, 2048×2048, 2,782,146 bytes. Added in `135f745` "Uploading Chapter 18-3".
- **Full caption:**
  > **Figure 18.3.3: Low-Dose CT Lung Cancer Screening:** Low-dose CT (LDCT) screening detects lung cancer in high-risk individuals by generating detailed cross-sectional images of the lungs at reduced radiation exposure compared to standard CT. Screening is recommended for adults aged 50–80 with a significant smoking history — either current smokers or those who quit within the past 15 years — who are asymptomatic. LDCT can identify small pulmonary nodules before clinical symptoms develop, enabling earlier intervention and improving survival outcomes in this high-risk population.
- **Text references to "Figure 18.3.3":** None.
- **Notes:** This is the **only figure with no `<small>Source: …</small>` line.** The caption repeats eligibility criteria already listed in the prose just above it ("Current smokers or those who quit within the past 15 years").

---

## Summary table

| # | Figure | .mdx file : lines | Section | Image path | public/ file | Real image? | Text refs |
|---|--------|-------------------|---------|------------|--------------|-------------|-----------|
| 1 | 18.2.1 | 2_Primary_Prevention… : 11–15 | 18.2.1 Modifiable Risk Factors | /images/17-1-1.jpg | exists | JPEG 907×1490, 76 KB | none |
| 2 | 18.3.1 | 3_Secondary_Prevention… : 36–40 | 18.3.2 › Breast Cancer Screening | /images/18-1-2.jpg | exists | JPEG 1350×900, 398 KB | none |
| 3 | 18.3.2 | 3_Secondary_Prevention… : 62–66 | 18.3.2 › Cervical Cancer Screening | /images/18-1-2.png | exists | PNG 1024², 1.37 MB | none |
| 4 | 18.3.3 | 3_Secondary_Prevention… : 96–99 | 18.3.2 › Lung Cancer Screening | /images/18-3-2.png | exists | PNG 2048², 2.78 MB | none |

---

## Flags

### Numbering gaps
- **None within each section.** 18.2.1 is followed by 18.3.1, 18.3.2 and 18.3.3. The numbering is section-based (Chapter.Section.N), so sections 18.1, 18.4, 18.5 and 18.6 simply have no figures. That is not a gap.
- **Sub-section mismatch (minor):** All three "18.3.x" figures sit inside sub-section **18.3.2** (Evidence-Based Screening Programs). Readers could confuse Figure 18.3.3 with the heading "18.3.3 Emerging Technologies", which starts right after it. This is consistent with the book-wide renumbering convention (section-level, not sub-section-level), so I'm noting it, not calling it an error.

### Duplicate figure numbers
- **None in the current chapter.**
- Historically (before `fac35e8` / `dd05398`) there were duplicates: two "Figure 18.1" (Mammography and Pap Test), two "Figure 18.2" (CTCs and TNM) and two "Figure 18.3" (Tumor Grading and Gleason). Renumbering fixed all of them.

### Text references to figures that don't exist
- **None.** The chapter prose never says "Figure", "Fig.", "shown below", "illustrated" or anything similar.

### Figures never referred to in the text
- **All four figures (18.2.1, 18.3.1, 18.3.2, 18.3.3) are never referred to in the body text.** Each one appears only as a standalone captioned image.

### Repeated or near-duplicate captions
- **None within Chapter 18.** All four captions are distinct.
- Minor overlap: the Fig 18.3.3 caption restates the LDCT eligibility criteria from the surrounding bullet list.
- The *removed* Ch18 figures have near-identical captions living elsewhere (see the history section): "TNM Staging System" and "Tumor Grading System" in Ch2 (Figs 2.4.2 and 2.4.1), CTCs in Ch19 (19.4.1) and Ch30 (30.2.1), and Gleason histology in Ch17 (17.2.1) and Ch31 (31.5.1).

### Other file-level observations
- **Orphaned Ch18-named images in `public/images/` that no current Chapter 18 page uses:**
  - `18-4-3.jpg`: JPEG, real. Still used by **Chapter 19** (Fig 19.4.1 CTCs). Byte-identical to `29-1-1-1.jpg` (Ch30 Fig 30.2.1).
  - `18-5-1.png`: PNG 1024×1024, real. **Not referenced anywhere in `content/docs`.** This is the former "TNM Staging System" (breast-specific) figure. It is **not** identical to Ch2's `2-4-3.png`, which is a different TNM image.
  - `18-5-2.png`: **This file has a `.png` extension but holds JPEG data.** It is a real image. Not referenced anywhere. It is byte-identical to `2-4-2.png` (Ch2 Fig 2.4.1 Tumor Grading), so that content survives in Ch2.
  - `18-5-2.jpg`: JPEG, real. Not referenced anywhere. Byte-identical to `30-1-3-1.jpg` (Ch17 Fig 17.2.1) and `31-4-1.jpg` (Ch31 Fig 31.5.1), so the content survives elsewhere.
  - `17-2-4.jpg`: arrived in the same merge as `17-1-1.jpg`. Named for Ch17, not Ch18. I listed it only because it showed up in the `dba47eb` file diff.
- **Unrelated to figures, for the record:** The `main` working tree still shows mojibake in Ch18 text (e.g. `5Î±-Reductase` in 4_Chemoprevention.mdx line 29, `â‰¥2.5` in 3_… line 48, `â€”` in several places). Commit `ecc0204` fixes this but is on `development` only, not yet on `main`.

---

## History: did Chapter 18 lose figures in a merge or a commit?

### Background
Before the June 2026 audit, Chapter 18 was a **diagnosis** chapter (Screening Methods, Imaging Techniques, Molecular Diagnostics/Liquid Biopsy, Cancer Staging & Grading, Conclusion). The `audit2026` branch (Evin Gultepe, 2026-06-25 → 06-29: `94693de`, `89019ee`, `4a78fae`, `47dacbd`) moved the diagnosis content to Chapter 19 and moved the old Ch17 **prevention** content into Chapter 18. `dba47eb` merged that branch into `development` on 2026-07-03.

### Figures Chapter 18 has carried over time

| Figure (old number) | Image | Added | Fate | Survives elsewhere? |
|---|---|---|---|---|
| 18.1 Mammography vs MRI | 18-1-2.jpg | `9f1e0e0` (2026-02-27) | **Kept.** Now Fig 18.3.1 | n/a (still in Ch18) |
| 18.2 Circulating Tumor Cells (CTCs) | 18-4-3.jpg | `97b96dc` (2026-02-27) | Moved out of Ch18 in `47dacbd` (file relocated to Ch19) | **Yes.** Ch19 Fig 19.4.1 (same path) |
| 18.3 Prostate Cancer Histology – Gleason Scoring | 18-5-2.jpg | `0b7476e` (2026-02-27) | **Deleted** in ordinary commit `89019ee` "audit chapter 18" (deleted the whole `6_Cancer_Staging_and_Grading.mdx`). The deletion came onto main through `dba47eb` | Yes, same image bytes: Ch17 Fig 17.2.1 (`30-1-3-1.jpg`) and Ch31 Fig 31.5.1 (`31-4-1.jpg`) |
| 18.1 Cervical Cancer Screening (Pap Test) | 18-1-2.png | `a38ac86` (2026-05-18) | **Kept.** Brought into the new structure by the `dba47eb` merge resolution. Now Fig 18.3.2 | n/a |
| 18.2 TNM Staging System (breast-specific) | 18-5-1.png | `f4dc250` (2026-05-18) | **Dropped by merge `dba47eb`.** The `audit2026` side deleted `6_Cancer_Staging_and_Grading.mdx`, and the merge resolved in favour of deleting it | **No direct survivor.** Ch2 Fig 2.4.2 "TNM Staging System" uses a *different* image (`2-4-3.png`) and a general rather than breast-specific caption. `18-5-1.png` is now unreferenced |
| 18.3 Tumor Grading System | 18-5-2.png | `f4dc250` (2026-05-18) | **Dropped by merge `dba47eb`** (same mechanism) | Yes: Ch2 Fig 2.4.1 uses a byte-identical image (`2-4-2.png`) with the same caption opening |
| 17.1 Cancers Associated with Drinking Alcohol | 17-1-1.jpg | arrived in Ch18 via `dba47eb` | **Kept.** Now Fig 18.2.1 | n/a |
| 18.3.3 Low-Dose CT Lung Cancer Screening | 18-3-2.png | `fac35e8` (2026-08-18) | **Kept.** | n/a |

`3_Imaging_Techniques.mdx` and the old Conclusion / Future Directions pages had **no figures**, so deleting them removed no images.

### Merge `dba47eb` (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development")
- Compared with first parent `e1b0ac5` (development), these image references were removed from Chapter 18:
  `18-4-3.jpg` (CTCs), `18-5-1.png` (TNM), `18-5-2.png` (Tumor Grading), `18-5-2.jpg` (Gleason).
- CTCs was relocated to Ch19, so it was not lost. Gleason was already deleted on the audit branch in `89019ee`.
- **TNM (`18-5-1.png`) and Tumor Grading (`18-5-2.png`) were lost in this merge.** They had been added on main/development (`f4dc250`, brought in by `ec43cdd`/`8bc336b`) to `6_Cancer_Staging_and_Grading.mdx`. The audit branch deleted that file, and the merge kept the deletion. The merge did not move them to Ch19 or Ch30 either. Ch30's audit log notes that its own orphan `5_Cancer_Staging_and_Grading.mdx` contains a mislabeled "Figure 18.3" (`18-5-2.jpg`) that was not migrated.
- Net result: Tumor Grading content survives as an identical image in Ch2. The breast-specific TNM figure (`18-5-1.png`) is **not used anywhere** in the book now.
- The same removals reappear in the downstream merges `64ae43d`, `57e9db8` and `1c470bc`, which carried `dba47eb` forward. They aren't new losses.

### Merge `d69fbd8` (2026-09-17, "Merge branch 'development' into visual-edits")
- **No Chapter 18 figures lost.** Compared with first parent `d3e03d6`, the only Ch18 figure change was the caption renumber "Figure 17.1" → "Figure 18.2.1" from development. Compared with second parent `a4f51ba`, there were no Ch18 changes. All four current figures were present on both sides and in the result.

### Other merges checked
`ec43cdd`, `8bc336b`, `551ca30`, `241550a`, `7094ac0`, `618b32e`: these only add figures or renumber captions. They removed no image references from Ch18.

### Ordinary (non-merge) commits that deleted an image reference in Ch18
- `94693de` "chapter 17 audit" (2026-06-25): removed the Mammography figure from the old screening page. It was restored in `47dacbd` in the new `3_Secondary_Prevention…` page. **Net: not lost.**
- `89019ee` "audit chapter 18" (2026-06-25): **deleted the Gleason figure (`18-5-2.jpg`)** with the Staging & Grading page. The image survives in Ch17 and Ch31 under other file names.
- `47dacbd` "audit restructuring" (2026-06-29): removed the CTCs figure from Ch18 by moving the file to Ch19. **Net: relocated, not lost.**
- `fac35e8`, `dd05398`, `ecc0204`: caption renumbering and encoding fixes only. No image references removed.

### Bottom line
- The four current figures are intact and point to real image files.
- During the 2026 restructuring, Chapter 18 lost two figures in merge `dba47eb` (TNM Staging `18-5-1.png`, Tumor Grading `18-5-2.png`) and one in ordinary commit `89019ee` (Gleason `18-5-2.jpg`). One more (CTCs `18-4-3.jpg`) was moved to Ch19.
- These figures were about diagnosis and staging, so their removal matches the chapter's new prevention focus. The only one whose image is now used nowhere is the **breast TNM staging figure (`18-5-1.png`)**. An author should decide whether it belongs in Ch19 or Ch30.
- Merge `d69fbd8` caused no figure loss in Chapter 18.
