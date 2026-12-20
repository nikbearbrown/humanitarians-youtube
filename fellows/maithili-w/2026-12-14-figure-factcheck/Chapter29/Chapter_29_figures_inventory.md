# Chapter 29 — Figure Inventory

- **Repo:** medhavi-cancer, branch `main` @ `c88475d` (clean working tree). `development` (`109bd5c`) has the same Chapter 29 files: zero image or figure references.
- **Chapter:** `content/docs/Chapter29/` — "29. Clinical Trials and Regulatory Pathways"
- **Files (meta.json order):**
  1. `1_Introduction_to_Clinical_Trials_and_Regulatory_Pathways.mdx` (29.1)
  2. `2_Trial_Phases_and_Design.mdx` (29.2.1–29.2.7)
  3. `3_FDA_EMA_Approval_Processes.mdx` (29.3.1–29.3.7)
  4. `4_Compassionate_Use_and_Expanded_Access.mdx` (29.4.1–29.4.8)
  5. `5_Summary.mdx` (29.5, incl. "Future Directions" subsection)
- **Method:** I searched every .mdx file for `<img`, `![`, `src=`, `.png/.jpg/.jpeg/.svg/.webp/.gif`, `import`, JSX components (`<Capital…`), and the words "Figure", "figure", "Fig.", "image" and "caption". I checked `public/` for files that match. I did not open or view any image files. To identify file types, I used only `file` header metadata on the `29-*.jpg` files.

---

## 1. Figure inventory

**Chapter 29 has no figures.**

| # | Figure no. | Image path in .mdx | File under public/ | Exists / real image | Caption | File / section | Text references |
|---|---|---|---|---|---|---|---|
| — | none | none | none | n/a | n/a | n/a | none |

- No `<img>` tags, Markdown images, image imports or figure components appear in any of the five files.
- None of the five files contains the word "Figure" or "Fig.", in a caption or in body text.

## 2. Checks

| Check | Result |
|---|---|
| Numbering gaps | None (no figures) |
| Duplicate figure numbers | None |
| Text references to figures that don't exist | **None in the current text.** One existed in the past; see §4. |
| Figures never referred to in the text | None (no figures) |
| Repeated or near-duplicate captions | None (no captions) |

## 3. The `public/images/29-*.jpg` files belong to Chapter 30, not Chapter 29

There are ten files named `public/images/29-*.jpg`. **None of them is used in Chapter 29.** They were made for the *old* Chapter 29 ("Future Directions in Cancer Treatment Research"). The "audit restructuring" commit `47dacbd` (Evin Gultepe, 2026-06-29) renumbered that content to **Chapter 30**. The filenames kept the old "29-" prefix. All ten are referenced from `content/docs/Chapter30/` at HEAD. `file` reports each one as a real JPEG with sensible dimensions, not a stub.

| Image file | Size | `file` header | Referenced at HEAD in | alt text |
|---|---|---|---|---|
| public/images/29-1-1-1.jpg | 125,084 B | JPEG 1500×1500 | Chapter30/2_Liquid_Biopsies…mdx:10 | Circulating Breast Tumor Cells |
| public/images/29-1-1-2.jpg | 108,844 B | JPEG 886×826 | Chapter30/2_Liquid_Biopsies…mdx:23 | Time Series of Microtentacles on a Breast Tumor Cell |
| public/images/29-2-3-1.jpg | 432,742 B | JPEG 870×1204 | Chapter30/3_Artificial_Intelligence…mdx:27 | Leveraging AI to Improve Cancer Detection |
| public/images/29-3-1-1.jpg | 1,235,688 B | JPEG 1068×1068 | Chapter30/4_Organoids…mdx:14 | Xenograft Model of Prostate Cancer |
| public/images/29-3-2-1.jpg | 515,959 B | JPEG 1500×1500 (grayscale) | Chapter30/4_Organoids…mdx:28 | Mesothelioma Microenvironment |
| public/images/29-3-5-1.jpg | 623,185 B | JPEG 2250×2000 | Chapter30/4_Organoids…mdx:56 | Mobile Cancer Factories |
| public/images/29-4-1-1.jpg | 245,939 B | JPEG 870×1654 | Chapter30/5_Microbiome_and_Cancer.mdx:14 | Finding New Ways to Help the Immune System Fight Cancer |
| public/images/29-5-3-1.jpg | 793,942 B | JPEG 2600×2060 | Chapter30/6_Metabolic_Targeting…mdx:332 | Lipogenesis in Prostate Cancer |
| public/images/29-6-3-1.jpg | 1,477,625 B | JPEG 2500×1990 | Chapter30/7_Novel_Combinatorial_Approaches.mdx:242 | Anti-Tumor Immune Response |
| public/images/29-7-1-1.jpg | 664,692 B | JPEG 1500×1500 | Chapter30/8_Addressing_Treatment_Resistance…mdx:11 | Treatment-Resistant Breast Cancer Cells |

**Note:** The prefix "29-" no longer matches the chapter that uses these images (Chapter 30). Anyone working by filename could mistake them for Chapter 29 figures. There are no `public/images/28-*` files, so the clinical-trials content never had images of its own under its old Chapter 28 number either.

## 4. History: did Chapter 29 lose figures?

### Where the current Chapter 29 content came from
- The current Chapter 29 ("Clinical Trials and Regulatory Pathways") was **Chapter 28** until `47dacbd` renamed it.
- In every commit in the repo, the clinical-trials files never contained an `<img>` or Markdown image, under either chapter number. I checked this with `git log --all -G` across `*Clinical_Trials*`, `*Trial_Phases*`, `*FDA_EMA*`, `*Compassionate*` and the summary files.
- **One text reference to a figure that never existed was removed:**
  - `f861e89` (initial import, 2025-09-09) added this to `Chapter28/2_FDA_EMA_Approval_Processes.mdx`: "Overall, there was little difference in EMA approval rates for orphan and non-orphan medicine applications **(see Figure 3-4)** and no discernable differences in approval rates across therapeutic areas."
  - "Figure 3-4" refers to a figure in the outside source report (the sentence sits next to IOM/workshop-summary material). The textbook never had that figure.
  - `380a037` ("audir 28", Evin Gultepe, 2026-06-27) deleted only "(see Figure 3-4)" and kept the rest of the sentence. It now reads, under **Approval Rate Comparisons**, at `content/docs/Chapter29/3_FDA_EMA_Approval_Processes.mdx:64` (section 29.3.6 Harmonization and Global Considerations). This was a correct clean-up, not a lost figure.

### The old Chapter 29 path (`content/docs/Chapter29/` before the restructure)
- Eight "Mapping images to the subsections of chapter 29" commits (Kalyan Kumar, 2026-03-17) added 10 `<img>` tags and removed none: `6f7c9b6` (+2), `53a49b7` (+1), `4b0fee0` (+2), `ff7020a` (+1), `f011827` (+1), `403b083` (+1), `9115ae7` (+1), `599a172` (+1).
- `47dacbd` "audit restructuring" (2026-06-29) removed all 10 from the `Chapter29/` path. That content was renamed to `Chapter30/`. The sorted `<img>` tags in `47dacbd^:Chapter29` and `47dacbd:Chapter30` are **identical**. They are also unchanged from `47dacbd` to HEAD. **Nothing was lost; it moved.**
- `72d56b5` ("audit 29") changed old Chapter 29 text but added or removed no `<img>` lines.
- The commits after the restructure (`f7123ae`, `30c554c`, `557bd8f`, `6f75d1f`, `b44b0e1`, `485e5ce`) are text, mojibake and BOM fixes. None of them touches an image or figure reference.

### Merges
I checked every merge commit in the repo (`git rev-list --all --merges`). For each one, I compared the number of `<img>`/`![` references in Chapter28, Chapter29 and Chapter30 against both parents.
- **`dba47eb`** (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development"): Chapter29 went from 10 image refs (first parent `e1b0ac5`) to 0. This is the restructure from `47dacbd` reaching `development`. Chapter30 at `dba47eb` holds all 10 refs. **No figures lost.**
- **`d69fbd8`** (2026-09-17, "Merge branch 'development' into visual-edits"): no diff in `content/docs/Chapter29` or `public/images/29-*` against either parent. Chapter29 = 0 refs, Chapter30 = 10 refs. **No figures lost.**
- Three other merges showed the same 10 → 0 drop for Chapter29, all from the same restructure arriving on another branch: `1c470bc` (PR #17, 2026-07-09), `64ae43d` (PR #18, 2026-07-09) and `57e9db8` (PR #23, 2026-07-15). In each one, Chapter30 has all 10 refs. **No figures lost.**
- No merge reduced the image-reference count in Chapter28 or Chapter30.

### Other branches
- Every local and remote branch has zero image or figure references in `content/docs/Chapter29`, except `origin/janvi-feature` (last commit `f4dc250`, 2026-05-18).
- That branch is from before the restructure. Its Chapter29 is still the old "Future Directions" chapter with the 10 images, which are now in Chapter 30. It is not a source of missing Chapter 29 figures.

## 5. Summary
- The current Chapter 29 has **0 figures** and **0 figure references**. Nothing is missing, misnumbered, duplicated or orphaned.
- No merge (including `dba47eb` and `d69fbd8`) and no ordinary commit lost a Chapter 29 figure. The 10 images on the old Chapter29 path moved intact to Chapter 30 in `47dacbd`.
- The only figure-related change in the clinical-trials content's history was the removal of a "(see Figure 3-4)" reference copied from the source, in `380a037`. No such figure ever existed in the book.
- **Possible follow-ups (not done):**
  - Chapter 29 is entirely text. If the editors want visuals, they would have to be newly sourced, for example a trial-phase diagram or an FDA/EMA pathway comparison.
  - The `29-*.jpg` filenames used by Chapter 30 could be renamed to avoid confusion.
