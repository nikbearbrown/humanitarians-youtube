# Chapter 9 — Figures Inventory

- **Chapter:** 9. Cell Cycle Control and Cancer (`content/docs/Chapter9/`)
- **Repo:** medhavi-cancer, branch `main` @ `84a9122`
- **Generated:** 2026-11-08
- **Files scanned (meta.json order):** 1_Introduction, 2_Overview_of_the_Cell_Cycle_and_Its_Regulation, 3_Cell_Cycle_Checkpoints, 4_Cyclin_Dependent_Kinase_Inhibitors, 5_Tumor_Suppressor_Genes, 6_Oncogenes_and_Cell_Cycle_Dysregulation, 7_Disruption_of_Cell_Cycle_Control_in_Cancer, 8_Therapeutic_Implications, 9_Summary
- **Search patterns:** `<img`, `![…]` (Markdown images), `Image`/`src=` components, `Figure`/`Fig.` (case-insensitive), image file extensions (`.jpg/.png/.svg/.gif/.webp`), and wording like "illustrated", "shown", "see", "diagram".

**Total figures: 1**

---

## Figure list

### Figure 9.6.1

| Field | Value |
|---|---|
| Figure number as written | `Figure 9.6.1` |
| Image path in .mdx | `/images/9-5-1.jpg` |
| Matching file under public/ | `public/images/9-5-1.jpg` — **exists** (JPEG, 1350×900, ~787 KB) |
| Alt text | `Oncogenes` |
| File | `content/docs/Chapter9/6_Oncogenes_and_Cell_Cycle_Dysregulation.mdx` (image line 14, caption line 16) |
| Section | 9.6 Oncogenes and Cell Cycle Dysregulation › **9.6.1 Proto-oncogenes and Oncogenes** |
| References to it in the chapter text | **None** |

**Full caption text:**

> **Figure 9.6.1: Oncogenes:** This graphic illustrates the stages of how a normal cell is converted to a cancer cell when an oncogene becomes activated. Proto-oncogenes normally regulate cell growth and division, but genetic alterations through mutation, gene amplification, or chromosomal rearrangements can transform them into oncogenes that drive uncontrolled cell proliferation.
> Source: National Cancer Institute. Public domain.

---

## Checks

| Check | Result |
|---|---|
| Numbering gaps | None. Only one figure, numbered 9.6.1, which is the first figure in section 9.6. Sections 9.1–9.5 and 9.7–9.9 have no figures. |
| Duplicate figure numbers | None |
| Text references to figures that don't exist | None. The chapter text never mentions "Figure"/"Fig." outside the caption. |
| Figures never referred to in the text | **Figure 9.6.1.** The body text never points to it (no "see Figure 9.6.1"). |
| Repeated / near-duplicate captions | None (only one caption) |
| Missing image files | None |
| Unused Chapter 9 images in public/ | None. `9-5-1.jpg` is the only `public/images/9-*` file, and it is used. (`24-9-*.jpg` files belong to Chapter 24.) |
| References from other chapters | None. No `.mdx` outside Chapter 9 mentions `Figure 9.x` or `9-5-1`. |

### Other observations (not errors as such)

1. **The filename doesn't match the figure number:** the file is `9-5-1.jpg`, but the figure is 9.6.1 in section 9.6. The filename probably comes from an older section numbering. It still renders correctly, but the mismatch can confuse anyone matching files to figures.
2. **The caption title has two colons** ("Figure 9.6.1: Oncogenes:"). The second colon is a style point to check against the house caption format.
3. **Numbering history:** commit `64b8a7d` (2026-04-08) added the figure as "Figure 9.1". Commit `dd05398` (2026-08-19, "Renumber figures, videos and tables to Chapter.Section.Number format") renamed it to "Figure 9.6.1".

---

## Merge dba47eb check

`dba47eb` (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development")
- Parent 1 (development): `e1b0ac5`
- Parent 2 (audit2026): `610a83c`
- Merge base: `29776bc`

| Snapshot | `<img>` / figure captions in Chapter9 |
|---|---|
| Merge base `29776bc` | 0 |
| Parent 1 `e1b0ac5` (development) | 1 — `/images/9-5-1.jpg`, "Figure 9.1: Oncogenes" (file 6) |
| Parent 2 `610a83c` (audit2026) | 0 |
| Merge result `dba47eb` | 1 — the same figure, unchanged |

- Diffing the merge against parent 1 shows **no removed lines** with an image, a figure caption or an image path. The merge did change other Chapter 9 text (for example, it renamed `9_Conclusion.mdx` to `9_Summary.mdx` and edited files 2, 4, 5, 7 and 8), but none of those edits removed figure markup.
- Against parent 2, the merge only **adds** the figure block (6 lines in file 6).
- Commit `64b8a7d`, which added the figure, is not an ancestor of the audit2026 side. So audit2026 never had the figure, and the merge kept it from development.
- Across all branches (`git log --all -G'(<img|Figure 9|!\[)'`), only two commits ever touched figure markup in Chapter 9: `64b8a7d` (added it) and `dd05398` (renumbered it). Chapter 9 has never had more than this one figure.

**Conclusion: Chapter 9 did not lose any figures in merge dba47eb.**
