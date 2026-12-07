# Chapter 32 — Figures Inventory

**Chapter:** 32. Central Nervous System Tumors (`content/docs/Chapter32/`)
**Repo state checked:** `main` @ 84a9122 (working tree clean)
**Date:** 2026-11-19
**Method:** I searched the .mdx text for `<img`, Markdown `![]()`, JSX image components, imports, and every form of "Figure" / "Fig." / "Fig". I checked image files only by whether they exist in `public/` and git history. I did not open or view any image.

Files scanned (in `meta.json` order): `1_Introduction.mdx`, `2_Glioblastoma_Multiforme.mdx`, `3_Meningiomas.mdx`, `4_Multidisciplinary_Management.mdx`, `5_Emerging_Therapies_and_Research_Frontiers.mdx`, `6_Summary.mdx`.

**Total figures: 2.** Both are in `2_Glioblastoma_Multiforme.mdx`. Sections 32.1, 32.3, 32.4, 32.5 and 32.6 have no figures.

---

## Figure list (in order)

### 1. Figure 32.2.1

| Field | Value |
|---|---|
| Figure number as written | `Figure 32.2.1` |
| Image path in .mdx | `/images/32-1-1.jpg` (line 10) |
| File under public/ | `public/images/32-1-1.jpg` — **EXISTS** (443,992 bytes) |
| Alt text | `PET Scan: Astrocytoma (Grade 1)` |
| File / section | `2_Glioblastoma_Multiforme.mdx`, lines 9–13, under `## 32.2.1 Epidemiology and Risk Factors` |
| Source line | `Source: NIH National Cancer Institute` |

**Full caption:**

> **Figure 32.2.1: PET Scan - Astrocytoma (Grade 1):** A PET scan of a 17-year-old girl with epilepsy and a grade 1 astrocytoma. The tumor appears as a blue/cold spot (low glucose metabolism) against the bright yellow/orange normal brain tissue (high glucose metabolism). Because benign tumors lack the Warburg Effect seen in malignant tumors, they paradoxically stand out more clearly on glucose PET scans — allowing diagnosis without surgical biopsy. Higher-grade malignant brain tumors, however, may blend into the brain's naturally high glucose background, requiring alternative approaches such as MRI with contrast or amino acid-based PET tracers for accurate detection.
> *Source: NIH National Cancer Institute*

**Places in the chapter text that refer to "Figure 32.2.1":** None. The caption is the only place the number appears.

### 2. Figure 32.2.2

| Field | Value |
|---|---|
| Figure number as written | `Figure 32.2.2` |
| Image path in .mdx | `/images/32-2-5.png` (line 469) |
| File under public/ | `public/images/32-2-5.png` — **EXISTS** (5,466,039 bytes) |
| Alt text | `The Stupp Protocol for Newly Diagnosed Glioblastoma` |
| File / section | `2_Glioblastoma_Multiforme.mdx`, lines 468–471, under `## 32.2.5 Treatment Strategies`, just before `### Standard of Care: The Stupp Protocol` |
| Source line | None |

**Full caption:**

> **Figure 32.2.2: The Stupp Protocol for Newly Diagnosed Glioblastoma:** Maximal safe surgical resection is followed by concurrent chemoradiotherapy (temozolomide 75 mg/m² daily with 60 Gy radiation over six weeks), followed by maintenance temozolomide (150–200 mg/m² for five days every 28 days, typically six to twelve cycles). This multimodal sequence improved median survival from 12.1 months with radiation alone to 14.6 months with combined chemoradiotherapy.

**Places in the chapter text that refer to "Figure 32.2.2":** None. The caption is the only place the number appears.

---

## Checks

| Check | Result |
|---|---|
| Numbering gaps | **None.** In Chapter.Section.Number format, section 32.2 has 32.2.1 and 32.2.2 in order. No other section has figures. |
| Duplicate figure numbers | **None.** |
| Text references to figures that don't exist | **None.** The chapter text never mentions any figure number. |
| Figures never referred to in the text | **Both:** Figure 32.2.1 and Figure 32.2.2. |
| Repeated or near-duplicate captions | **None between the two captions.** The last sentence of the 32.2.2 caption is nearly the same as body text at line 475: "...significantly improved median survival from 12.1 months with radiation alone to 14.6 months with combined chemoradiotherapy". |
| Missing image files | **None.** Both referenced files are in `public/images/`. There are no other `32-*` image files that go unused. |

### Other observations (not errors, worth a look)

1. **File names don't match figure numbers.** `32-1-1.jpg` is Figure 32.2.1, and `32-2-5.png` is Figure 32.2.2. The names come from older numbering and the subsection numbers.
2. **Figure 32.2.1 may be in the wrong place.** It shows a *grade 1 astrocytoma* PET scan in the GBM epidemiology subsection (32.2.1). It would fit better in 32.2.4 Diagnostic Approaches or an imaging discussion.
3. **"Warburg Effect" is capitalized** in the 32.2.1 caption. `content/_audit/book-reference.md:56` recommends lowercase "Warburg effect" for this caption (it calls it "Ch32 Fig 32.1").
4. **The audit file uses old numbers.** `content/_audit/book-reference.md:56` and `:682` still say "Fig 32.1" and "Fig 32.1 only (1 figure)". Both are out of date: the figure was renumbered to 32.2.1, and a second figure was added.
5. **Figure 32.2.2 has no `Source:` line.** Figure 32.2.1 has one.
6. **Small mismatch between alt text and caption title** for 32.2.1: "PET Scan: Astrocytoma" vs "PET Scan - Astrocytoma".
7. **`32-2-5.png` is about 5.5 MB.** That is large for a web image.
8. No other chapter's .mdx files refer to a Chapter 32 figure.

---

## Merge dba47eb check

`dba47eb` — "Merge remote-tracking branch 'origin/audit2026' into development" (2026-07-03). Parents: `e1b0ac5` (development) and `610a83c` (audit2026). Merge base: `29776bc`.

| Commit | Figures in Chapter32 |
|---|---|
| Merge base `29776bc` | 1 (`32-1-1.jpg`, captioned "Figure 32.1") |
| Parent 1 `e1b0ac5` | 1 (`32-1-1.jpg`, "Figure 32.1") |
| Parent 2 `610a83c` | 1 (`32-1-1.jpg`, "Figure 32.1") |
| Merge `dba47eb` | 1 (`32-1-1.jpg`, "Figure 32.1") |

**Result: Chapter 32 lost no figures in dba47eb.** Chapter32 in the merge is identical to parent 2 (`git diff dba47eb^2 dba47eb -- content/docs/Chapter32` is empty). Compared with parent 1, the merge changed text in 1, 2, 3, 4, 6 and `meta.json`, but no `<img>` or figure-caption lines.

### Figure history for Chapter 32

| Commit | Date | Change | Before or after dba47eb |
|---|---|---|---|
| `71b5138` | 2026-03-18 | Added `public/images/32-1-1.jpg` | Before |
| `fd1aff0` | 2026-03-18 | Added the `<img>` for 32-1-1.jpg to the Glioblastoma page | Before |
| `1c4bd36` | 2026-08-09 | Added `public/images/32-2-5.png` | After |
| `59e513a` | 2026-08-09 | Added the Stupp Protocol figure, captioned "Figure 32-2-5" | After |
| `dd05398` | 2026-08-19 | Renumbered: 32.1 → 32.2.1 and 32-2-5 → 32.2.2 | After |

No Chapter 32 image file or `<img>` tag has ever been deleted.
