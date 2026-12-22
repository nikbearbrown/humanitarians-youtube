# Chapter 20 — Figure Inventory

- **Chapter:** `content/docs/Chapter20` — "20. Principles of Cancer Therapy"
- **Repo state checked:** `main` @ `c88475d` (working tree clean). Also checked `origin/development`, which has the same figure state.
- **Date:** 2026-12-17
- **Method:** Read every `.mdx` file in the chapter and searched for `<img`, `![`, `<Image`, `src=`, image extensions, "Figure"/"Fig." and caption markup. Checked `public/images/` by file name, size and `file` type only. No image was opened or viewed. Git history was traced with `git log -S` / `-G` (including `-m` for merges) and by comparing merge parents.

---

## 1. Current figures in Chapter 20

**There are none.** The five pages (`1_Introduction`, `2_Goals_of_Cancer_Treatment`, `3_Multidisciplinary_Approach_to_Cancer_Care`, `4_Personalized_Medicine_Tailoring_Treatment_to_the_Individual`, `5_Summary`) contain:

- no `<img>`, Markdown image, or `<Image>` component
- no figure captions
- no text reference to any figure ("Figure", "Fig.", 0 matches)

So the checks for numbering gaps, duplicate numbers, references to figures that don't exist, figures never referred to, and repeated captions **all come back empty for the current chapter.**

| # | Figure no. | .mdx image path | public/ file | Exists / real | Caption | File / section | Text references |
|---|---|---|---|---|---|---|---|
| — | *(none)* | — | — | — | — | — | — |

---

## 2. Background: Chapter 20 used to be a different chapter

Before the 2026 audit restructuring, `content/docs/Chapter20` was **"20. Surgical Oncology"** (pages: Introduction, Principles_of_Cancer_Surgery, Types_of_Surgical_Procedures, Minimally_Invasive_Surgery, Reconstructive_Surgery, Conclusion), and it had **4 figures**. In the restructuring (`47dacbd` "audit restructuring", Evin Gultepe, 2026-06-29, on the `audit2026` branch), the surgery pages were moved to `Chapter21` and new "Principles of Cancer Therapy" content was written into `Chapter20`. That branch reached `development` through merge **dba47eb**.

### Former Chapter 20 figures, as they stood on `development` just before dba47eb (first parent `e1b0ac5`)

| Order in file | Figure no. as written | .mdx image path | public/ file | Exists? | Real image? (by `file`/size only) | File / section (at e1b0ac5) | Text refs | Current status |
|---|---|---|---|---|---|---|---|---|
| 1 | **Figure 20.2** | `/images/20-1-1-2.png` | `public/images/20-1-1-2.png` | Yes | Yes, 1,570,995 B. **Note: the content is JPEG (JFIF) despite the `.png` extension** | `Chapter20/2_Principles_of_Cancer_Surgery.mdx`, §20.1.1 Historical Evolution and Current Philosophy (line 13) | None | **LOST in dba47eb.** Now referenced nowhere |
| 2 | **Figure 20.1** | `/images/20-1-1-1.png` | `public/images/20-1-1-1.png` | Yes | Yes, PNG 1024×1024, 1,187,354 B | same file, §20.1.1 (line 25) | None | **LOST in dba47eb.** Now referenced nowhere |
| 3 | **Figure 20.3** | `/images/20-2-1.png` | `public/images/20-2-1.png` | Yes | Yes, PNG 1024×1024, 1,142,697 B | `Chapter20/3_Types_of_Surgical_Procedures.mdx`, §20.2.1 Curative Resection → "Examples of Curative Procedures" (line 27) | None | **LOST in dba47eb.** Now referenced nowhere |
| 4 | **Figure 20.1** *(duplicate number)* | `/images/20-4-2.jpg` | `public/images/20-4-2.jpg` | Yes | Yes, JPEG 150 dpi, 691,044 B | `Chapter20/5_Reconstructive_Surgery.mdx`, §20.4.2 Breast Reconstruction → Immediate vs. Delayed Reconstruction (line 24) | None | **Kept.** Now in `Chapter21/5_Reconstructive_Surgery.mdx` line 21 as **Figure 21.5.1** |

#### Full captions (verbatim)

1. **Figure 20.2: Radical Mastectomy:** Radical mastectomy involves the removal of the entire breast, all axillary lymph nodes under the arm, and the underlying chest wall muscles (pectoralis major and minor). Once the standard surgical approach for breast cancer, radical mastectomy has been largely replaced by less extensive procedures — including modified radical and simple mastectomy — that achieve equivalent oncological outcomes while preserving chest wall musculature and reducing morbidity.
   *Source: Humanitarians AI / Medhavi Cancer Textbook*  (alt: "Radical Mastectomy")

2. **Figure 20.1: Wedge Resection of the Lung:** Wedge resection removes a small, wedge-shaped portion of a lung lobe containing the tumor along with a narrow margin of surrounding healthy tissue. It is the most tissue-conserving form of lung resection, preserving maximum residual lung function, and is typically indicated for small, peripherally located tumors or for patients with limited pulmonary reserve who cannot tolerate more extensive resection.
   *Source: Humanitarians AI / Medhavi Cancer Textbook*  (alt: "Wedge Resection of the Lung")

3. **Figure 20.3: Transverse Colectomy with Anastomosis:** Transverse colectomy with anastomosis removes the segment of the transverse colon containing the tumor along with a margin of surrounding healthy tissue. The two remaining cut ends of the colon are then surgically rejoined in a procedure called anastomosis, restoring bowel continuity and preserving normal digestive function. This approach avoids the need for a permanent colostomy in most cases.
   *Source: Humanitarians AI / Medhavi Cancer Textbook*  (alt: "Transverse Colectomy with Anastomosis")

4. **Figure 20.1: Breast Reconstruction Post-Mastectomy:** Side view showing breast reconstruction following mastectomy. The surgical scar (cicatrix) extends from the nipple area to the underarm, demonstrating the healing process and outcomes of reconstructive surgery.
   *Source: Linda Bartlett (Photographer) / NIH National Cancer Institute*  (alt: "Breast Reconstruction Post-Mastectomy")

#### Problems in the former figure set (historical)
- **Duplicate number:** "Figure 20.1" was used twice (Wedge Resection, and Breast Reconstruction).
- **Out of order:** Figure 20.2 appeared before Figure 20.1 in `2_Principles_of_Cancer_Surgery.mdx`.
- **No text references:** none of the four figures was ever referred to in the prose.
- **Repeated captions:** none. Each caption was distinct; the three Humanitarians AI figures share only the same source line.

---

## 3. Merge / deletion audit

### dba47eb — **figures LOST here**
`dba47eb` "Merge remote-tracking branch 'origin/audit2026' into development" (dhruv0206, 2026-07-03). Ancestor of current `main`.
- **First parent `e1b0ac5` (development):** old surgery Chapter 20 with all 4 figures (3 files referencing the three surgery images).
- **Second parent `610a83c` (audit2026):** restructured chapters. The audit branch split off before the image commits `0ac258d`/`fc82d18` (2026-05-18), so its surgery pages never had Figures 20.1 Wedge, 20.2 Radical Mastectomy or 20.3 Colectomy. It only had the breast-reconstruction figure.
- **Merge result:** took the audit2026 version of the pages, which were renamed `Chapter20/{2,3,5}_*.mdx → Chapter21/`. The `<img>` + caption blocks for **20-1-1-1.png, 20-1-1-2.png and 20-2-1.png were dropped**. The image files themselves came in from the development side and still sit in `public/images/`, orphaned.
- Strictly speaking, these figures were lost from the *surgery content* (now Chapter 21). The *current* Chapter 20 (Principles of Cancer Therapy) never had figures on any branch.
- Their original locations still exist in current Chapter 21: §21.2.1 "Historical Evolution and Current Philosophy" (`Chapter21/2_Principles_of_Cancer_Surgery.mdx:7`) and "Examples of Curative Procedures" (`Chapter21/3_Types_of_Surgical_Procedures.mdx:18`), so they could be restored there.

Later merges just carried the loss forward: `64ae43d` (PR #18, 2026-07-09) and `57e9db8` (PR #23 development→main, 2026-07-15) each have one parent with the refs and one without, and the result follows the post-dba47eb state. `ec43cdd` and `8bc336b` are earlier merges that *brought in* the refs, not removals.

### d69fbd8 — no loss
`d69fbd8` "Merge branch 'development' into visual-edits" (risa-samanta, 2026-09-17). Ancestor of `main`.
- No changes to `Chapter20` relative to either parent.
- Only nearby change: `Chapter21/5_Reconstructive_Surgery.mdx` caption renumbered **"Figure 21.1" → "Figure 21.5.1"** (same image `20-4-2.jpg`, same text). No figure added or removed.

### Ordinary (non-merge) commits
- A search of every non-merge commit on all branches for removed `<img` lines under `content/docs/Chapter20` or `Chapter21` found **none**.
- `git log -S` on each image path shows only the commits that *added* the references: `8e91f20` (20-4-2.jpg, 2026-03-17), `0ac258d` (20-1-1-1.png, 20-1-1-2.png, 2026-05-18) and `fc82d18` (20-2-1.png, 2026-05-18). No ordinary commit removed any of them.
- The recent Ch20 text-edit commits on `origin/text-edits` / `origin/development` (`eecfe75`, `f0b87d4`, `e6a768f`, `5b1db08`, Kehinde Obidele, 2026-12-08) touch prose only, with no image references involved. They are not on `main` yet.

---

## 4. Summary of flags

| Flag | Result |
|---|---|
| Figures in current Chapter 20 | **0** |
| Numbering gaps (current) | None (no figures) |
| Duplicate figure numbers (current) | None. *Historically*, "Figure 20.1" was used twice |
| Text references to figures that don't exist | None |
| Figures never referred to in the text | None now. *Historically*, all 4 were never referred to |
| Repeated / near-duplicate captions | None |
| Figures lost in merges | **3, in dba47eb:** Wedge Resection of the Lung (`20-1-1-1.png`), Radical Mastectomy (`20-1-1-2.png`), Transverse Colectomy with Anastomosis (`20-2-1.png`). They belonged to the old surgery chapter, now Chapter 21 |
| Lost in d69fbd8 | None (only a caption renumber in Ch21) |
| Lost in ordinary commits | None |
| Orphaned image files in `public/images/` | `20-1-1-1.png`, `20-1-1-2.png`, `20-2-1.png`, referenced by no `.mdx` |
| File-type mismatch | `20-1-1-2.png` is actually JPEG data |
| Naming note | `20-4-2.jpg` (named for old Ch20) is used by Chapter 21 as Figure 21.5.1 |
