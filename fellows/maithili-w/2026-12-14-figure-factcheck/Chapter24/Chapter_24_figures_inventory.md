# Chapter 24 — Figures Inventory

**Chapter:** 24. Hormonal Therapies (`content/docs/Chapter24/`)
**Repo state checked:** local `main` at `c88475d` (same as `origin/main`). Also checked: `origin/development` at `109bd5c`, `origin/visual-edits` at `09bcf0d`, `origin/text-edits` at `8fa8b89`.
**Date of check:** 2026-12-17
**Method:** Read every `.mdx` file and `meta.json` in the chapter, and grepped for `<img`, `![`, `images/`, "Figure", "Fig." and any figure number. Git history traced with `git log -S/-G --all`, plus a sweep that compares `<img` counts in every merge that touches `content/docs/Chapter24` (`--full-history`). Image files were checked only by size, magic bytes (`file`) and git tracking. None were opened or viewed.

---

## 1. Summary

- **Chapter 24 has no figures right now.** No `<img>`, Markdown image, `<Figure>` component, caption or "Figure 24.x" text appears in any of its 11 pages. This is true on `main` and also on `origin/development`, `origin/visual-edits` and `origin/text-edits`.
- **No text references figures.** No sentence in the chapter mentions a figure by number or in general ("see figure", "Fig.", and so on).
- So there are **no numbering gaps, duplicate numbers, dangling references, unreferenced figures or duplicate captions** to report in the live chapter.
- **Figures were lost in a merge: confirmed.** Merge **`dba47eb`** (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development") dropped the chapter's only two hormonal-therapy figures:
  - **Breast Cancer Biomarkers** (`/images/23-1-1.jpg`)
  - **Prostate Hormone Loop** (`/images/23-1-2.jpg`)

  Both sat in the file that is now `content/docs/Chapter24/2_Hormone_Sensitive_Cancers.mdx`. **Chapter 24 is their natural home**, which confirms the Chapter 23 finding. Two later merges into `main` (`1c470bc`/`64ae43d`/`57e9db8`, July 2026) dropped the same two references again on the `main` line (see §4).
- **Merge `d69fbd8` did not affect Chapter 24.** Its diff against both parents is empty for this chapter, and neither side had any image references there.
- **No ordinary (non-merge) commit ever deleted a hormonal-therapy image reference.** The only commit that ever touched `23-1-1.jpg` / `23-1-2.jpg` is `ef3c7fc`, which added them.
- **The `public/images/24-*` files do not belong to this chapter's content.** They were made for the old Chapter 24 ("Targeted Therapies"), which moved to Chapter 25 in the audit renumbering (`47dacbd`). All 8 of those figures are still in use in Chapter 25 (see §5).

---

## 2. Figure-by-figure inventory (current chapter)

| # | Figure no. as written | Image path in .mdx | File under public/ | Exists / real image? | Caption | File / section | Text references |
|---|---|---|---|---|---|---|---|
| — | *(none)* | — | — | — | — | — | — |

The chapter has no figures. Pages checked (in `meta.json` order):

| Page | Figures | Figure refs in text |
|---|---|---|
| `1_Introduction.mdx` (24.1) | 0 | 0 |
| `2_Hormone_Sensitive_Cancers.mdx` (24.2) | 0 | 0 |
| `3_Mechanisms_of_Hormonal_Action.mdx` (24.3) | 0 | 0 |
| `4_Anti_Estrogen_Therapies.mdx` (24.4) | 0 | 0 |
| `5_Aromatase_Inhibitors.mdx` (24.5) | 0 | 0 |
| `6_Anti_Androgen_Therapies.mdx` (24.6) | 0 | 0 |
| `7_GnRH_Agonists_and_Antagonists.mdx` (24.7) | 0 | 0 |
| `8_Steroidogenesis_Inhibitors.mdx` (24.8) | 0 | 0 |
| `9_Clinical_Considerations_and_Patient_Selection.mdx` (24.9) | 0 | 0 |
| `10_Resistance_Mechanisms_and_Second_Line_Therapies.mdx` (24.10) | 0 | 0 |
| `11_Summary.mdx` (24.11) | 0 | 0 |

## 3. Flags (current chapter)

| Check | Result |
|---|---|
| Numbering gaps | None (no figures) |
| Duplicate figure numbers | None |
| Text references to figures that don't exist | None. No figure references at all |
| Figures never referred to in the text | None in the live chapter. Note: the two lost figures (§4) were never cited in the text either when they existed |
| Repeated / near-duplicate captions | None |

---

## 4. Figures lost from this chapter's content

### 4.1 The two lost figures

Both were added by **`ef3c7fc`** (risa-samanta, 2026-04-20, "Mapping images to chapter 23 subsection") to `content/docs/Chapter23/2_Hormone_Sensitive_Cancers.mdx`. At that time the hormonal-therapies chapter was Chapter 23. That file is now `content/docs/Chapter24/2_Hormone_Sensitive_Cancers.mdx`.

**Lost figure A**

- **Figure number as written:** Figure 23.1
- **Image path:** `/images/23-1-1.jpg` (alt: "Breast Cancer Biomarkers")
- **File under public/:** `public/images/23-1-1.jpg`: **exists**, 25,849 bytes, real JPEG (JFIF 1.01), tracked in git, not an LFS pointer or stub
- **Position:** after the bullet list ending "Responsiveness to endocrine therapies" at the end of **§23.1.1 Breast Cancer**. That section is now **§24.2.1 Breast Cancer** in `2_Hormone_Sensitive_Cancers.mdx` (just before `## 24.2.2 Prostate Cancer`).
- **Full caption:**
  > **Figure 23.1: Breast Cancer Biomarkers:** Drawing showing a breast cancer cell with estrogen receptor, progesterone receptor, and Ki-67 proteins inside the nucleus, and a HER2 protein on the surface. Breast cancer cells are tested for these biomarkers to help determine the stage of cancer and plan treatment. Approximately 70% of breast cancers express estrogen and/or progesterone receptors, making them candidates for hormone-targeted therapies.
  > *Source: Illustration by Terese Winslow, National Cancer Institute. U.S. Government has reuse rights.*
- **Text references:** none, then or now.

**Lost figure B**

- **Figure number as written:** Figure 23.2
- **Image path:** `/images/23-1-2.jpg` (alt: "Prostate Hormone Loop")
- **File under public/:** `public/images/23-1-2.jpg`: **exists**, 42,153 bytes, real JPEG (JFIF 1.01), tracked in git, not a stub
- **Position:** after the bullet list ending "Eventual progression to castration-resistant disease" at the end of **§23.1.2 Prostate Cancer**. That section is now **§24.2.2 Prostate Cancer** (just before `## 24.2.3 Endometrial Cancer`).
- **Full caption:**
  > **Figure 23.2: Prostate Hormone Loop:** Drawing showing how androgens (male sex hormones) are made in the body. The hypothalamus releases luteinizing hormone-releasing hormone (LHRH), which causes the pituitary to make luteinizing hormone (LH). LH acts on cells in the testicles to make testosterone. Androgens are also made by the adrenal glands. Androgens cause prostate cells to grow and may also cause prostate cancer cells to grow.
  > *Source: Illustration by Terese Winslow, National Cancer Institute. U.S. Government has reuse rights.*
- **Text references:** none, then or now.

Neither image is referenced anywhere in `content/` on `main` today. Both files are orphaned in `public/images/`.

### 4.2 How they were lost: merge `dba47eb`

- `dba47eb` (dhruv0206, 2026-07-03). Parents: `e1b0ac5` (development) and `610a83c` (`origin/audit2026`). Merge base: `29776bc`.
- **Parent 1 (development)** contained `ef3c7fc`, so `Chapter23/2_Hormone_Sensitive_Cancers.mdx` had both `<img>` blocks (lines 17–21 and 35–39).
- **Parent 2 (audit2026)** did not contain `ef3c7fc`. Its audit commit `47dacbd` ("audit restructuring", 2026-06-29) had already renamed `Chapter23/2_Hormone_Sensitive_Cancers.mdx` → `Chapter24/2_Hormone_Sensitive_Cancers.mdx`, starting from the version without figures.
- **Merge result:** `Chapter23/2_Hormone_Sensitive_Cancers.mdx` is gone and `Chapter24/2_Hormone_Sensitive_Cancers.mdx` has **0** image references. The figure additions from development were not carried across the rename.

**Verdict on the Chapter 23 finding: correct.** `dba47eb` dropped Breast Cancer Biomarkers (`23-1-1.jpg`) and Prostate Hormone Loop (`23-1-2.jpg`), and their natural home is now Chapter 24, §24.2.1 and §24.2.2.

### 4.3 Repeat drops on the `main` line

`main` received `ef3c7fc` by its own route, so the same two references were dropped again when development (post-audit) was merged into `main`. At `92bcf15` (main, 2026-07-09) `Chapter23/2_Hormone_Sensitive_Cancers.mdx` still had both references. They were gone after these merges:

| Merge | Date | Parents (Ch24 `<img>` count) | Note |
|---|---|---|---|
| `dba47eb` | 2026-07-03 | `e1b0ac5`=8, `610a83c`=0 → 0 | **Original loss of 23-1-1 / 23-1-2** (plus the targeted-therapy figures moving out of Ch24) |
| `1c470bc` (PR #17, development → thejus branch line) | 2026-07-09 | `776f024`=8, `563e8bd`=0 → 0 | Renumbering only; `776f024` did not have the 23-1-x figures |
| `64ae43d` (PR #18, main → …) | 2026-07-09 | `1c470bc`=0, `92bcf15`=8 → 0 | `92bcf15` had 23-1-x refs; **dropped again** |
| `57e9db8` (PR #23, development → main) | 2026-07-15 | `92bcf15`=8, `67c40b6`=0 → 0 | `92bcf15` had 23-1-x refs; **dropped again** |
| `109bd5c` (PR #58) | 2026-12-10 | 0, 0 → 0 | No change |

The "8" counts are the old Targeted Therapies figures. Their drop from Chapter24 is a **relocation to Chapter 25, not a loss** (§5). The only real losses are the two hormonal figures.

### 4.4 Merge `d69fbd8`

- `d69fbd8` (risa-samanta, 2026-09-17, "Merge branch 'development' into visual-edits"). Parents `d3e03d6`, `a4f51ba`.
- Chapter 24 diff against each parent: **empty**. Chapter 24 image references: 0 / 0 / 0. **No figures lost here.**

### 4.5 Ordinary commits

- `git log --all -S'23-1-1.jpg'` and `-S'23-1-2.jpg'` return only `ef3c7fc` (the addition). **No ordinary commit deleted them.**
- Non-merge commits that changed `<img>` / "Figure" lines under the hormonal files or `Chapter24/`: `16844b8`, `6d7f0f2`, `268099c`, `2099aa8` (added targeted-therapy figures), `ef3c7fc` (added the hormonal figures), `9071d16` and `47dacbd` (audit: moved targeted-therapy figures between files and then to Chapter 25). None of them deleted a hormonal-therapy figure.

---

## 5. Note on the `public/images/24-*` files

These are named "24-" because they were made for the old Chapter 24, **Targeted Therapies** (added Feb 2026 by `16844b8`, `6d7f0f2`, `268099c`, `2099aa8`). `47dacbd` moved that chapter to Chapter 25. They do not match the current hormonal content. All files exist and are real images:

| File | Size | Type | Old caption no. | Used on `main` today in |
|---|---|---|---|---|
| `24-3-1.gif` | 33,530 B | GIF 89a 1000×986 | Fig 24.1 Monoclonal Antibodies (originally referenced as `24-3-1.jpg`, which does not exist; now referenced as `.gif`) | `Chapter25/4_Monoclonal_Antibodies.mdx:10` |
| `24-3-3.jpg` | 81,966 B | JPEG | Fig 24.2 HER2-Targeting Nanoparticles | `Chapter25/4_Monoclonal_Antibodies.mdx:50` |
| `24-7-1.jpg` | 78,101 B | JPEG | Fig 24.3 What is Drug Resistance? | `Chapter25/8_Resistance_Mechanisms_to_Targeted_Therapies.mdx:12` |
| `24-7-4.jpg` | 469,544 B | JPEG | Fig 24.4 Mesothelioma Spheroid | `Chapter25/8_Resistance_Mechanisms_to_Targeted_Therapies.mdx:68` |
| `24-9-5a.jpg` | 1,158,575 B | JPEG | Fig 24.5 Nanoparticles in the Brain | `Chapter25/11_Summary.mdx:108` |
| `24-9-5b.jpg` | 35,134 B | JPEG | Fig 24.6 Radiopharmaceuticals | `Chapter25/11_Summary.mdx:120` |
| `24-9-1.jpg` | 146,672 B | JPEG | Fig 24.7 How PROTACs Work | `Chapter25/11_Summary.mdx:218` |
| `24-10-1.jpg` | 902,909 B | JPEG | Fig 24.8 Tumor Heterogeneity | `Chapter25/10_Challenges_and_Limitations.mdx:10` |

These belong in the Chapter 25 inventory, not here. No caption text on `main` still says "Figure 24.x" (grep for `Figure 24\.` in `content/` returns nothing), so they have presumably been renumbered there.

---

## 6. Recommendation (not applied; nothing in the repo was changed)

Restore the two figures to `content/docs/Chapter24/2_Hormone_Sensitive_Cancers.mdx`:

- `23-1-1.jpg` (Breast Cancer Biomarkers) at the end of **§24.2.1**, renumbered **Figure 24.1**
- `23-1-2.jpg` (Prostate Hormone Loop) at the end of **§24.2.2**, renumbered **Figure 24.2**

Consider adding an in-text reference to each, since neither was ever cited. Optionally rename the files to `24-2-1.jpg` / `24-2-2.jpg`. That would clash with nothing, but `24-*` is already used for the old targeted-therapy images, so leaving the names as they are may cause less confusion. Note that the AGENTS.md rule says not to hand-edit generated chapter files in `content/docs/`, so check with the maintainers how restorations should be made.

### Side observation (not figure-related)
On `main`, Chapter 24 text still contains mojibake (e.g., `ERÎ±`, `â€”`, `17Î±`, `10â€“20%`) and BOMs. This is fixed on `origin/development` by `300f262` ("Ch24: repair mojibake and strip byte-order marks"), which has not yet reached `main`.
