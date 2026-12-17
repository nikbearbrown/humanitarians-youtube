# Chapter 21: Figure Inventory

- **Chapter:** `content/docs/Chapter21`, "21. Surgical Oncology"
- **Repo state checked:** `main` @ `c88475d` (working tree clean). Also compared with `origin/development` @ `109bd5c`. That branch has five Ch21 text-edit commits (Kehinde Obidele, 2026-12-08: `f1ecc42`, `2deedac`, `1b44e64`, `3ee48da`, `e84388d`) that are not on `main` yet. **They change no image, caption or figure reference**, so the figure state is the same on both branches.
- **Date:** 2026-12-17
- **Method:** Read every `.mdx` file in the chapter and searched for `<img`, `![`, `<Image`, `src=`, image extensions, "Figure"/"Fig."/"figure", "illustrat", "diagram", "shown in/above/below", "image", "photo" and caption markup. Checked `public/images/` by name, size and `file` type only. **No image file was opened or viewed.** Git history was traced by comparing each merge with its parents (every merge on all branches), using `git log -S` on each image path, and scanning every non-merge commit's diff for removed `<img`/`![` lines under `Chapter20/` and `Chapter21/`.

Pages (from `meta.json`): `1_Introduction`, `2_Principles_of_Cancer_Surgery`, `3_Types_of_Surgical_Procedures`, `4_Minimally_Invasive_Surgery`, `5_Reconstructive_Surgery`, `6_Summary`.

---

## 1. Current figures in Chapter 21 (in order)

**One figure.** Pages 1, 2, 3, 4 and 6 have no images.

| # | Figure no. as written | .mdx image path | public/ file | Exists? | Real image? (by `file`/size only) | File / section | Text references |
|---|---|---|---|---|---|---|---|
| 1 | **Figure 21.5.1** | `/images/20-4-2.jpg` | `public/images/20-4-2.jpg` | Yes | Yes. JPEG (JFIF), 1350×900, 150 dpi, 691,044 B. Not a stub, and there is no Git LFS (`.gitattributes` absent) | `Chapter21/5_Reconstructive_Surgery.mdx`, lines 21–24. §21.5.2 Breast Reconstruction → "Immediate vs. Delayed Reconstruction" (heading at line 15) | **None** |

### Full caption (verbatim)

1. **Figure 21.5.1: Breast Reconstruction Post-Mastectomy:** Side view showing breast reconstruction following mastectomy. The surgical scar (cicatrix) extends from the nipple area to the underarm, demonstrating the healing process and outcomes of reconstructive surgery.
   *Source: Linda Bartlett (Photographer) / NIH National Cancer Institute*. Alt text: "Breast Reconstruction Post-Mastectomy". Markup: `<img ... width="80%"/>`, then the caption in `<p style={{textAlign: "justify"}}><em><strong>…</strong> … <small>Source: …</small></em></p>`.

### Text references to figures
- **None in the chapter.** No "Figure", "Fig." or "see figure" wording appears in the prose.
- False positives I checked and ruled out:
  - `2_Principles_of_Cancer_Surgery.mdx:52`, "image-directed … biopsy". This is clinical imaging, not a figure.
  - `5_Reconstructive_Surgery.mdx:106, 120, 144, 150`: "photo-reactive", "three-dimensional images" (MRI), "body image". None of these refers to a figure.
  - On `origin/development` only, `4_Minimally_Invasive_Surgery.mdx` (LACC paragraph) has the sentence "Those figures are set out under surgeon volume below." Here "figures" means numbers, not a figure, but the wording could be misread as one.

---

## 2. Flags for the current chapter

| Check | Result |
|---|---|
| Numbering gaps | **Number format:** 21.5.1 is the only figure and is correctly the first in §21.5 under the Chapter.Section.Number scheme (`dd05398`, 2026-08-19). No gap in that sense. Sections 21.1 to 21.4 and 21.6 have no figures. |
| Duplicate figure numbers | None |
| Text references to figures that don't exist | None |
| Figures never referred to in the text | **Figure 21.5.1.** No prose mentions it. |
| Repeated / near-duplicate captions | None in Ch21. (The same caption appeared under "Figure 20.1" in the old Chapter 20 and was carried over. It is not duplicated anywhere in the current book.) |
| Missing / stub image files | None |
| Naming note | The file is named `20-4-2.jpg` after the old Chapter 20 numbering but is used as Figure 21.5.1. It is not wrong, but the name doesn't match the figure number. |

---

## 3. Merge / deletion audit

### Background
Before the 2026 audit restructuring, the surgical oncology pages lived in `content/docs/Chapter20` ("20. Surgical Oncology"). `Chapter21` was Radiation Therapy at that time. The `audit2026` branch (`47dacbd` "audit restructuring") moved the surgery pages to `Chapter21` and the radiation pages to `Chapter22`. It reached `development` through merge **dba47eb**. The renames at dba47eb, as Git detects them:
- `Chapter20/2_Principles_of_Cancer_Surgery.mdx` → `Chapter21/2_Principles_of_Cancer_Surgery.mdx` (R078)
- `Chapter20/3_Types_of_Surgical_Procedures.mdx` → `Chapter21/3_Types_of_Surgical_Procedures.mdx` (R086)
- `Chapter20/5_Reconstructive_Surgery.mdx` → `Chapter21/5_Reconstructive_Surgery.mdx` (R091)
- `Chapter20/6_Conclusion.mdx` → `Chapter21/6_Summary.mdx` (R069)
- `Chapter21/1_Introduction.mdx` and `Chapter21/4_Minimally_Invasive_Surgery.mdx` were written new. The old `Chapter20/4_Minimally_Invasive_Surgery.mdx` was deleted, but it had no images.

### dba47eb: **3 figures LOST. The Chapter 20 finding is CONFIRMED.**
`dba47eb` "Merge remote-tracking branch 'origin/audit2026' into development" (dhruv0206, 2026-07-03). It is an ancestor of current `main`.

- **First parent `e1b0ac5` (development)** had 4 surgery figures:
  - `Chapter20/2_Principles_of_Cancer_Surgery.mdx:13`: `/images/20-1-1-2.png`, **Figure 20.2: Radical Mastectomy**
  - `Chapter20/2_Principles_of_Cancer_Surgery.mdx:25`: `/images/20-1-1-1.png`, **Figure 20.1: Wedge Resection of the Lung**
  - `Chapter20/3_Types_of_Surgical_Procedures.mdx:27`: `/images/20-2-1.png`, **Figure 20.3: Transverse Colectomy with Anastomosis**
  - `Chapter20/5_Reconstructive_Surgery.mdx:24`: `/images/20-4-2.jpg`, Figure 20.1: Breast Reconstruction Post-Mastectomy
- **Second parent `610a83c` (audit2026)** had only `Chapter21/5_Reconstructive_Surgery.mdx:21` (`20-4-2.jpg`, captioned "Figure 21.1").
- **Merge result** kept the audit2026 version of the pages, so the `<img>` and caption blocks for **`20-1-1-1.png`, `20-1-1-2.png` and `20-2-1.png` were dropped**.
- **Why:** the three references were added by `0ac258d` (20-1-1-1.png, 20-1-1-2.png) and `fc82d18` (20-2-1.png), both by risa-samanta on 2026-05-18. Neither commit is an ancestor of `610a83c`. audit2026 forked at `29776bc` (PR #11, 2026-06-22), and that commit does not contain them. So the audit branch rewrote these pages without the figures, and when the merge took the audit side, the figures were dropped without any conflict. `8e91f20` (20-4-2.jpg, 2026-03-17) *was* on audit2026, which is why that figure survived.
- `git log -S` shows only the commits that *added* each reference. No ordinary commit ever removed them. The only removal happened in this merge.
- **Current state:** the three image files are still in `public/images/` and are real images. **No `.mdx` anywhere in `content/` references them, so they are orphaned.**

| Lost image | public/ file (exists / type by `file`) | Old caption number + title | Old location (at e1b0ac5) | Matching place in current Ch21 |
|---|---|---|---|---|
| `20-1-1-2.png` | Yes. 1,570,995 B. **JPEG data (2048×2048) despite the `.png` extension** | Figure 20.2: Radical Mastectomy | `Chapter20/2_Principles_of_Cancer_Surgery.mdx`, §20.1.1 Historical Evolution and Current Philosophy | §21.2.1, `2_Principles_of_Cancer_Surgery.mdx:7` |
| `20-1-1-1.png` | Yes. PNG 1024×1024, 1,187,354 B | Figure 20.1: Wedge Resection of the Lung | same file and section | §21.2.1, `2_Principles_of_Cancer_Surgery.mdx:7` |
| `20-2-1.png` | Yes. PNG 1024×1024, 1,142,697 B | Figure 20.3: Transverse Colectomy with Anastomosis | `Chapter20/3_Types_of_Surgical_Procedures.mdx`, §20.2.1 → "Examples of Curative Procedures" | "Examples of Curative Procedures", `3_Types_of_Surgical_Procedures.mdx:18` (§21.3.1) |

Full captions of the lost figures, verbatim as they stood at `e1b0ac5`, are recorded in `../Chapter20/Chapter_20_figures_inventory.md` §2. In short:
- *Radical Mastectomy*: removal of the entire breast, axillary nodes and pectoralis major/minor; largely replaced by less extensive procedures. Source: Humanitarians AI / Medhavi Cancer Textbook.
- *Wedge Resection of the Lung*: small wedge-shaped portion of a lobe with margin; most tissue-conserving lung resection. Same source.
- *Transverse Colectomy with Anastomosis*: removal of a transverse colon segment, ends rejoined; avoids permanent colostomy in most cases. Same source.

When restored, these would need new numbers under the current scheme: two figures in §21.2 (21.2.1, 21.2.2) and one in §21.3 (21.3.1). The old set also had problems: "Figure 20.1" was used twice, Figure 20.2 appeared before 20.1, and none of the figures was referred to in the text.

**Also at dba47eb, not a loss:** the old Chapter 21 (Radiation Therapy) figure `21-2-1.jpg` ("Figure 21.1: Patient Receiving External Radiation Therapy") left `Chapter21` because its page was renamed to `Chapter22/3_Types_of_Radiation_Therapy.mdx`. It is still referenced there (line 22). This belongs to Chapter 22, not to the surgical content.

### Later merges that carried the loss forward
`64ae43d` (PR #18, 2026-07-09; parents `1c470bc` + `92bcf15`) and `57e9db8` (PR #23 development→main, 2026-07-15; parents `92bcf15` + `67c40b6`). In each, parent `92bcf15` (Thejus Thomson, keyword-abbreviation feature) still had the old layout with all the surgery figures. The merge result follows the post-dba47eb layout. These are not separate removals, only the same dba47eb loss being propagated to `main`.

### d69fbd8: no loss
`d69fbd8` "Merge branch 'development' into visual-edits" (risa-samanta, 2026-09-17). Ancestor of `main`. Parents `d3e03d6` and `a4f51ba`.
- Both parents and the merge result have the same single image reference (`Chapter21/5_Reconstructive_Surgery.mdx:21`, `20-4-2.jpg`).
- The only figure difference is the caption number: "Figure 21.1" (`d3e03d6`) became **"Figure 21.5.1"** (`a4f51ba`, from renumber commit `dd05398`, 2026-08-19). The merge kept 21.5.1. Nothing was added or removed.

### All other merges
I compared every merge commit on all branches with each of its parents for image `src` values under `Chapter20/` and `Chapter21/`. The only merges where a reference disappears are **dba47eb**, **64ae43d** and **57e9db8**, as described above.

### Ordinary (non-merge) commits
A scan of every non-merge commit on all branches found **no removed `<img` or `![` line** under `content/docs/Chapter20` or `content/docs/Chapter21`. No ordinary commit deleted an image reference from this chapter's content.

---

## 4. Summary

| Item | Result |
|---|---|
| Figures in current Chapter 21 | **1:** Figure 21.5.1, `20-4-2.jpg`, real JPEG, exists |
| Numbering gaps | None (only figure is 21.5.1, first in §21.5) |
| Duplicate figure numbers | None |
| Text references to non-existent figures | None |
| Figures never referred to in the text | **Figure 21.5.1** |
| Repeated / near-duplicate captions | None |
| Figures lost in merges | **3, in dba47eb (confirmed):** Wedge Resection of the Lung (`20-1-1-1.png`), Radical Mastectomy (`20-1-1-2.png`), Transverse Colectomy with Anastomosis (`20-2-1.png`). Carried forward by `64ae43d` and `57e9db8` |
| Lost in d69fbd8 | None (caption renumber 21.1 → 21.5.1 only) |
| Lost in ordinary commits | None |
| Orphaned files in `public/images/` | `20-1-1-1.png`, `20-1-1-2.png`, `20-2-1.png` (referenced by no `.mdx`) |
| File-type mismatch | `20-1-1-2.png` contains JPEG data |
| Naming mismatch | `20-4-2.jpg` used as Figure 21.5.1 |
